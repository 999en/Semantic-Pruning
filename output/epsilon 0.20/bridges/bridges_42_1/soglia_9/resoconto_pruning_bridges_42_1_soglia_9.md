# Potatura semantica delle RFD — bridges_42_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_42_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6736 |
| RFD rimosse | 2225 |
| Riduzione | 24.8% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6736 |
| Cluster con più di una RFD | 398 |
| Cluster da una sola RFD | 6338 |
| RFD con donor set vuoto (non fuse) | 6167 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.77x |

## Lettura del risultato

La riduzione è 24.8% (2225 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 398 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 2 regole; rappresentante scelta: #2525 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2497 | `PURPOSE <- (CLEAR-G<=9, ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | 5 | 16 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 2525 | `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | 4 | 16 | 0.0000 | 0.0000 | **rappresentante** |

La regola #2497 ha 5 attributi LHS contro 4 di #2525, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 9 regole; rappresentante scelta: #4795 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LOCATION<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4795 | `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LOCATION<=1) [RHS<=0]` | 4 | 2 | 0.0000 | 0.0000 | **rappresentante** |
| 4842 | `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1) [RHS<=0]` | 4 | 7 | 0.5000 | 0.0000 | sbilanciata (somma distanze 0.5000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4795 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4842 (0.5000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1187, #1190 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 9 | #1191 `LOCATION <- (ERECTED<=1, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #1186, #1188, #1189, #1192, #1193, #1194 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 8 | #1225 `LOCATION <- (ERECTED<=0, LANES<=0.9, REL-L<=0, RIVER<=1) [RHS<=8]` | #1196, #1197, #1199, #1208, #1211, #1260 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 8 | #1201 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=8]` | #1253 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1205, #1218, #1220, #1221, #1248, #1257, #1258 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1232 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1219 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=50, PURPOSE<=6, RIVER<=9, SPAN<=3, TYPE<=6) [RHS<=8]` | #1204, #1247 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1206 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #1215, #1216, #1217, #1227, #1228, #1230, #1231, #1243, #1244, #1250, #1251, #1256, #1259 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1222 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=8]` | #1213, #1238, #1252, #1254 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1245, #1255, #1261 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1224 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #1223 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1233 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1229, #1239, #1240 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #1234 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=8]` | #1242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1235, #1263 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1236 `LOCATION <- (LANES<=0.9, LENGTH<=10, MATERIAL<=4, PURPOSE<=6, TYPE<=6) [RHS<=8]` | #1241, #1246 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1262 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #1249 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1308 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LENGTH<=90, REL-L<=0) [RHS<=7]` | #1264, #1299, #1301, #1304, #1348, #1471 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1341 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=7]` | #1266, #1295, #1303, #1373, #1398, #1442 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1383 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1267, #1269, #1270, #1275, #1280, #1286, #1287, #1307, #1313, #1315, #1318, #1328, #1350, #1363, #1368, #1370, #1372, #1379, #1396, #1415, #1448, #1451, #1470 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1335, #1359, #1366, #1390 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1272 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #1274, #1306, #1324, #1326, #1336, #1343, #1377, #1386, #1388, #1402, #1408, #1409, #1410, #1411, #1425, #1429, #1430, #1438, #1461, #1466, #1477 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1273 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #1332, #1399, #1401, #1436 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1276 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=7]` | #1277, #1365, #1413, #1457, #1469 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1419 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #1279, #1420 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1342 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #1281, #1305, #1423, #1427 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1478 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #1282, #1296, #1297, #1421, #1454, #1455 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1356 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #1283, #1284, #1416, #1417, #1418, #1422, #1449, #1450, #1479 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #1285 `LOCATION <- (CLEAR-G<=9, ERECTED<=9, LANES<=0.9, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=7]` | #1340, #1349, #1389, #1443, #1464 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1288 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=9, TYPE<=5) [RHS<=7]` | #1290, #1327, #1345, #1473 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1394 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=7]` | #1289, #1321, #1437 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1330 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=40, RIVER<=9) [RHS<=7]` | #1291, #1292, #1334, #1346 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1293 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #1407, #1456 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1294 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #1323, #1329, #1357, #1369, #1385, #1444, #1467 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1298 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #1309, #1322, #1452, #1458 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1375 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #1300, #1347, #1414, #1439 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | #1302, #1337, #1338, #1360, #1384, #1403, #1405, #1412, #1428, #1431, #1446 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #1378 `LOCATION <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=7]` | #1312, #1364, #1433 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1400 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #1317, #1463 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1319 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1320, #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1380 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=7]` | #1333, #1339, #1354, #1387, #1476 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1344 `LOCATION <- (LANES<=0.9, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | #1361, #1404 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1426 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=90, REL-L<=0) [RHS<=7]` | #1358, #1371, #1382, #1472, #1474 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1393 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=7]` | #1367, #1376 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1432 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #1374 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1459 `LOCATION <- (CLEAR-G<=9, ID<=2, LANES<=0.9, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=7]` | #1406, #1453, #1465 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #1623 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, LANES<=0.9, LENGTH<=60) [RHS<=6]` | #1481, #1518, #1576, #1600, #1704, #1736, #1751, #1766, #1767 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #1536 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=90, TYPE<=4) [RHS<=6]` | #1482, #1483, #1489, #1502, #1503, #1506, #1520, #1526, #1527, #1529, #1556, #1567, #1592, #1594, #1595, #1598, #1620, #1641, #1642, #1652, #1672, #1676, #1677, #1714, #1719, #1725, #1740, #1742, #1743, #1744, #1756, #1760, #1768, #1770, #1774, #1775 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 6 | #1494 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #1484, #1504, #1519, #1525, #1541, #1578, #1605, #1610, #1627, #1628, #1629, #1645, #1646, #1668, #1682, #1713, #1773 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1485, #1486, #1491, #1493, #1497, #1510, #1513, #1515, #1516, #1531, #1532, #1533, #1534, #1535, #1543, #1544, #1545, #1546, #1549, #1551, #1554, #1559, #1560, #1566, #1570, #1574, #1575, #1589, #1591, #1601, #1603, #1609, #1617, #1619, #1630, #1631, #1632, #1633, #1637, #1643, #1653, #1675, #1678, #1679, #1680, #1692, #1707, #1709, #1716, #1727, #1733, #1737, #1748, #1752, #1765 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1690 `LOCATION <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=80, REL-L<=0, RIVER<=9, TYPE<=6) [RHS<=6]` | #1487, #1699, #1721 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1557, #1588, #1634, #1651, #1666, #1746, #1761 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 6 | #1579 `LOCATION <- (ERECTED<=6, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=6]` | #1496, #1522, #1524, #1539, #1540, #1548, #1604, #1606, #1611, #1644, #1664, #1685, #1745, #1759 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1657 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=80, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1498, #1550, #1625, #1626, #1687, #1694, #1701, #1702, #1723 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1553 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #1500, #1667, #1688, #1696, #1705, #1711, #1734, #1735 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #1512 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #1501 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1703 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=90, REL-L<=1) [RHS<=6]` | #1505, #1507, #1514, #1517, #1530, #1564, #1577, #1585, #1656, #1669, #1670, #1681, #1693, #1698, #1700, #1738, #1750, #1763 | condizione ridondante × 18 |
| RHS=LOCATION, soglia 6 | #1511 `LOCATION <- (CLEAR-G<=9, ERECTED<=8, LANES<=0.9, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=6]` | #1607, #1614, #1624, #1671, #1720 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1772 `LOCATION <- (ERECTED<=2, LENGTH<=90, REL-L<=0, TYPE<=5) [RHS<=6]` | #1521, #1542, #1562, #1571, #1593, #1612, #1636, #1647, #1660, #1691, #1718, #1722, #1728, #1762, #1769 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 6 | #1615 `LOCATION <- (ID<=2, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=6]` | #1547, #1573, #1640, #1658, #1695, #1753, #1771 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 6 | #1552 `LOCATION <- (LANES<=0.9, LENGTH<=50, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #1555, #1561, #1569, #1572, #1582, #1590, #1602, #1608, #1638, #1648, #1684, #1706, #1708, #1712, #1724, #1747 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1558 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1749 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1622 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=6]` | #1689, #1764 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1851 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #1776, #1781, #1785, #1787, #1793, #1794, #1801, #1802, #1813, #1817, #1827, #1836, #1838, #1839, #1846, #1849, #1854, #1861, #1863, #1867, #1869, #1874, #1884, #1887, #1888, #1891, #1905, #1906, #1907, #1909, #1910, #1911, #1917, #1921, #1922, #1923, #1925, #1927 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1804 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #1779, #1784, #1786, #1796, #1797, #1798, #1799, #1800, #1806, #1807, #1808, #1809, #1810, #1811, #1812, #1826, #1832, #1841, #1847, #1848, #1852, #1859, #1862, #1865, #1866, #1868, #1871, #1875, #1878, #1894, #1895, #1896, #1897, #1898, #1900, #1916 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1782 `LOCATION <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=5]` | #1788, #1814, #1823, #1834, #1856, #1872 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LOCATION, soglia 5 | #1783 `LOCATION <- (LANES<=0.9, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1830, #1873, #1930 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 5 | #1828 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #1789, #1792, #1879, #1880, #1882, #1928, #1929 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #1790 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=20, REL-L<=0, TYPE<=7) [RHS<=5]` | #1820, #1835, #1840, #1842, #1877 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1903 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=9, TYPE<=6) [RHS<=5]` | #1791, #1816 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1818 `LOCATION <- (CLEAR-G<=9, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=5]` | #1795 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1893 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #1819, #1843, #1881, #1913, #1914, #1918, #1919 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #1885 `LOCATION <- (LANES<=0.9, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=5]` | #1822, #1855, #1858, #1870, #1876, #1902 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1825 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=5]` | #1892 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1908 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1837 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1960 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=9) [RHS<=4]` | #1931, #1964, #1994 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1957 `LOCATION <- (ERECTED<=7, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1932, #1936, #1968, #1970, #1993, #2003, #2006, #2007, #2011, #2014, #2021, #2023, #2026, #2031, #2036 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 4 | #1942 `LOCATION <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=4]` | #1933, #1934, #1939, #1940, #1944, #1947, #1948, #1956, #1959, #1962, #1963, #1967, #1969, #1971, #1972, #1973, #1974, #1976, #1979, #1984, #1985, #1992, #1997, #1998, #2010, #2013, #2017, #2018, #2024, #2025, #2027, #2028, #2029, #2033, #2035, #2037, #2040, #2041 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1935 `LOCATION <- (CLEAR-G<=9, ERECTED<=5, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=6) [RHS<=4]` | #1941, #1951, #1952, #1965, #2020, #2022 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 4 | #1937 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #1961, #1996 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #1938 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #1966 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1943 `LOCATION <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #1954, #1986, #2030 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #1945 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #1953, #1991, #2015 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1946 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=4]` | #1955, #1990, #2038, #2039 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #1988 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #1958, #2002, #2009 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #2034 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=90, PURPOSE<=6, REL-L<=1) [RHS<=4]` | #1982, #2019 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #1983 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=4]` | #1999, #2016 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #2004 `LOCATION <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, PURPOSE<=6, REL-L<=0, SPAN<=9, TYPE<=6) [RHS<=4]` | #2008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #2005 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #2012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2070 `LOCATION <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #2042, #2054, #2060, #2076, #2082, #2099, #2103, #2116, #2119, #2120, #2129, #2134, #2135 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 3 | #2071 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=3]` | #2045, #2063, #2072, #2079, #2087, #2114, #2115, #2141, #2143, #2146, #2150, #2162 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 3 | #2149 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=70) [RHS<=3]` | #2050, #2051, #2053, #2068, #2075, #2101, #2104, #2105, #2109, #2121, #2122, #2127, #2140, #2145, #2148, #2153, #2157, #2160 | condizione ridondante × 18 |
| RHS=LOCATION, soglia 3 | #2061 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90, RIVER<=9) [RHS<=3]` | #2100, #2102, #2112, #2144, #2159 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2065 `LOCATION <- (ERECTED<=9, LENGTH<=0, RIVER<=9) [RHS<=3]` | #2062, #2084, #2089, #2092, #2095, #2098, #2138, #2163, #2167 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2066 `LOCATION <- (ERECTED<=0, LENGTH<=90, RIVER<=1) [RHS<=3]` | #2088 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #2128 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #2085, #2108, #2147, #2164 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #2106 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #2156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2117 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #2123, #2126 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #2188 `LOCATION <- (ERECTED<=0, LENGTH<=90, TYPE<=5) [RHS<=2]` | #2172, #2182, #2184, #2202, #2203, #2206, #2209, #2216, #2227, #2233, #2236, #2238, #2245, #2252, #2266, #2281, #2283, #2290, #2291 | condizione ridondante × 19 |
| RHS=LOCATION, soglia 2 | #2292 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #2180, #2201, #2224, #2230, #2239, #2241, #2248, #2256, #2262, #2293 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 2 | #2189 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=2]` | #2200, #2220, #2242, #2253, #2255, #2278, #2297 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 2 | #2196 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=90, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=2]` | #2226, #2267, #2272, #2277 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 2 | #2247 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #2287 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 1 | #2299 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90, TYPE<=5) [RHS<=1]` | #2356 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 1 | #2300 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #2320, #2329, #2345, #2349, #2350, #2352 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #2303 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90, REL-L<=1) [RHS<=1]` | #2304, #2310, #2322, #2344, #2346, #2351, #2355 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 0 | #2377 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LENGTH<=70) [RHS<=0]` | #2359 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 0 | #2363 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LENGTH<=90, REL-L<=9) [RHS<=0]` | #2360, #2364, #2365, #2372, #2375, #2376, #2382 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2403, #2440, #2454, #2495, #2534 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #2520 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #2404, #2517 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2436, #2443, #2533 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2407 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=4, TYPE<=5) [RHS<=7]` | #2448, #2504, #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2412 `PURPOSE <- (ERECTED<=3, LENGTH<=90, SPAN<=5) [RHS<=7]` | #2408, #2413, #2438, #2519 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2442 `PURPOSE <- (ERECTED<=3, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=7]` | #2410, #2465, #2496 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2414 `PURPOSE <- (ERECTED<=6, LENGTH<=90, SPAN<=3) [RHS<=7]` | #2439, #2515, #2530 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2415 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, REL-L<=1, TYPE<=5) [RHS<=7]` | #2452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2416 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #2418, #2420, #2421, #2431, #2432, #2444, #2445, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2551 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #2419, #2437, #2478 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2428 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2524 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=9) [RHS<=7]` | #2426, #2476 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2427, #2459 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2462, #2470 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2433 `PURPOSE <- (ERECTED<=3, LENGTH<=90, TYPE<=7) [RHS<=7]` | #2510, #2518 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2434 `PURPOSE <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=7]` | #2482, #2544 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2435 `PURPOSE <- (ERECTED<=9, LENGTH<=90, TYPE<=3) [RHS<=7]` | #2490 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2449 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #2538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2450 `PURPOSE <- (ERECTED<=1, ID<=1, MATERIAL<=4) [RHS<=7]` | #2451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2492 `PURPOSE <- (ERECTED<=2, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #2456, #2526 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2457 `PURPOSE <- (ERECTED<=9, LENGTH<=90, MATERIAL<=4, TYPE<=5) [RHS<=7]` | #2543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2479, #2480, #2502 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2471, #2511, #2529, #2540 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2474 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2475 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #2477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2486 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2505 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #2487 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2525 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2497 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2500 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503, #2527 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2513 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #2516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2558, #2567, #2590 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2582 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=2, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2555, #2565, #2566, #2577, #2589 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 6 | #2564 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=2, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2556 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2571 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2559, #2585 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #2570 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2593, #2607, #2609, #2611, #2613, #2617, #2618 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2604 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #2594, #2598, #2600, #2601, #2605, #2614, #2616 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2596 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=4, REL-L<=0, T-OR-D<=9, TYPE<=5) [RHS<=4]` | #2608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2597 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=4]` | #2621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2599 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=4]` | #2620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2672 `PURPOSE <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2622, #2697, #2708, #2877, #2953, #2980 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2985 `PURPOSE <- (ERECTED<=9, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #2623, #2695, #2908, #2970 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2644 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #2627, #2645, #2671, #2673, #2706, #2823, #2879, #2883, #2910, #2924, #2930, #2940, #2941, #2982, #3007, #3023, #3024, #3036, #3074, #3114, #3131, #3134, #3139 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #2652 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #2631, #2632, #2633, #2634, #2635, #2653, #2665, #2666, #2682, #2690, #2696, #2698, #2707, #2730, #2731, #2736, #2755, #2756, #2760, #2761, #2792, #2793, #2794, #2822, #2871, #2872, #2899, #2900, #2901, #2902, #2904, #2968, #2976, #2977, #2986, #2988, #2990, #3060, #3065, #3066, #3093, #3133 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #2684 `PURPOSE <- (CLEAR-G<=9, ERECTED<=1, LANES<=0.9, LOCATION<=4, REL-L<=0) [RHS<=0]` | #2636, #2757, #2945, #2992, #3067 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2638 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, LOCATION<=4, RIVER<=9) [RHS<=0]` | #2734, #2928, #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2640 `PURPOSE <- (ERECTED<=9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2654, #2699, #2700, #2737, #2741, #2753, #2768, #2780, #2784, #2795, #2796, #2799, #2821, #2824, #2848, #2849, #2850, #2852, #2882, #2893, #2894, #2895, #2975, #2998, #2999, #3006, #3034, #3042, #3050, #3054, #3056, #3058, #3061, #3064, #3076, #3110, #3126 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=PURPOSE, soglia 0 | #2651 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=9) [RHS<=0]` | #2729, #2762, #2789, #2948, #2993, #3038 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2655 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2659, #2661, #2662, #2670, #2674, #2679, #2681, #2702, #2704, #2705, #2727, #2815, #2840, #2843, #2867, #2889, #2890, #2911, #2936, #2981, #2994, #3011, #3020, #3021, #3039, #3041, #3044, #3086, #3122, #3127, #3128, #3130 | condizione ridondante × 32 |
| RHS=PURPOSE, soglia 0 | #2657 `PURPOSE <- (ERECTED<=0, LOCATION<=9, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2663, #2759, #3049, #3129 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2797 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | #2676, #2763, #2798, #2831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #3125 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #2683, #2754, #2807, #2965 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #3115 `PURPOSE <- (ERECTED<=1, LOCATION<=5, REL-L<=0, SPAN<=9, TYPE<=5) [RHS<=0]` | #2686, #2916, #3117, #3137, #3138 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2931 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #2691, #2786, #2880, #2881, #2932, #2947, #2955, #2956, #3051, #3059, #3085 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2703 `PURPOSE <- (ERECTED<=5, LANES<=0.9, LOCATION<=4, MATERIAL<=4, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #2725, #2775, #2838, #2842, #2866, #2868, #2897, #2925, #2963 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #2728 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=9) [RHS<=0]` | #2951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2742 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2746, #2764, #2802, #2912, #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2772 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #3111, #3144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2773 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #3142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2884 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=4, REL-L<=9, SPAN<=5) [RHS<=0]` | #2913, #3132 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2914 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2954 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2917, #3091 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3025 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #3079, #3140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #4107 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #3431, #3441, #3482, #3518, #3540, #3581, #3582, #3613, #3618, #3620, #3703, #3789, #3828, #3937, #3969, #4033, #4040, #4041, #4042, #4044, #4045, #4093, #4108 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3899 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #3432, #3444, #3578, #3788, #3833, #3903, #3953, #4098 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3642 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3686 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #3446, #3597, #3652, #3671, #3773, #3846, #3888, #3941, #3986, #4027, #4089 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #4096 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=0) [RHS<=0]` | #3447, #3656, #3672, #3711, #3836, #3883, #3982 | condizione ridondante × 7 |
| RHS=LANES, soglia 0 | #3848 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #3454, #3507, #3514, #3515, #3516, #3562, #3632, #3661, #3662, #3665, #3968, #3991, #3997, #4072 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #3639 `LANES <- (ID<=1, LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #3455, #3487, #3508, #3513, #3519, #3525, #3531, #3532, #3544, #3561, #3657, #3673, #3714, #3808, #3847, #3956, #3988 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3820 `LANES <- (ERECTED<=9, LENGTH<=40, LOCATION<=6, PURPOSE<=7) [RHS<=0]` | #3485, #3526, #3689, #3691, #3694, #3695, #3699, #3764, #3798, #3821, #3862, #3920, #4032, #4061, #4063, #4065, #4066, #4068, #4074, #4117 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3504 `LANES <- (CLEAR-G<=9, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #3505, #3633, #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3521 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=7, REL-L<=0, TYPE<=4) [RHS<=0]` | #3539, #3577, #3697, #3725, #3726, #3755, #3781, #3832, #3870, #3900, #3906, #3958, #4069, #4113 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3523, #3524, #3537, #3546, #3576, #3754, #3810, #3829, #3928, #4084 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #3663 `LANES <- (ID<=1, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #3545, #3612, #3684, #3717, #3827, #3860, #3980, #3993 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3666 `LANES <- (CLEAR-G<=9, ERECTED<=1, ID<=1, LOCATION<=9, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3554, #3752 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3784 `LANES <- (LENGTH<=40, LOCATION<=4, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3599, #3785, #3786, #3799, #3918, #3985 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3619 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3757, #4043, #4094 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #4047 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #3791, #4017, #4019 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3843 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #3889 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3973 `LANES <- (LENGTH<=0, LOCATION<=9, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3933, #3974 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4122, #4187, #4198, #4212, #4361, #4470, #4588, #4646 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4411 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #4124, #4127, #4128, #4146, #4155, #4157, #4200, #4201, #4225, #4238, #4249, #4274, #4277, #4346, #4347, #4349, #4381, #4395, #4397, #4450, #4451, #4453, #4513, #4514, #4570, #4590, #4592, #4620, #4656, #4657, #4664, #4666, #4690, #4692 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4125 `CLEAR-G <- (LENGTH<=90, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4327, #4429, #4635, #4641 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4452 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #4129, #4152, #4260, #4280, #4283, #4348, #4377, #4415, #4467, #4585, #4640 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #4139 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #4173, #4423, #4436, #4546 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4144 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #4154, #4285 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4589 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #4147, #4156, #4265 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4250 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4148, #4158, #4591 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4151, #4167, #4169, #4311, #4360, #4392, #4438, #4447, #4522, #4595, #4596 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4163, #4177, #4322, #4325, #4375, #4376 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4362 `CLEAR-G <- (LENGTH<=30, LOCATION<=9, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #4165, #4378, #4421, #4677 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4284 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4170, #4383, #4700 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4171 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4430 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #4174, #4424, #4425, #4434, #4435, #4545, #4619, #4621, #4693 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4569 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #4179, #4180, #4199, #4203, #4226, #4227, #4273, #4275, #4323, #4326, #4328, #4329, #4396, #4398, #4399, #4403, #4492, #4501, #4512, #4531, #4532, #4535, #4536, #4559, #4614, #4682 | condizione ridondante × 26 |
| RHS=CLEAR-G, soglia 0 | #4584 `CLEAR-G <- (LENGTH<=10, LOCATION<=9, MATERIAL<=2, RIVER<=9) [RHS<=0]` | #4182, #4239, #4240, #4510, #4511, #4603, #4604, #4655 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #4667 `CLEAR-G <- (ID<=1, LENGTH<=70, REL-L<=0, TYPE<=3) [RHS<=0]` | #4233, #4234, #4506 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4367 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #4241, #4246, #4268, #4279, #4316, #4345, #4353, #4400, #4458, #4468, #4663, #4668, #4675 | condizione ridondante × 13 |
| RHS=CLEAR-G, soglia 0 | #4548 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #4404, #4405, #4549 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4431 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, REL-L<=0, TYPE<=7) [RHS<=0]` | #4544, #4691 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4433 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=0]` | #4543 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4480, #4654 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4725, #4727, #4733, #4734, #4765, #4777, #4788, #4816, #4900, #4902, #5010, #5161 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4726 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4749 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #4728, #4742, #4750, #4757, #4797, #4820, #4854, #4898, #5131 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4748 `T-OR-D <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=0]` | #4730, #4841, #4868, #4886, #4923, #4994, #5018, #5047, #5103, #5189, #5190 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #4791, #4843, #5187 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #4958, #5140, #5164 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5193 `T-OR-D <- (ERECTED<=9, LENGTH<=10) [RHS<=0]` | #4735, #4826 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4736 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #4865, #5064 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #4952, #5009, #5088, #5178, #5179 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4740, #4903, #5162 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4839, #5014, #5113 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4805 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #4743, #4756, #4840, #4897, #5114 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #4744, #4951, #5077 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4746, #4761, #4785, #4794, #4887, #4928, #4939, #4940, #4953, #4954, #4989, #5049, #5062, #5084, #5100, #5107, #5115, #5137, #5138 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4829 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4747, #4783, #4848, #4924, #5059, #5155 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4793 `T-OR-D <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4751, #4771, #4781, #4800, #4813, #4815, #4856, #4857, #4918, #4921, #4969, #4971, #5095, #5194, #5197 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #4926 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #4752, #4753, #4763, #4769, #4776, #4787, #4811, #4814, #4827, #4828, #4836, #4837, #4838, #4859, #4860, #4880, #4883, #4888, #4889, #4904, #4905, #4906, #4916, #4919, #4920, #4932, #4990, #4991, #5028, #5042, #5043, #5045, #5087, #5097, #5099, #5168 | condizione ridondante × 36 |
| RHS=T-OR-D, soglia 0 | #4799 `T-OR-D <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4755, #4774, #4782, #4812, #4879, #5105, #5147 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5145 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=2, SPAN<=9) [RHS<=0]` | #4759, #4873, #4885, #4911, #4975, #5007, #5151 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4760 `T-OR-D <- (ID<=2, LENGTH<=20, MATERIAL<=4, RIVER<=9, TYPE<=5) [RHS<=0]` | #4942 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4762, #4768, #4833, #4943, #5001, #5053, #5081, #5175, #5195 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4935 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=10) [RHS<=0]` | #4764, #4908, #5052, #5056, #5157 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4966 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #4766, #4872, #4967, #4968, #4976, #5013, #5024, #5068, #5069, #5070, #5110, #5125, #5126, #5156, #5177 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #5082 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4767, #4892, #5054, #5073, #5174 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #5102 `T-OR-D <- (ERECTED<=2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #4770, #4778, #4792, #4802, #4818, #4869, #4890, #4891, #4915, #4929, #4946, #4947, #4956, #5005, #5012, #5030, #5037, #5050, #5058, #5061, #5085, #5089, #5096, #5117, #5135, #5180 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4773, #4910, #5109 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4795 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4775, #4786, #4817, #4842, #4912, #4917, #5098, #5104 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4780, #4901 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4895 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4789 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4796 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #4896, #5022, #5146 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4804 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #5015, #5074 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5055 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #4806, #4893, #4937, #4938, #5029, #5083, #5173, #5176 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4807 `T-OR-D <- (ERECTED<=7, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4832, #4982, #5186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4808 `T-OR-D <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4852, #4930, #5159 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4809, #5165 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4810 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=9, SPAN<=5) [RHS<=0]` | #4851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4819 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4931, #5016, #5091 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5184 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, TYPE<=4) [RHS<=0]` | #4821, #4822, #4823, #4824, #4866, #4985, #4986, #4987 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #4830 `T-OR-D <- (ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=6) [RHS<=0]` | #4831, #4961, #5033, #5079, #5080, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4834 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #4861, #4899, #4997, #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4835 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=7, PURPOSE<=6, REL-L<=9, TYPE<=4) [RHS<=0]` | #4884, #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4844 `T-OR-D <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4845 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #4867 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #4846, #4944, #4955, #4964, #5035, #5188 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4913 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #4847, #4983, #5063, #5119 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4850 `T-OR-D <- (LENGTH<=40, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5149 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4925 `T-OR-D <- (ERECTED<=9, LENGTH<=20, LOCATION<=9) [RHS<=0]` | #4853, #4870, #4922, #5017, #5019, #5182 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4862, #4974, #5139 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5128 `T-OR-D <- (ERECTED<=7, LENGTH<=50, REL-L<=1) [RHS<=0]` | #4871, #4959, #5066, #5124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4878 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=7, REL-L<=1, TYPE<=5) [RHS<=0]` | #5071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4881 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #5067, #5185 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4882 `T-OR-D <- (LANES<=0.9, LENGTH<=90, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #5044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5123 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=40, RIVER<=9) [RHS<=0]` | #4933 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4936 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=9, REL-L<=1) [RHS<=0]` | #5006, #5040, #5172, #5181 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4945 `T-OR-D <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LOCATION<=4, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #5041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4949 `T-OR-D <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=0]` | #4984, #5120, #5196 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4957 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #5003, #5046 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4970 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #5078, #5169, #5198 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5132 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4972 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4973 `T-OR-D <- (LENGTH<=40, LOCATION<=9, REL-L<=1, TYPE<=5) [RHS<=0]` | #5111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4977 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4978 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5000 `T-OR-D <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #5166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5004 `T-OR-D <- (ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5051 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5025 `T-OR-D <- (ERECTED<=5, LANES<=0.9, LENGTH<=90, TYPE<=6) [RHS<=0]` | #5153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5127 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #5027 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5093 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #5031, #5036, #5090, #5094, #5183 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5034 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #5065, #5191 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5130 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=4, SPAN<=9, TYPE<=5) [RHS<=0]` | #5060 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5106 `T-OR-D <- (ERECTED<=3, LOCATION<=7, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #5170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5171 `T-OR-D <- (LENGTH<=40, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #5108, #5129 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5143 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #5150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5200 `MATERIAL <- (ERECTED<=6, LOCATION<=9) [RHS<=5]` | #5210 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5233, #5259, #5263, #5278, #5328, #5347, #5354, #5369, #5370, #5437, #5447, #5448, #5449 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5224, #5236, #5320, #5336, #5337, #5343, #5367, #5452 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5308, #5361, #5362, #5374, #5380, #5402, #5458, #5460 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5230 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5364 `MATERIAL <- (ERECTED<=9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=3]` | #5237, #5253, #5317, #5377, #5454 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247, #5334, #5344, #5394, #5395, #5396, #5397, #5466, #5467 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5477 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #5251, #5303, #5310 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5252 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5285, #5350, #5371, #5470 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5256 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=7, TYPE<=6) [RHS<=3]` | #5438 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5298 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #5293 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5297 `MATERIAL <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=20) [RHS<=3]` | #5301, #5302 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5416 `MATERIAL <- (ERECTED<=4, LENGTH<=90, REL-L<=0) [RHS<=3]` | #5352 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5687 `MATERIAL <- (LANES<=0.9, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #5490, #5491, #5522, #5613, #5786, #5787, #5858, #5864, #5865, #5884, #5901, #6009, #6010 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #5551 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5500, #5501, #5529, #5567, #5586, #5803, #6013, #6031 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5615 `MATERIAL <- (LENGTH<=20, LOCATION<=3, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5509, #5510, #5618, #5644, #5735, #5804, #5821, #6019, #6022 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5534, #5536, #5617, #5642, #5645, #5648, #5715, #5732, #5822, #5830, #5857, #5874, #5875, #5914, #5923, #6003, #6020, #6021 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5699 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, PURPOSE<=6) [RHS<=0]` | #5583, #5980 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5848 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=4, TYPE<=5) [RHS<=0]` | #5612, #5731, #5907 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5702 `MATERIAL <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #5910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5839 `MATERIAL <- (ERECTED<=6, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=0]` | #5736, #5737, #5738, #5873, #6030 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5811 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #5807 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5902 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=7, RIVER<=9, SPAN<=5) [RHS<=0]` | #5924, #5993 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6061 `SPAN <- (LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=6]` | #6041, #6044, #6062, #6185, #6214 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045, #6100 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6056, #6096, #6097, #6104, #6155, #6207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6060 `SPAN <- (ERECTED<=9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #6086, #6188 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6070 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6182 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6075 `SPAN <- (ERECTED<=9, ID<=1, LENGTH<=90) [RHS<=6]` | #6162, #6173 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6099 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #6209, #6212 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #6228 `SPAN <- (ERECTED<=2, LENGTH<=70, REL-L<=1) [RHS<=4]` | #6225, #6227, #6230 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6300 `SPAN <- (ERECTED<=2, ID<=1, LENGTH<=90, TYPE<=5) [RHS<=0]` | #6248, #6341, #6356, #6415, #6486, #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6621 `REL-L <- (LENGTH<=90, LOCATION<=0) [RHS<=2]` | #6552, #6553, #6579, #6612, #6629, #6643, #6644, #6700, #6719, #6730, #6748, #6780 | condizione ridondante × 12 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6662, #6722, #6744, #6751, #6769 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6555, #6597, #6673, #6753, #6798 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6608 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6557, #6732 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6558 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=9, SPAN<=5) [RHS<=2]` | #6731, #6810 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6660 `REL-L <- (ID<=1, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6559, #6583 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6563, #6613, #6812 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6565 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6624 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699, #6774 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6779 `REL-L <- (ID<=1, LENGTH<=70, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #6574, #6632, #6651 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6576, #6578, #6596, #6598, #6610, #6637, #6672, #6686, #6764, #6794 | condizione ridondante × 10 |
| RHS=REL-L, soglia 2 | #6648 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6577, #6599 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6584, #6693 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6728 `REL-L <- (ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6590, #6687, #6729, #6747, #6752, #6803 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6617 `REL-L <- (ERECTED<=9, SPAN<=5, TYPE<=4) [RHS<=2]` | #6591, #6592, #6630, #6638, #6706 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6600 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6649 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=2]` | #6622, #6663 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6626 `REL-L <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=2]` | #6685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6628 `REL-L <- (CLEAR-G<=9, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=2]` | #6739 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6705 `REL-L <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6634, #6749, #6807 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6635, #6714, #6715, #6773 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6636 `REL-L <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6759, #6768, #6787 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6645 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6702 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6704 `REL-L <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #6721, #6734, #6760, #6811 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6765 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6761 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6806 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6771 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6875 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=7, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6915 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6946, #6963, #7046, #7060, #7063 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6927, #7067 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6947 `REL-L <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6948, #7041, #7042, #7064 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6989 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7030 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #7031, #7107, #7108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7306 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=9, TYPE<=4) [RHS<=0]` | #7187, #7201, #7224, #7307, #7420, #7421, #7622, #7637 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7505, #7506, #7542, #7606 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7567 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #7226, #7227, #7312, #7313, #7568 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7308 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #7228, #7540 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7483 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7229, #7376, #7379, #7381, #7545, #7546 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #7330 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7244, #7245, #7335, #7558 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #7261 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=6, TYPE<=4) [RHS<=0]` | #7263, #7524, #7614, #7615 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7331 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7361 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7363, #7436 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7586 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #7377, #7544, #7666, #7667 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7433 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #7482, #7485, #7572, #7575 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7729 `TYPE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #7701, #7738, #7741, #7805, #7823, #7832 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #7715 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #7702, #7703, #7716, #7717, #7722, #7723, #7726, #7727, #7745, #7747, #7750, #7751, #7766, #7767, #7791, #7794, #7796, #7799, #7807, #7808, #7822, #7825, #7839, #7890, #7898, #7900, #7908 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7714, #7721, #7730, #7731, #7733, #7739, #7752, #7770, #7790, #7793, #7846, #7847, #7877, #7880, #7881, #7893, #7897 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7724, #7756, #7798, #7809, #7815, #7821, #7824, #7838, #7873 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #7743 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=90, REL-L<=9) [RHS<=7]` | #7789, #7837, #7892 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7772 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=7]` | #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7802 `TYPE <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=7]` | #7782, #7840 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7851 `TYPE <- (ERECTED<=4, LENGTH<=90, REL-L<=0) [RHS<=7]` | #7783, #7814, #7871, #7901 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7827 `TYPE <- (LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7816 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7833 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7850, #7859, #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7912 `TYPE <- (ID<=2, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #8018, #8041, #8085, #8124 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #7980 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #7919, #7920, #7921, #7927, #7947, #7948, #7965, #8033, #8053, #8066, #8068, #8069, #8083, #8090, #8091, #8092, #8100, #8102, #8131, #8137, #8138, #8139, #8148, #8150, #8151, #8152, #8164, #8210 | condizione ridondante × 28 |
| RHS=TYPE, soglia 6 | #7960 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, REL-L<=1) [RHS<=6]` | #8005, #8025, #8028, #8031, #8056, #8113, #8156, #8157, #8193 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #8302 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #8248, #8279, #8287, #8299, #8314 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #8623 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #8350, #8397, #8427, #8482, #8483, #8498, #8521, #8522, #8526, #8615, #8633, #8635, #8650, #8656, #8657, #8675, #8676, #8681, #8682, #8685, #8694, #8695, #8711, #8726, #8727, #8730, #8767, #8777, #8797, #8798, #8799, #8815, #8820, #8824, #8832, #8833, #8846, #8847, #8859, #8860, #8861 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8365 `TYPE <- (CLEAR-G<=9, ERECTED<=7, LENGTH<=70, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #8366, #8443, #8486, #8500, #8737, #8756 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 394 |
| 2398 | `PURPOSE <- (REL-L<=9) [RHS<=8]` | 752 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 48.67%; il minimo è 48.67%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6736 regole riduce il termine quadratico di circa **1.8 volte** ((8961/6736)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6167 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_1/soglia_9/rfd_potate_bridges_42_1_soglia_9.csv`
