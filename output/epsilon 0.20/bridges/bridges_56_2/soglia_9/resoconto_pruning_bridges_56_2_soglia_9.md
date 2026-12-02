# Potatura semantica delle RFD — bridges_56_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_56_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6054 |
| RFD rimosse | 2907 |
| Riduzione | 32.4% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6054 |
| Cluster con più di una RFD | 459 |
| Cluster da una sola RFD | 5595 |
| RFD con donor set vuoto (non fuse) | 5367 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.19x |

## Lettura del risultato

La riduzione è 32.4% (2907 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 459 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 2 regole; rappresentante scelta: #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2464 | `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | 4 | 16 | 0.0000 | 0.0000 | **rappresentante** |
| 2528 | `PURPOSE <- (CLEAR-G<=9, ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | 5 | 15 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #2528 ha 5 attributi LHS contro 4 di #2464, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 51 regole; rappresentante scelta: #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1343 | `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | 4 | 6 | 3.0000 | 0.0000 | **rappresentante** |
| 1344 | `LOCATION <- (LANES<=0.9, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | 4 | 7 | 5.1714 | 0.1429 | sbilanciata (somma distanze 5.1714 contro 3.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1343 ha la somma di distanze minima (3.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1344 (5.1714). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1187, #1190 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 9 | #1192 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=0.9, MATERIAL<=4, SPAN<=9, TYPE<=5) [RHS<=9]` | #1186 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1196 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1201 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=8]` | #1198, #1210, #1224, #1226, #1233, #1234, #1253 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #1199 `LOCATION <- (ERECTED<=1, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1, TYPE<=7) [RHS<=8]` | #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1206 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #1200, #1215, #1216, #1217, #1227, #1228, #1230, #1231, #1243, #1244, #1250, #1251, #1256, #1259 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1205, #1218, #1248, #1258 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1232, #1249, #1262 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #1257 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=8]` | #1204, #1219, #1220, #1221, #1247 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #1207 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #1209, #1222, #1252, #1261 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1225 `LOCATION <- (ERECTED<=0, LANES<=0.9, REL-L<=0, RIVER<=1) [RHS<=8]` | #1208 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1211 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=8]` | #1242 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1213, #1238, #1245, #1254, #1255 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1235, #1241, #1246, #1263 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1268 `LOCATION <- (ID<=1, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #1265, #1288, #1290, #1292, #1298, #1309, #1314, #1316, #1320, #1325, #1327, #1345, #1351, #1352, #1353, #1355, #1362, #1371, #1391, #1392, #1424, #1445, #1458, #1460, #1462, #1473, #1480 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1341 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=7]` | #1266, #1295, #1373, #1422, #1442 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1383 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1267, #1269, #1270, #1275, #1280, #1286, #1287, #1307, #1312, #1313, #1315, #1318, #1323, #1328, #1329, #1363, #1364, #1367, #1369, #1370, #1372, #1378, #1385, #1393, #1415, #1433, #1448, #1467 | condizione ridondante × 28 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1390, #1405 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1272 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #1294, #1368, #1396, #1470 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1273 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #1340, #1389, #1436, #1443, #1464 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1274 `LOCATION <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #1361, #1381, #1388, #1410, #1438 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1277 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=7]` | #1419 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1330 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=40, RIVER<=9) [RHS<=7]` | #1278, #1291, #1319, #1322, #1334, #1346, #1397, #1452, #1468 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1413 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1279, #1365, #1457, #1469 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1281 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=30, REL-L<=0, TYPE<=6) [RHS<=7]` | #1416, #1465 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1282, #1283, #1296, #1302, #1305, #1306, #1324, #1326, #1333, #1336, #1337, #1338, #1339, #1344, #1354, #1360, #1377, #1380, #1384, #1386, #1387, #1402, #1403, #1404, #1408, #1409, #1411, #1412, #1417, #1421, #1423, #1425, #1427, #1428, #1429, #1430, #1431, #1441, #1446, #1447, #1449, #1450, #1453, #1454, #1455, #1459, #1461, #1466, #1476, #1478 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #1342 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #1284, #1356, #1418, #1479 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1426 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=90, REL-L<=0) [RHS<=7]` | #1285, #1308, #1317, #1332, #1348, #1349, #1375, #1399, #1400, #1401, #1414, #1463, #1474 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 7 | #1293 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #1289, #1321, #1335, #1394, #1407, #1437, #1456 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1366 `LOCATION <- (CLEAR-G<=9, ID<=2, LANES<=0.9, LENGTH<=30, PURPOSE<=6, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1297, #1359, #1440 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #1432 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #1303, #1374, #1398, #1406 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1310 `LOCATION <- (ERECTED<=9, ID<=1, LENGTH<=80, MATERIAL<=4, RIVER<=1, TYPE<=6) [RHS<=7]` | #1347, #1358, #1439, #1472 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1331 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=7]` | #1382, #1435, #1471 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1350 `LOCATION <- (LANES<=0.9, LENGTH<=20, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=7]` | #1379, #1434, #1475 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1444 `LOCATION <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #1376 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1451 `LOCATION <- (LENGTH<=10, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=7]` | #1477 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1583 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=30) [RHS<=6]` | #1482, #1483, #1505, #1517, #1556, #1567, #1568, #1577, #1581, #1612, #1623, #1639, #1647, #1672, #1673, #1674, #1703, #1714, #1732, #1736, #1754, #1755, #1756, #1768, #1774 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1682 `LOCATION <- (ERECTED<=7, LENGTH<=30, MATERIAL<=4, RIVER<=1) [RHS<=6]` | #1484, #1548, #1664, #1685 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1531 `LOCATION <- (LENGTH<=40, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1485, #1566, #1675, #1712 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1765 `LOCATION <- (LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #1486, #1491, #1493, #1498, #1510, #1515, #1516, #1532, #1533, #1534, #1535, #1543, #1544, #1545, #1546, #1547, #1549, #1550, #1551, #1554, #1559, #1561, #1569, #1570, #1572, #1573, #1575, #1587, #1590, #1601, #1603, #1608, #1615, #1619, #1630, #1632, #1637, #1638, #1643, #1648, #1657, #1658, #1678, #1679, #1680, #1684, #1687, #1692, #1694, #1695, #1702, #1708, #1716, #1723, #1724, #1727, #1733, #1737, #1747, #1748, #1753, #1771 | condizione ridondante × 62 |
| RHS=LOCATION, soglia 6 | #1494 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #1487, #1495, #1496, #1504, #1511, #1514, #1518, #1519, #1522, #1523, #1524, #1525, #1530, #1539, #1540, #1541, #1565, #1576, #1578, #1579, #1580, #1585, #1604, #1605, #1606, #1607, #1610, #1611, #1614, #1624, #1628, #1644, #1645, #1646, #1663, #1665, #1668, #1669, #1671, #1686, #1690, #1691, #1699, #1704, #1713, #1718, #1719, #1720, #1721, #1722, #1730, #1731, #1745, #1759, #1760, #1769, #1770, #1772, #1773 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #1596 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=30, RIVER<=9) [RHS<=6]` | #1488, #1507, #1700, #1726, #1739, #1741 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 6 | #1586 `LOCATION <- (ID<=1, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #1490, #1499, #1509, #1512, #1538, #1542, #1584, #1600, #1616, #1618, #1620, #1622, #1652, #1656, #1659, #1677, #1693, #1710, #1728, #1729, #1763 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1557, #1666, #1746, #1761 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1497, #1508, #1513, #1571, #1609, #1617, #1681, #1697 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #1553 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #1500, #1621, #1667, #1688, #1696, #1705, #1711, #1734, #1735 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 6 | #1521 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=6]` | #1501, #1558, #1650, #1676, #1715, #1762, #1764 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1552 `LOCATION <- (LANES<=0.9, LENGTH<=50, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #1555, #1560, #1574, #1582, #1589, #1591, #1602, #1625, #1631, #1633, #1640, #1653, #1701, #1706, #1709, #1752 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 6 | #1634 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=9, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1588, #1651 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1707 `LOCATION <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #1626 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1683 `LOCATION <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2, REL-L<=0, TYPE<=5) [RHS<=6]` | #1689, #1717 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #1743 `LOCATION <- (ERECTED<=3, ID<=1, LANES<=0.9, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=6]` | #1775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1785 `LOCATION <- (LENGTH<=30, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #1776, #1793, #1801, #1802, #1813, #1817, #1823, #1834, #1836, #1838, #1839, #1849, #1854, #1856, #1861, #1863, #1869, #1874, #1887, #1888, #1891, #1911, #1917, #1921, #1922, #1923 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1778 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=9, SPAN<=5) [RHS<=5]` | #1777, #1780, #1788, #1790, #1803, #1805, #1815, #1820, #1821, #1824, #1829, #1831, #1833, #1835, #1837, #1840, #1845, #1853, #1857, #1864, #1872, #1875, #1877, #1884, #1886, #1901, #1904, #1908, #1915, #1920, #1926 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 5 | #1859 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=0.9, MATERIAL<=4, SPAN<=9, T-OR-D<=9, TYPE<=5) [RHS<=5]` | #1779, #1800, #1871 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1851 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #1781, #1782, #1787, #1794, #1814, #1846, #1867, #1873, #1883, #1905, #1906, #1907, #1909, #1910, #1925, #1927 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1783 `LOCATION <- (LANES<=0.9, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1822, #1830, #1855, #1858, #1876, #1930 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 5 | #1841 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #1784, #1799, #1806, #1807, #1868, #1898 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 5 | #1828 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #1789, #1792, #1879, #1880, #1928, #1929 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 5 | #1791 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=5]` | #1882 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1893 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #1795, #1843 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1796 `LOCATION <- (ERECTED<=9, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=5]` | #1892 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1903 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=9, TYPE<=6) [RHS<=5]` | #1816, #1850 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1819 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=5]` | #1913, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1878 `LOCATION <- (ERECTED<=2, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #1832, #1847, #1897 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 5 | #1842 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=5]` | #1860, #1889, #1890, #1924 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1885 `LOCATION <- (LANES<=0.9, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=5]` | #1870, #1902 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1914 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1881, #1918 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1912 `LOCATION <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=5]` | #1899 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1977 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1931, #1950, #1961, #1975, #1978, #1980, #1996, #2000 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1971 `LOCATION <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #1932, #1935, #1936, #1939, #1941, #1943, #1944, #1945, #1951, #1952, #1953, #1954, #1963, #1965, #1968, #1969, #1970, #1973, #1984, #1986, #1990, #1991, #1992, #1993, #1994, #1997, #2003, #2004, #2006, #2007, #2008, #2010, #2011, #2013, #2014, #2019, #2020, #2021, #2022, #2023, #2026, #2027, #2029, #2030, #2031, #2036, #2037 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1946 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=4]` | #1949, #1981, #1995, #2001, #2009, #2032 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 4 | #1948 `LOCATION <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #1957, #1962, #1967, #1998, #2015, #2024, #2040, #2041 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 4 | #1987 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=9) [RHS<=4]` | #1958, #1983, #1989, #1999, #2002, #2016 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2070 `LOCATION <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #2042, #2054, #2060, #2076, #2099, #2116, #2119, #2129, #2134, #2135 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 3 | #2049 `LOCATION <- (ID<=1, LENGTH<=0, RIVER<=9, SPAN<=5) [RHS<=3]` | #2043, #2044, #2045, #2056, #2063, #2069, #2071, #2072, #2079, #2080, #2084, #2086, #2087, #2106, #2115, #2130, #2132, #2141, #2142, #2143, #2146, #2156, #2161, #2162 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 3 | #2074 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #2050, #2053, #2057, #2083, #2094, #2104, #2113, #2131, #2137, #2144, #2153, #2159, #2166 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 3 | #2168 `LOCATION <- (ERECTED<=0, LENGTH<=30) [RHS<=3]` | #2051, #2052, #2061, #2066, #2067, #2100, #2102, #2105, #2107, #2112, #2149, #2151, #2155 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 3 | #2082 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=3]` | #2103, #2118, #2120 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #2128 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #2085, #2108, #2147, #2164 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #2117 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #2123, #2126 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #2170 `LOCATION <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=3) [RHS<=2]` | #2171, #2183, #2185, #2189, #2193, #2194, #2195, #2197, #2198, #2200, #2213, #2214, #2220, #2223, #2228, #2229, #2231, #2240, #2242, #2243, #2246, #2249, #2250, #2253, #2254, #2255, #2257, #2258, #2260, #2261, #2268, #2270, #2271, #2273, #2276, #2278, #2285, #2286, #2288, #2289, #2295, #2297 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 2 | #2211 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #2178, #2184, #2187, #2190, #2196, #2207, #2208, #2209, #2217, #2218, #2224, #2236, #2237, #2238, #2241, #2252, #2256, #2259, #2267, #2277, #2279, #2290, #2292, #2293, #2296, #2298 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #2188 `LOCATION <- (ERECTED<=0, LENGTH<=90, TYPE<=5) [RHS<=2]` | #2245, #2266, #2291 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 1 | #2315 `LOCATION <- (ERECTED<=0, LENGTH<=70, TYPE<=5) [RHS<=1]` | #2299, #2300, #2301, #2302, #2303, #2304, #2305, #2306, #2307, #2308, #2310, #2311, #2312, #2313, #2314, #2316, #2318, #2319, #2320, #2321, #2322, #2323, #2324, #2326, #2327, #2328, #2329, #2330, #2331, #2333, #2334, #2335, #2336, #2337, #2338, #2339, #2340, #2341, #2342, #2343, #2344, #2345, #2346, #2347, #2348, #2349, #2350, #2351, #2352, #2353, #2355, #2356 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2403 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2520 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #2404, #2517 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2406 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #2434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2407 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=4, TYPE<=5) [RHS<=7]` | #2415, #2474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2408 `PURPOSE <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=7]` | #2510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2442 `PURPOSE <- (ERECTED<=3, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=7]` | #2410, #2465, #2496 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2494 `PURPOSE <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=0) [RHS<=7]` | #2411, #2458 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2551 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #2412, #2433, #2437 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2414 `PURPOSE <- (ERECTED<=6, LENGTH<=90, SPAN<=3) [RHS<=7]` | #2515 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2416 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #2447, #2485 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2419 `PURPOSE <- (ERECTED<=3, LENGTH<=80, RIVER<=9) [RHS<=7]` | #2478 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2484 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #2420, #2542 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2427, #2428 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2472 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2426 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2476, #2541 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2522 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2435 `PURPOSE <- (ERECTED<=9, LENGTH<=90, TYPE<=3) [RHS<=7]` | #2527 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2440, #2495, #2534 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2446 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2504, #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2525 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2455, #2497 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2492 `PURPOSE <- (ERECTED<=2, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #2456, #2526 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2459 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9, RIVER<=9) [RHS<=7]` | #2486, #2487 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2479, #2480, #2521 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2475 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #2477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2505, #2506 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2508 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #2502 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2513, #2519, #2529 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2555, #2556, #2558, #2559, #2561, #2563, #2564, #2565, #2566, #2567, #2568, #2569, #2570, #2571, #2572, #2573, #2574, #2576, #2577, #2581, #2582, #2585, #2586, #2587, #2589, #2590 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2594, #2596, #2598, #2601, #2603, #2604, #2606, #2607, #2608, #2610, #2613, #2614, #2617, #2619 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2593 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2609, #2611, #2618 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #2658 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2622, #2628, #2633, #2634, #2635, #2652, #2653, #2660, #2661, #2665, #2667, #2669, #2672, #2675, #2680, #2681, #2682, #2686, #2690, #2691, #2696, #2697, #2698, #2702, #2703, #2704, #2707, #2708, #2710, #2712, #2713, #2714, #2715, #2717, #2718, #2725, #2726, #2727, #2730, #2731, #2736, #2745, #2753, #2755, #2756, #2760, #2761, #2766, #2786, #2792, #2793, #2811, #2841, #2844, #2845, #2868, #2869, #2871, #2872, #2877, #2880, #2884, #2888, #2890, #2896, #2897, #2899, #2900, #2901, #2904, #2911, #2914, #2916, #2920, #2921, #2922, #2923, #2925, #2932, #2936, #2942, #2947, #2953, #2955, #2962, #2963, #2966, #2968, #2976, #2977, #2980, #2986, #2988, #2990, #3000, #3001, #3004, #3005, #3008, #3021, #3040, #3047, #3051, #3052, #3059, #3060, #3065, #3066, #3088, #3090, #3093, #3097, #3098, #3099, #3100, #3101, #3109, #3116, #3117, #3128, #3132, #3133, #3138 | condizione ridondante × 122; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2663 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=9, TYPE<=4) [RHS<=0]` | #2627, #2673 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2744 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #2629, #2674, #2813, #2815, #2834, #2836, #2838, #2842, #2843, #2863, #2864, #2866, #2867 | condizione ridondante × 13 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2769, #2817, #2818, #2819, #3084, #3118, #3119 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2631 `PURPOSE <- (ERECTED<=4, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #2632, #2716, #2765, #2822, #2913, #3003, #3089 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #3113 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #2637 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #3034 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2638, #2654, #2885, #2928, #2975, #3111 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2644 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #2823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2645 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2833, #3036, #3074 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2655 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2656, #2657, #2659, #2662, #2670, #2679, #2705, #2759, #2775, #2840, #2883, #2889, #2905, #2910, #2924, #2941, #2981, #2994, #2995, #3007, #3011, #3012, #3020, #3024, #3039, #3041, #3044, #3048, #3049, #3086, #3087, #3114, #3122, #3127, #3129, #3130 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2832 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #2728, #2944, #2973, #2974, #3032, #3035 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #2737 `PURPOSE <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, TYPE<=5) [RHS<=0]` | #2848, #2893, #2895, #3061, #3141 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2751 `PURPOSE <- (LANES<=0.9, LENGTH<=0, LOCATION<=9, REL-L<=1, SPAN<=5) [RHS<=0]` | #2752, #2927, #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2954 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2917, #3091 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2946 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=0]` | #3107, #3112 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3142 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, TYPE<=7) [RHS<=0]` | #3025 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #3083 `PURPOSE <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=0, T-OR-D<=9) [RHS<=0]` | #3121 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #3208 `LENGTH <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=50]` | #3197, #3199, #3206, #3207 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 20 | #3265 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=20]` | #3216, #3217, #3218, #3219, #3220, #3227, #3228, #3230, #3232, #3233, #3234, #3235, #3238, #3239, #3240, #3243, #3244, #3245, #3252, #3253, #3255, #3256, #3257, #3259, #3261, #3262, #3266, #3267, #3270, #3271, #3277, #3279, #3280, #3281, #3282, #3284, #3286, #3289, #3291, #3295, #3297 | condizione ridondante × 41 |
| RHS=LENGTH, soglia 20 | #3251 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=20]` | #3247, #3248, #3254, #3258, #3260, #3273, #3278, #3283, #3285, #3287, #3288, #3290, #3294, #3296 | condizione ridondante × 14 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3325 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #3302, #3303, #3304, #3310, #3311, #3315, #3316, #3317, #3322, #3330, #3331, #3332, #3335, #3339, #3342, #3343, #3344, #3357, #3364, #3365, #3368, #3369, #3370, #3371, #3372, #3373, #3374, #3375, #3376, #3384, #3385, #3388, #3389, #3392, #3393, #3394, #3395, #3397, #3398, #3404, #3413, #3419, #3426, #3427, #3428 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #3362 `LENGTH <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #3308, #3366, #3367 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3970 `LANES <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=0]` | #3454, #4073, #4074 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #4047 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #3791, #4019 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4121, #4132, #4133, #4152, #4155, #4158, #4173, #4178, #4191, #4202, #4209, #4214, #4234, #4251, #4277, #4281, #4283, #4302, #4327, #4358, #4359, #4379, #4380, #4390, #4395, #4397, #4412, #4415, #4424, #4430, #4433, #4434, #4435, #4441, #4442, #4443, #4465, #4498, #4515, #4517, #4524, #4543, #4545, #4658, #4667, #4683, #4690, #4692, #4693, #4696, #4697, #4698, #4699, #4701 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4588 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4147, #4156, #4165, #4177, #4182, #4224, #4240, #4347, #4421, #4501, #4510, #4514, #4548, #4589, #4655, #4677 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4138 `CLEAR-G <- (LENGTH<=90, LOCATION<=0, TYPE<=4) [RHS<=0]` | #4125, #4229, #4254, #4258, #4345, #4385, #4429, #4432, #4437, #4653, #4689 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4134 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4148, #4153, #4157, #4166, #4174, #4181, #4204, #4210, #4233, #4247, #4249, #4250, #4260, #4276, #4280, #4282, #4290, #4291, #4305, #4308, #4319, #4330, #4342, #4381, #4384, #4387, #4388, #4422, #4466, #4480, #4506, #4516, #4523, #4526, #4534, #4544, #4546, #4551, #4565, #4576, #4577, #4579, #4591, #4592, #4602, #4607, #4608, #4609, #4615, #4616, #4619, #4621, #4624, #4635, #4636, #4637, #4638, #4641, #4642, #4644, #4650, #4651, #4652, #4654, #4656, #4688, #4708, #4712, #4713, #4714 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 19 |
| RHS=CLEAR-G, soglia 0 | #4723 `CLEAR-G <- (ERECTED<=0, LENGTH<=30) [RHS<=0]` | #4137, #4149, #4150, #4151, #4167, #4168, #4169, #4286, #4300, #4301, #4360, #4392, #4447, #4521, #4522, #4537, #4538, #4542, #4564, #4678 | condizione ridondante × 20 |
| RHS=CLEAR-G, soglia 0 | #4645 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=0]` | #4144, #4196, #4212 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4154 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4193, #4269, #4298, #4391, #4407, #4539, #4553, #4554, #4555, #4567, #4568, #4575, #4661 | condizione ridondante × 13 |
| RHS=CLEAR-G, soglia 0 | #4161 `CLEAR-G <- (LENGTH<=40, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #4211, #4525 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4163, #4405, #4549 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4201 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #4170, #4273, #4328 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4171 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4719 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #4175, #4176, #4188, #4189, #4205, #4238, #4271, #4295, #4334, #4427, #4428, #4446, #4528, #4540, #4578, #4598, #4599, #4600, #4605, #4617, #4618 | condizione ridondante × 21 |
| RHS=CLEAR-G, soglia 0 | #4199 `CLEAR-G <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #4179, #4180, #4227, #4403 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4203, #4239, #4265, #4329, #4378, #4396, #4398, #4399, #4404, #4492, #4512, #4559, #4603, #4604, #4682 | condizione ridondante × 15 |
| RHS=CLEAR-G, soglia 0 | #4207 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4272, #4296, #4406, #4513, #4610, #4627, #4632, #4657 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4208 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4270, #4287, #4332, #4527, #4626 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4226 `CLEAR-G <- (LENGTH<=10, MATERIAL<=4, RIVER<=1, TYPE<=7) [RHS<=0]` | #4532, #4536 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4263 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4680 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4264 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4320, #4321 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4299 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4679 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4323 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4375 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4325 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #4376 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4531 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4326 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4383 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=2, RIVER<=9, SPAN<=5) [RHS<=0]` | #4491 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4440 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=0]` | #4478, #4705, #4706, #4707 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4569 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #4535, #4614 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4725, #4762, #4768, #4774, #4775, #4776, #4789, #4833, #4878, #4879, #4880, #4916, #4917, #4943, #4949, #4983, #4984, #5071, #5081, #5098, #5099, #5194, #5195 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4726 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4816, #4902, #5010, #5161 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4834 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #4728, #4974, #4997, #4998 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4730 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4886, #5103, #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4733 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4734, #4818, #4889 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #5178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4740 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #4973, #5111, #5162 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4741, #4849, #5014, #5172 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4824 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #4742, #4897, #4992, #5015 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4894 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #4743, #4756, #5114 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5000 `T-OR-D <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #4744, #4870, #4951, #5075 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #5193 `T-OR-D <- (ERECTED<=9, LENGTH<=10) [RHS<=0]` | #4747, #4748, #4811, #4813, #4829, #4831, #4891, #4900, #4925, #4926, #4961, #5058, #5080, #5086, #5124, #5127, #5128 | condizione ridondante × 17 |
| RHS=T-OR-D, soglia 0 | #5143 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4749, #4777, #4781, #4786, #4820, #5061, #5150 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4800 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #4751, #4752, #4753, #4769, #4771, #4856, #4859, #4860, #4919, #4921, #5042 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #4755 `T-OR-D <- (ERECTED<=3, LANES<=0.9, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #5170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4909 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, REL-L<=0) [RHS<=0]` | #4757, #5006, #5051 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5168 `T-OR-D <- (ERECTED<=4, LOCATION<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #4759, #4884, #5060 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4796 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #4760, #4846, #4896, #4942, #5022 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4765 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=9, TYPE<=5) [RHS<=0]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5092 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #4766, #5149 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5082 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4767, #4806, #4893 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4773 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4825 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #4778, #4785, #4787, #4794, #4795, #4855, #4875, #4877, #4960, #5038, #5090, #5096, #5100, #5102, #5137, #5138 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #5009 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #4779, #4803, #4805, #5088 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4780, #4882, #4901, #5073, #5129 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4970 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #4782, #5030, #5198 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5142 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=4, SPAN<=9) [RHS<=0]` | #4788, #4854, #5062, #5152 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5188 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4791, #4842, #4843, #4853, #5035, #5182 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4862 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4797, #4885, #4898, #5139 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4952 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #4798 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4799 `T-OR-D <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5011 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=0]` | #4804, #4810, #5157 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4956 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4809, #4869, #4937, #4950, #4999 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4814 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #4815, #4817, #4836, #4837, #4883, #4888, #4905, #4906, #5028, #5106 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4819 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4844, #4931, #4982, #5016, #5091, #5120, #5196 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4826 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=40) [RHS<=0]` | #4851, #4910, #4963 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4904 `T-OR-D <- (ERECTED<=3, LOCATION<=4, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #4838, #4945, #4946, #4947 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4958 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, TYPE<=4) [RHS<=0]` | #4839, #4840, #5113 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4845 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #4867, #4993 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4913 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #4847, #5021 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4850 `T-OR-D <- (LENGTH<=40, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5001, #5053, #5175 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4857 `T-OR-D <- (ERECTED<=2, ID<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4918, #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4899, #4920, #5041, #5043 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4861 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=0]` | #5032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5163 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #4863, #4912, #5110, #5184 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5003 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #4866, #4868, #4933, #5167 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #5185 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, TYPE<=5) [RHS<=0]` | #4872 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5083 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=6) [RHS<=0]` | #4892 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | #4895, #4959, #5026, #5027, #5044, #5045, #5068, #5069, #5104, #5186 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #4944, #5064, #5077, #5146, #5166 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #4957 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5054 `T-OR-D <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4938, #5029, #5033, #5174, #5176 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #5151 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=2, REL-L<=9) [RHS<=0]` | #4939, #5076 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5093 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4940 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4964 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=40, LOCATION<=9) [RHS<=0]` | #5123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4969 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #5007, #5037, #5197 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4971 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=9, TYPE<=5) [RHS<=0]` | #5095, #5130 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4976 `T-OR-D <- (CLEAR-G<=9, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #5156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4977 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4978 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4980 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=0.9, TYPE<=4) [RHS<=0]` | #5131 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4990 `T-OR-D <- (ERECTED<=3, LOCATION<=7, PURPOSE<=6, REL-L<=1, RIVER<=9, TYPE<=4) [RHS<=0]` | #4991, #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5002 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5055, #5173 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5020 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #5004 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5008 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #5121, #5122 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5094 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #5031, #5169, #5183 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5048 `T-OR-D <- (ERECTED<=1, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5141 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5057 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, REL-L<=1) [RHS<=0]` | #5097, #5119 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5165 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #5063 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5171 `T-OR-D <- (LENGTH<=40, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #5065 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5147 `T-OR-D <- (LENGTH<=40, LOCATION<=1, MATERIAL<=4, PURPOSE<=6) [RHS<=0]` | #5158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5200 `MATERIAL <- (ERECTED<=6, LOCATION<=9) [RHS<=5]` | #5210, #5218 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5227 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5245 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5228 `MATERIAL <- (ERECTED<=9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5288, #5307, #5404 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5230, #5367, #5428, #5452, #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5242, #5314 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5356 `MATERIAL <- (ERECTED<=9, ID<=2, LOCATION<=1, PURPOSE<=6) [RHS<=3]` | #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5506, #5546, #5547, #5548, #5696, #5955, #5956 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5504 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5570, #5665, #5918 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5505 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #5569, #5775, #5979 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5511, #5644, #5804, #5821, #5902, #5924, #5946, #5969, #5993 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #5627 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5562, #5689, #5765, #5967, #5995 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5664, #5973 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6044 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6049 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6113 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=4, T-OR-D<=9) [RHS<=6]` | #6056, #6057, #6064, #6065, #6073, #6096, #6105, #6107, #6118, #6144 | condizione ridondante × 10 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6083 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6072, #6116 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6076 `SPAN <- (LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=6]` | #6198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6112 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #6081, #6084, #6129, #6148, #6166, #6170, #6201 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6087 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6174 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6088 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6089 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6094 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=7, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #6134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6101, #6117, #6142, #6207 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6163 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #6179, #6181, #6182, #6187, #6188, #6193, #6194, #6195, #6196, #6202, #6203, #6213 | condizione ridondante × 12 |
| RHS=SPAN, soglia 6 | #6185 `SPAN <- (LENGTH<=90, LOCATION<=2, RIVER<=9) [RHS<=6]` | #6214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #6226 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #6225 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6514 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #6282, #6326, #6329, #6342, #6348, #6458, #6481, #6517 | condizione ridondante × 8 |
| RHS=SPAN, soglia 0 | #6322 `SPAN <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #6287, #6316, #6319, #6347, #6362, #6477, #6494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6300 `SPAN <- (ERECTED<=2, ID<=1, LENGTH<=90, TYPE<=5) [RHS<=0]` | #6288, #6415, #6419, #6534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6310 `SPAN <- (ERECTED<=9, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #6370, #6397 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6479 `SPAN <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #6323, #6334 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6332 `SPAN <- (ERECTED<=0, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #6384, #6483 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6343 `SPAN <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #6469 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6344 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90) [RHS<=0]` | #6527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6550 `SPAN <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #6480 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6554, #6562, #6563, #6575, #6595, #6604, #6613, #6627, #6670, #6671, #6676, #6678, #6679, #6680, #6707, #6709, #6721, #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582, #6619, #6745 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6732 `REL-L <- (ID<=1, LANES<=0.9, MATERIAL<=4, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6557 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6660 `REL-L <- (ID<=1, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6558, #6614, #6669, #6710 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6565, #6576, #6577, #6578, #6580, #6590, #6610, #6633, #6643 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6698, #6699 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6567 `REL-L <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=9) [RHS<=2]` | #6573, #6587, #6622, #6663, #6792 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6572, #6581, #6603, #6612, #6646, #6681, #6682, #6711, #6718, #6724, #6725, #6726, #6746, #6756, #6757, #6785, #6790 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #6608 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6574, #6632 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6579, #6667, #6734, #6748 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6583 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #6712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6584, #6598, #6599, #6600, #6637, #6688, #6693, #6696, #6713, #6807 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6588 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6589, #6616, #6776 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6591 `REL-L <- (ERECTED<=9, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #6592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6594 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6623 `REL-L <- (LENGTH<=30, LOCATION<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6597, #6625, #6674 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6602, #6664 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6606 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6768 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6609, #6626, #6685 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6813 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #6618, #6796 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6635 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=7, TYPE<=5) [RHS<=2]` | #6624, #6729 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6705 `REL-L <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6629, #6644, #6648, #6659, #6702, #6741, #6760, #6780, #6811 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6636 `REL-L <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6662, #6812 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6641 `REL-L <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6658 `REL-L <- (LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=2]` | #6649, #6686, #6781 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6653 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6651 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6758, #6786, #6795 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6666 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #6689, #6697, #6743, #6773, #6791 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6668, #6737 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6672 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6715 `REL-L <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5, TYPE<=5) [RHS<=2]` | #6673, #6687, #6690, #6731, #6739, #6761, #6783 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6782, #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6700 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=9, TYPE<=7) [RHS<=2]` | #6744, #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6722, #6733, #6750, #6751 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6740, #6742 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6759, #6765, #6784, #6787 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6762 `REL-L <- (ERECTED<=9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6754 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6806 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6771 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6825 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #6816, #6849, #6878, #6890, #6891, #6892, #6893, #6894, #6895, #6946, #6966, #6979, #7026, #7033, #7071, #7073, #7079, #7090, #7123, #7132 | condizione ridondante × 20 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6842, #6866, #6867, #6912, #6913, #7047, #7057, #7091 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #6917 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=1]` | #6821, #6919, #6944, #6997, #7128 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #6885 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=90, TYPE<=4) [RHS<=1]` | #6827, #6887, #6923, #6945, #6996, #7013, #7066, #7119, #7121 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #6915 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6840, #6855, #6900, #6925, #7027, #7063, #7137 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6845, #6952, #6953 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6844 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6931, #6933, #6950, #6971, #6984, #7007, #7096, #7104 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7022 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=6, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6857, #6858, #6863, #6864, #6941, #7044, #7045, #7061, #7062, #7076, #7078 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6861 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7018 `REL-L <- (ERECTED<=0, LENGTH<=70, T-OR-D<=9) [RHS<=1]` | #6865, #6964, #7093 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6874 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, T-OR-D<=9) [RHS<=1]` | #6926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6889 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=5, SPAN<=9, T-OR-D<=9) [RHS<=1]` | #7135 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6906 `REL-L <- (ERECTED<=9, LENGTH<=70, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #6907, #6908, #6963, #6975, #6976, #7043, #7046, #7060, #7074, #7075, #7082, #7083, #7084, #7117 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 1 | #6918 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6942 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6920 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #6998, #7129 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6929 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=4) [RHS<=1]` | #6980, #7020, #7118 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #7097 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #6932, #6934, #6951, #6973, #6987, #7004, #7105 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7049 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=9) [RHS<=1]` | #7001, #7006, #7095, #7102, #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7002 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=1]` | #7065 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7003 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #7037 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7023 `REL-L <- (ERECTED<=9, ID<=1, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #7025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7120 `REL-L <- (ERECTED<=3, LENGTH<=90, SPAN<=5, TYPE<=4) [RHS<=1]` | #7094, #7140 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7214 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7146, #7166, #7167, #7168, #7169, #7170, #7213, #7216, #7218, #7219, #7220, #7225, #7241, #7242, #7243, #7248, #7250, #7251, #7255, #7256, #7257, #7258, #7259, #7260, #7266, #7268, #7280, #7281, #7287, #7289, #7292, #7293, #7295, #7298, #7303, #7304, #7311, #7314, #7317, #7339, #7344, #7345, #7367, #7370, #7377, #7380, #7384, #7403, #7404, #7412, #7413, #7432, #7445, #7446, #7468, #7475, #7476, #7477, #7479, #7481, #7488, #7489, #7497, #7509, #7513, #7514, #7515, #7516, #7517, #7527, #7528, #7538, #7539, #7544, #7547, #7549, #7552, #7553, #7554, #7555, #7556, #7557, #7562, #7563, #7569, #7576, #7580, #7581, #7585, #7586, #7587, #7591, #7592, #7607, #7609, #7621, #7623, #7624, #7628, #7629, #7630, #7647, #7648, #7649, #7656, #7666, #7669, #7670, #7676 | condizione ridondante × 99; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7567, #7568 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7472 `REL-L <- (ERECTED<=0, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #7346, #7347, #7364, #7442, #7461, #7499, #7525, #7613, #7651 | condizione ridondante × 9 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7700 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=90, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #7730, #7748, #7849, #7878, #7903 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #7827 `TYPE <- (LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7701, #7738, #7816 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7702 `TYPE <- (ID<=3, LENGTH<=70, MATERIAL<=2, RIVER<=9, SPAN<=5) [RHS<=7]` | #7830, #7876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7703 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #7828, #7829, #7831, #7900 | sbilanciata × 4 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7796, #7799 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7715 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #7705, #7726, #7774 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7836 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #7706 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7708 `TYPE <- (ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=7]` | #7837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7709 `TYPE <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=7]` | #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7711 `TYPE <- (ERECTED<=2, LENGTH<=90, SPAN<=5) [RHS<=7]` | #7713, #7719, #7764, #7803, #7848, #7882 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7712 `TYPE <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7739, #7770, #7874, #7877, #7892, #7893 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 7 | #7906 `TYPE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #7714, #7763, #7792, #7865, #7887, #7899, #7902 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #7907 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #7720 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7721 `TYPE <- (ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7790 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7884 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7725, #7889 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7743 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=90, REL-L<=9) [RHS<=7]` | #7731, #7752, #7871, #7891 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7732 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7765 `TYPE <- (ERECTED<=9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7734, #7842, #7855, #7885 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7736 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #7800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7740 `TYPE <- (ERECTED<=2, ID<=1, LENGTH<=90) [RHS<=7]` | #7835, #7851, #7880 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7742 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #7758, #7780, #7788, #7819, #7841, #7843, #7858, #7867 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7745 `TYPE <- (LENGTH<=90, LOCATION<=0, MATERIAL<=4) [RHS<=7]` | #7772, #7879 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7798 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7753 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=60, MATERIAL<=2) [RHS<=7]` | #7872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7822 `TYPE <- (LENGTH<=90, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=7]` | #7756 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7759 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7760 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=9) [RHS<=7]` | #7797, #7864 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7761 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #7813, #7833, #7850, #7856, #7859, #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 7 | #7762 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=1) [RHS<=7]` | #7866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7766 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7768 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7775 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7825, #7861 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7786, #7863 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7777 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7862 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7778 `TYPE <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=7]` | #7847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7886 `TYPE <- (ERECTED<=5, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7783, #7814, #7901 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7817 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #7791, #7869 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7845 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #7795 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7890 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7824 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #7809, #7873 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7868 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7811, #7834 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7826 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8177 `TYPE <- (ERECTED<=2, LENGTH<=60, REL-L<=1) [RHS<=6]` | #7909, #7951, #7955, #8006, #8025, #8064, #8088, #8111, #8158, #8178, #8182, #8200, #8213 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8082 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=90) [RHS<=6]` | #7910, #7993, #7998, #8061, #8095, #8106, #8147, #8169, #8212 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #8202 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7911 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8001 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #7915, #7938, #7940, #7964, #7977, #8079, #8138, #8142, #8161, #8171, #8217 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7916 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #7931, #8004, #8053, #8122, #8168 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #7917, #8098, #8151, #8206, #8207 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #7927, #8066, #8100, #8152 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #7921 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #7934, #7945, #7948, #7965, #7969, #7971, #7975, #7982, #7984, #7997, #8023, #8028, #8033, #8039, #8046, #8049, #8069, #8083, #8090, #8092, #8104, #8131, #8148, #8150, #8159, #8170, #8192, #8193, #8194, #8196 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #7928 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #7932, #7936, #7941, #7943, #7944, #7949, #7958, #7966, #7974, #7985, #8008, #8015, #8016, #8019, #8020, #8021, #8024, #8029, #8037, #8044, #8052, #8055, #8059, #8070, #8093, #8105, #8108, #8115, #8120, #8129, #8140, #8183, #8187 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7929 `TYPE <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=6]` | #7954, #8153 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8145 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=9) [RHS<=6]` | #7937, #7939, #7979, #8000, #8027, #8077, #8102, #8116, #8219 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #7942 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=9) [RHS<=6]` | #7991, #8112 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8048 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #7946, #7992, #8137, #8139, #8164 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #7995 `TYPE <- (ERECTED<=0, LANES<=0.9, REL-L<=0) [RHS<=6]` | #7953, #8050, #8076, #8125, #8143 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #7960 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, REL-L<=1) [RHS<=6]` | #7961, #7972, #7973, #8054, #8056, #8058, #8113, #8114, #8121, #8132 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #8089 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=60, REL-L<=1) [RHS<=6]` | #7962, #8043, #8067, #8074, #8126, #8189 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #8013 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #7981, #8003, #8051 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8167 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7987 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8010 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.9) [RHS<=6]` | #8081 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8032 `TYPE <- (ERECTED<=3, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #8012, #8063, #8084 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8165 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #8062, #8144, #8191, #8205, #8214 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8109 `TYPE <- (ERECTED<=0, LENGTH<=90, T-OR-D<=9) [RHS<=6]` | #8072, #8101, #8103, #8130, #8176, #8184 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8209 `TYPE <- (ERECTED<=0, LANES<=0.9, LOCATION<=9, REL-L<=1) [RHS<=6]` | #8110 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8128 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #8174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8201 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #8203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8230 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #8223, #8229, #8240, #8247, #8310 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #8228 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #8225, #8232, #8242, #8264, #8265, #8282, #8327 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8252 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #8233, #8239, #8245, #8256, #8262, #8268, #8274, #8280, #8291, #8292, #8300, #8322, #8326, #8332 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #8260 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #8235, #8273 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8302 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #8236, #8237, #8248, #8250, #8251, #8271, #8278, #8279, #8284, #8287, #8294, #8295, #8298, #8299, #8307, #8311, #8313, #8314, #8316, #8317, #8318, #8325 | condizione ridondante × 22 |
| RHS=TYPE, soglia 5 | #8305 `TYPE <- (ERECTED<=0, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #8254, #8277, #8306 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8329 `TYPE <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=70, T-OR-D<=9) [RHS<=5]` | #8286 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8616 `TYPE <- (ERECTED<=1, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #8345, #8372, #8379, #8388, #8389, #8423, #8424, #8425, #8433, #8435, #8437, #8439, #8442, #8464, #8467, #8468, #8469, #8476, #8477, #8490, #8491, #8492, #8511, #8512, #8555, #8564, #8577, #8583, #8588, #8600, #8601, #8602, #8611, #8637, #8639, #8642, #8654, #8663, #8699, #8712, #8713, #8749, #8755, #8772, #8779, #8782, #8783, #8785, #8788, #8817, #8834, #8840, #8858, #8862, #8872, #8880, #8890, #8894, #8903, #8921 | condizione ridondante × 60 |
| RHS=TYPE, soglia 0 | #8347 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8349, #8355, #8363, #8369, #8440, #8533, #8591, #8634, #8708, #8839, #8951 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #8382 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=4, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #8352, #8383, #8384, #8386, #8428, #8429, #8430, #8507, #8566, #8567, #8631, #8687, #8892, #8953 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 0 | #8808 `TYPE <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90, REL-L<=1) [RHS<=0]` | #8367, #8399, #8456, #8516, #8539, #8552, #8665, #8784, #8825, #8910, #8927, #8959 | condizione ridondante × 12 |
| RHS=TYPE, soglia 0 | #8681 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #8377, #8397, #8408, #8409, #8411, #8427, #8443, #8479, #8481, #8495, #8504, #8505, #8506, #8521, #8523, #8536, #8538, #8541, #8542, #8544, #8546, #8547, #8629, #8635, #8656, #8678, #8694, #8711, #8737, #8739, #8740, #8767, #8777, #8793, #8796, #8811, #8814, #8820, #8824, #8829, #8831, #8832, #8838, #8846, #8866, #8867, #8868, #8869, #8887, #8888, #8905, #8908, #8915, #8947 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8809 `TYPE <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #8415, #8416, #8457, #8475, #8508, #8517, #8573, #8574, #8677, #8714, #8728, #8756, #8810, #8816, #8897, #8909, #8911, #8938, #8941, #8942 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #8498 `TYPE <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #8875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8549 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=3, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #8499, #8551, #8679, #8761, #8812, #8898, #8928, #8929 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8531 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=0]` | #8584, #8876 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #8676 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, SPAN<=5) [RHS<=0]` | #8548, #8633, #8650, #8680, #8685, #8726, #8776, #8798, #8813, #8815, #8828, #8830, #8859 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8612 `TYPE <- (ERECTED<=0, LENGTH<=90, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8624, #8638, #8641, #8649, #8662, #8671, #8707, #8718, #8754, #8760, #8774, #8885, #8893, #8900, #8916, #8937 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 0 | #8613 `TYPE <- (ERECTED<=2, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8738 `TYPE <- (ERECTED<=0, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #8614, #8725, #8762 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #8643 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #8819, #8842 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8939 `TYPE <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=60, T-OR-D<=9) [RHS<=0]` | #8664, #8672, #8724, #8729, #8770, #8889, #8949, #8960 | condizione ridondante × 8 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 7680 | `TYPE <- (LANES<=0.9) [RHS<=8]` | 315 |
| 7683 | `TYPE <- (T-OR-D<=9) [RHS<=8]` | 696 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 47.13%; il minimo è 47.13%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6054 regole riduce il termine quadratico di circa **2.2 volte** ((8961/6054)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5367 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_2/soglia_9/rfd_potate_bridges_56_2_soglia_9.csv`
