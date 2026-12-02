# Potatura semantica delle RFD — bridges_56_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_56_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6244 |
| RFD rimosse | 2717 |
| Riduzione | 30.3% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6244 |
| Cluster con più di una RFD | 577 |
| Cluster da una sola RFD | 5667 |
| RFD con donor set vuoto (non fuse) | 5387 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.06x |

## Lettura del risultato

La riduzione è 30.3% (2717 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 577 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 2 regole; rappresentante scelta: #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4959 | `T-OR-D <- (CLEAR-G<=9, ID<=2, LANES<=0.9, LENGTH<=70, TYPE<=4) [RHS<=0]` | 5 | 13 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 5066 | `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | 4 | 13 | 0.0000 | 0.0000 | **rappresentante** |

La regola #4959 ha 5 attributi LHS contro 4 di #5066, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=6. Cluster di 12 regole; rappresentante scelta: #1530 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1514 | `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LENGTH<=90, RIVER<=9) [RHS<=6]` | 5 | 6 | 1.6000 | 0.2000 | sbilanciata (somma distanze 1.6000 contro 0.4000) |
| 1530 | `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=6]` | 5 | 4 | 0.4000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1530 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1514 (1.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1187, #1190 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 9 | #1195 `LOCATION <- (ERECTED<=7, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=9]` | #1186, #1188, #1189, #1191, #1192, #1193, #1194 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #1225 `LOCATION <- (ERECTED<=0, LANES<=0.9, REL-L<=0, RIVER<=1) [RHS<=8]` | #1196, #1197, #1199, #1200, #1208, #1239 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 8 | #1201 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=8]` | #1253 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1205, #1216, #1217, #1218, #1231, #1243, #1248, #1258 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1206, #1207, #1214, #1215, #1228, #1255, #1259 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1204 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=9, TYPE<=6) [RHS<=8]` | #1212, #1213, #1219, #1247, #1252, #1254 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 8 | #1250 `LOCATION <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=8]` | #1209, #1230, #1249, #1262 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1211 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=8]` | #1229, #1240, #1242 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #1257 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=8]` | #1220, #1221 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1222 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=8]` | #1232, #1238 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1233 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1234, #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1256 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1264 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #1298, #1299, #1301, #1304, #1309, #1371, #1458 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1266 `LOCATION <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1267, #1281, #1282, #1283, #1332, #1399, #1416, #1421, #1429, #1449, #1454, #1478 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 7 | #1268 `LOCATION <- (ID<=1, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #1272, #1291, #1292, #1294, #1330, #1397 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1287, #1293, #1318, #1321, #1363, #1390, #1394, #1456 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1273 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #1297 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1383 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1275, #1277, #1280, #1323 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1278 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #1347, #1435, #1439 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #1457 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1279, #1365 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1285 `LOCATION <- (CLEAR-G<=9, ERECTED<=9, LANES<=0.9, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=7]` | #1296, #1349, #1406, #1441, #1453, #1459, #1465 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1288 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=9, TYPE<=5) [RHS<=7]` | #1290, #1317, #1319, #1320, #1473 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1295 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=7]` | #1422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | #1302, #1312, #1337, #1338, #1360, #1364, #1378, #1400, #1405, #1412, #1433, #1463 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 7 | #1401 `LOCATION <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #1303, #1328, #1329, #1369, #1370, #1372, #1419, #1448 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1344 `LOCATION <- (LANES<=0.9, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | #1305, #1306, #1326, #1336, #1339, #1398, #1404, #1411, #1417, #1427, #1430, #1450, #1455 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 7 | #1308 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LENGTH<=90, REL-L<=0) [RHS<=7]` | #1382 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1322 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=9, SPAN<=5) [RHS<=7]` | #1358, #1452, #1472 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #1327 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=7]` | #1345, #1403, #1424 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1375 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #1340, #1367, #1389, #1414, #1443, #1464 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1346 `LOCATION <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=9, TYPE<=6) [RHS<=7]` | #1468, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1426 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=90, REL-L<=0) [RHS<=7]` | #1348, #1376, #1474 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1436 `LOCATION <- (ERECTED<=9, LENGTH<=30, RIVER<=9, TYPE<=6) [RHS<=7]` | #1366 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1442 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1373 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1384 `LOCATION <- (ID<=2, LANES<=0.9, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=7]` | #1374, #1393, #1428, #1431, #1432, #1446 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1380 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=7]` | #1467 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1413 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1434 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #1445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1766 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=6]` | #1481, #1487, #1512, #1600, #1694, #1751, #1767 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1536 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=90, TYPE<=4) [RHS<=6]` | #1482, #1483, #1489, #1496, #1499, #1502, #1503, #1506, #1520, #1522, #1526, #1529, #1547, #1562, #1571, #1595, #1598, #1620, #1652, #1660, #1691, #1722, #1728 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1730 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #1486, #1504, #1541, #1551, #1552, #1553, #1554, #1555, #1559, #1560, #1561, #1569, #1570, #1572, #1575, #1580, #1590, #1601, #1602, #1603, #1608, #1619, #1630, #1632, #1637, #1678, #1679, #1680, #1684, #1688, #1705, #1707, #1708, #1711, #1727, #1731, #1733, #1734, #1735, #1765, #1773 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1596 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=30, RIVER<=9) [RHS<=6]` | #1488, #1497, #1597, #1635, #1726 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1565 `LOCATION <- (ERECTED<=3, LANES<=0.9, LENGTH<=40, REL-L<=0) [RHS<=6]` | #1492, #1500, #1519, #1557, #1578, #1589, #1591, #1610, #1631, #1633, #1645, #1646, #1653, #1663, #1666, #1667, #1668, #1696, #1706, #1709, #1746, #1752, #1761 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1494 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #1495, #1686 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1704 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=60, REL-L<=0) [RHS<=6]` | #1498, #1518, #1576, #1625, #1626, #1657, #1690, #1699, #1701, #1702, #1721, #1723 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 6 | #1501 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #1550, #1687 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #1703 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=90, REL-L<=1) [RHS<=6]` | #1505, #1517, #1577, #1681 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1507 `LOCATION <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=9) [RHS<=6]` | #1558, #1669, #1749, #1764 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1530 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=6]` | #1511, #1514, #1585, #1587, #1607, #1614, #1624, #1671, #1693, #1700, #1720 | condizione ridondante × 9; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1513 `LOCATION <- (LENGTH<=20, REL-L<=1, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #1609, #1617 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1524 `LOCATION <- (ERECTED<=6, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #1521, #1527, #1542, #1592, #1636, #1762 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 6 | #1579 `LOCATION <- (ERECTED<=6, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=6]` | #1539, #1540, #1548, #1606, #1611, #1615, #1642, #1644, #1695, #1725, #1744, #1745, #1753, #1759, #1760, #1769, #1772 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1672 `LOCATION <- (ERECTED<=1, LANES<=0.9, LENGTH<=90, TYPE<=4) [RHS<=6]` | #1556, #1593, #1612, #1641, #1647, #1677, #1714, #1740, #1756, #1774 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #1564 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=6]` | #1622, #1656, #1670, #1689, #1698, #1738, #1750, #1763 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1567 `LOCATION <- (ERECTED<=1, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=6]` | #1594, #1640, #1676, #1718, #1742 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #1583 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=30) [RHS<=6]` | #1568, #1581, #1732 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1604 `LOCATION <- (ERECTED<=6, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=9, TYPE<=5) [RHS<=6]` | #1573, #1621, #1658, #1771 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1634 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=9, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1588, #1651 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1623 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, LANES<=0.9, LENGTH<=60) [RHS<=6]` | #1736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1639 `LOCATION <- (ERECTED<=1, LENGTH<=30, TYPE<=6) [RHS<=6]` | #1673, #1674, #1754, #1755 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1685 `LOCATION <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #1664, #1719, #1743, #1768, #1770, #1775 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 5 | #1783 `LOCATION <- (LANES<=0.9, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1778, #1782, #1821, #1831, #1837, #1842, #1860, #1864, #1873, #1877, #1908 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 5 | #1841 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #1779, #1784, #1798, #1799, #1806, #1809, #1812, #1859, #1866, #1868, #1878, #1897 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 5 | #1785 `LOCATION <- (LENGTH<=30, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #1801, #1817, #1819, #1836, #1843, #1849, #1861, #1869, #1887, #1893, #1913, #1917, #1919 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1804 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #1786, #1797, #1808, #1811, #1832, #1848, #1852, #1862, #1871, #1894, #1896, #1916 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1851 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #1787, #1844, #1846, #1872, #1884, #1905, #1906, #1907 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 5 | #1788 `LOCATION <- (LENGTH<=10, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1888 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #1795, #1823, #1838, #1854, #1921, #1922 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 5 | #1796 `LOCATION <- (ERECTED<=9, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=5]` | #1800, #1807, #1810, #1826, #1847, #1865, #1875, #1895, #1900 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1825 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=5]` | #1892 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1914 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1881, #1918 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1912 `LOCATION <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=5]` | #1898 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1982 `LOCATION <- (CLEAR-G<=9, ERECTED<=6, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=9) [RHS<=4]` | #1931, #1975 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #1968 `LOCATION <- (ERECTED<=4, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=4]` | #1932, #1936, #1961, #1970, #1993, #2003, #2006, #2007, #2011, #2021, #2023, #2026, #2036 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 4 | #1942 `LOCATION <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=4]` | #1933, #1977, #1978, #1985, #1987, #1989, #2025 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 4 | #1935 `LOCATION <- (CLEAR-G<=9, ERECTED<=5, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=6) [RHS<=4]` | #2022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1937 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #2001, #2009 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #1938 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #1966 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1971 `LOCATION <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #1939, #1944, #1963, #1969, #1973, #1984, #1992, #1997, #2010, #2027, #2029, #2037 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1951 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=4]` | #1941, #1952, #1965, #2020 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1943 `LOCATION <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #1954, #1986, #2030 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #1945 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #1953, #1991, #2031 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1957 `LOCATION <- (ERECTED<=7, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #2002, #2015 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1988 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #1958, #1996, #2014 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #1960 `LOCATION <- (CLEAR-G<=9, ERECTED<=1, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=9) [RHS<=4]` | #1964 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1967 `LOCATION <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #1962, #1990, #1998, #2024, #2040, #2041 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 4 | #1983 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=4]` | #1999, #2000, #2016 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1994 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=90, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=4]` | #2004, #2008, #2019 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #2050 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LENGTH<=60, PURPOSE<=6) [RHS<=3]` | #2053, #2075, #2104, #2121, #2153 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2149 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=70) [RHS<=3]` | #2051, #2105, #2127 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #2168 `LOCATION <- (ERECTED<=0, LENGTH<=30) [RHS<=3]` | #2052, #2067, #2107, #2151 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #2064 `LOCATION <- (ERECTED<=3, LENGTH<=20, RIVER<=9) [RHS<=3]` | #2056, #2058, #2077, #2078, #2086, #2090, #2091, #2093, #2096, #2097, #2110, #2111, #2139, #2152, #2154, #2156, #2161 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 3 | #2074 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #2057, #2083, #2131 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #2061 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90, RIVER<=9) [RHS<=3]` | #2100, #2102, #2112 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2071 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=3]` | #2063, #2087, #2115, #2123 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2068 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LENGTH<=60, PURPOSE<=6, T-OR-D<=9) [RHS<=3]` | #2101, #2109, #2122, #2140, #2145, #2157, #2160 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 3 | #2094 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=3]` | #2113, #2166 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #2144 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=3]` | #2159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #2227 `LOCATION <- (ERECTED<=0, ID<=1, LENGTH<=90, TYPE<=5) [RHS<=2]` | #2172, #2182, #2202, #2203, #2206, #2216, #2233, #2281, #2283 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #2217 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #2178, #2187, #2190, #2259, #2279 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 2 | #2180 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, ID<=1, LENGTH<=60, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #2201, #2230, #2239, #2248, #2262 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 2 | #2184 `LOCATION <- (ERECTED<=3, LENGTH<=90, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=2]` | #2209, #2236, #2238, #2252, #2290 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #2188 `LOCATION <- (ERECTED<=0, LENGTH<=90, TYPE<=5) [RHS<=2]` | #2245, #2266 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 2 | #2196 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=90, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=2]` | #2267, #2277 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 2 | #2211 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #2207, #2208, #2218, #2237, #2296, #2298 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #2292 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #2224, #2241, #2256, #2293 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 2 | #2226 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=2]` | #2272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #2247 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #2287 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 1 | #2300 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #2345, #2350 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 1 | #2315 `LOCATION <- (ERECTED<=0, LENGTH<=70, TYPE<=5) [RHS<=1]` | #2301, #2302, #2305, #2306, #2311, #2316, #2321, #2324, #2327, #2330, #2334, #2335, #2336, #2337, #2338, #2340, #2353 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 1 | #2303 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90, REL-L<=1) [RHS<=1]` | #2304, #2310, #2322, #2344, #2346, #2351 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 1 | #2323 `LOCATION <- (ERECTED<=0, LENGTH<=30, REL-L<=1) [RHS<=1]` | #2307, #2312, #2313, #2314, #2318, #2319, #2326, #2328, #2331, #2339, #2341, #2342, #2347, #2348 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #2349 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=70, T-OR-D<=9) [RHS<=1]` | #2320, #2329, #2352 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 0 | #2377 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LENGTH<=70) [RHS<=0]` | #2359 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 0 | #2363 `LOCATION <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LENGTH<=90, REL-L<=9) [RHS<=0]` | #2360, #2364, #2365, #2372, #2375, #2376, #2382 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2403 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #2439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2404 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=9, SPAN<=9) [RHS<=7]` | #2517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2530 `PURPOSE <- (ERECTED<=9, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #2408, #2435, #2457 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2442 `PURPOSE <- (ERECTED<=3, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=7]` | #2410, #2465, #2496 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2413 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #2434, #2440, #2482, #2510 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2414 `PURPOSE <- (ERECTED<=6, LENGTH<=90, SPAN<=3) [RHS<=7]` | #2515, #2527 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2524 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=9) [RHS<=7]` | #2426, #2476 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2452 `PURPOSE <- (ERECTED<=6, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #2428, #2438, #2486 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2433 `PURPOSE <- (ERECTED<=3, LENGTH<=90, TYPE<=7) [RHS<=7]` | #2518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2437 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=90) [RHS<=7]` | #2511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2454 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2456 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=9, SPAN<=9) [RHS<=7]` | #2497, #2525, #2526 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2459 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9, RIVER<=9) [RHS<=7]` | #2470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2481 `PURPOSE <- (CLEAR-G<=9, ERECTED<=1) [RHS<=7]` | #2463, #2539 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2533 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2479 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2468, #2480 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2478 `PURPOSE <- (ERECTED<=9, ID<=1, LENGTH<=90, TYPE<=3) [RHS<=7]` | #2471 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2475 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #2502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2483 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #2547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2492 `PURPOSE <- (ERECTED<=2, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #2489 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2505 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #2493, #2506 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2495 `PURPOSE <- (CLEAR-G<=9, ERECTED<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #2534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2500 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2504 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, REL-L<=9, TYPE<=5) [RHS<=7]` | #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2513 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #2516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2529, #2551 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2571 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2559, #2564, #2565, #2566, #2582, #2589 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2572 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=7) [RHS<=6]` | #2573, #2575, #2576, #2577, #2581, #2587 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2594, #2598, #2601, #2605, #2608, #2613 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2593 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2596, #2600, #2604, #2607, #2611, #2621 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2602 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=7) [RHS<=4]` | #2615, #2618 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2603 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2610, #2617, #2619 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2644 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #2627, #2663, #2816 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2656 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2628, #2633, #2636, #2659, #2672, #2679, #2684, #2691, #2697, #2703, #2736, #2753, #2794, #2811, #2813, #2815, #2834, #2836, #2838, #2840, #2841, #2842, #2843, #2844, #2845, #2863, #2866, #2867, #2880, #2897, #2905, #2911, #2916, #2925, #2931, #2932, #2936, #2953, #2968, #2977, #2980, #2988, #2994, #2995, #3008, #3011, #3012, #3048, #3065, #3066, #3067, #3115, #3116, #3117, #3127, #3137 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2792 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=9) [RHS<=0]` | #2629, #2635, #2674, #2690, #2702, #2708, #2744, #2864, #2868, #2881, #2976, #2986, #2992, #3047 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2637, #2719, #2733, #2773, #2807, #2817, #2957, #2965, #2973, #3035, #3113, #3141, #3142 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #2665 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #2631, #2632, #2667, #2680, #2710, #2712, #2714, #2715, #2716, #2717, #2765, #2766, #2822, #2888, #2899, #2900, #2901, #2920, #2921, #2922, #3000, #3001, #3003, #3004, #3005, #3021, #3040, #3088, #3090, #3097, #3098, #3100 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2640 `PURPOSE <- (ERECTED<=9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2638, #2699, #2700, #2734, #2737, #2741, #2768, #2772, #2780, #2784, #2795, #2796, #2799, #2800, #2803, #2808, #2821, #2824, #2848, #2849, #2850, #2852, #2854, #2855, #2882, #2894, #2895, #2918, #2958, #2971, #2975, #2984, #2991, #2998, #2999, #3006, #3028, #3029, #3034, #3042, #3050, #3054, #3056, #3058, #3061, #3064, #3080, #3104, #3105, #3109, #3111, #3126, #3144, #3145 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 22 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2645 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2650, #2664, #2833, #2883, #2924, #3074 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2742 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2654, #2746, #2763, #2764, #2783, #2802, #2885, #2912, #2928, #3063, #3076, #3091, #3092, #3110 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #2658 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2661, #2681, #2686, #2696, #2698, #2704, #2745, #2793, #3128, #3138 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #2666 `PURPOSE <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #2660, #2889, #2890, #3087 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2823 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #2673 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2797 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | #2676, #2798, #2831, #2917, #2954 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2996 `PURPOSE <- (ERECTED<=9, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2709, #2779, #2903, #2906, #3014, #3018, #3120 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2904 `PURPOSE <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2713, #2718, #2923, #3099, #3101 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2728 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=9) [RHS<=0]` | #2944, #2951 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2806 `PURPOSE <- (ID<=1, LENGTH<=10, LOCATION<=9, MATERIAL<=2) [RHS<=0]` | #2750, #2819, #2927, #2935, #3055, #3057, #3062 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2767 `PURPOSE <- (LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2820, #3108 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2884, #2913, #2914, #2915, #2943, #3052, #3089, #3132 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #3025 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #3079, #3140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3928, #4084 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #3504 `LANES <- (CLEAR-G<=9, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #3505, #3633, #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4147, #4148, #4154, #4155, #4165, #4173, #4176, #4177, #4186, #4188, #4189, #4190, #4202, #4224, #4249, #4277, #4287, #4325, #4332, #4336, #4358, #4378, #4397, #4510 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4124 `CLEAR-G <- (LENGTH<=0, LOCATION<=9, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #4225, #4238 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4126 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4509 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4127 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #4226, #4620 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4128, #4179, #4180, #4199, #4227, #4349, #4556, #4566, #4569, #4584, #4614 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4139 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #4129, #4152, #4161, #4260, #4263, #4280, #4283, #4348, #4363, #4377, #4415, #4418, #4452, #4467, #4585, #4680 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4290 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4131, #4132, #4133, #4164, #4166, #4178, #4191, #4214, #4233, #4234, #4237, #4251, #4267, #4276, #4278, #4291, #4302, #4305, #4308, #4314, #4315, #4319, #4330, #4342, #4387, #4388, #4412, #4426, #4442, #4443, #4454, #4455, #4465, #4472, #4476, #4477, #4498, #4506, #4515, #4516, #4517, #4534, #4551, #4565, #4615, #4616, #4622, #4624, #4667, #4670, #4702, #4708 | condizione ridondante × 45; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #4468 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, TYPE<=5) [RHS<=0]` | #4135, #4464, #4547, #4597 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4145, #4266, #4374, #4580, #4594, #4601 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4150, #4151, #4167, #4168, #4169, #4196, #4212, #4220, #4221, #4222, #4223, #4243, #4244, #4245, #4285, #4309, #4310, #4311, #4360, #4369, #4370, #4372, #4401, #4439, #4440, #4447, #4460, #4461, #4493, #4494, #4518, #4519, #4520, #4537, #4538, #4595, #4596, #4645, #4646, #4705, #4706, #4707 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=CLEAR-G, soglia 0 | #4433 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=0]` | #4156, #4157, #4158, #4174, #4182, #4239, #4395, #4396, #4424, #4434, #4543, #4544 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4162 `CLEAR-G <- (LENGTH<=20, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4284, #4383, #4417, #4491 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4323 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4163, #4322, #4501, #4677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4171 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4591 `CLEAR-G <- (LENGTH<=50, LOCATION<=9, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #4193, #4203, #4205, #4207, #4240, #4293, #4294, #4297, #4298, #4329, #4333, #4337, #4359, #4381, #4398, #4399, #4407, #4421, #4422, #4446, #4514, #4528, #4546, #4553, #4555, #4568, #4581, #4583, #4598, #4600, #4603, #4610, #4619, #4626, #4627, #4656, #4682, #4690, #4693 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4201 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #4194, #4273, #4289, #4328, #4444, #4445, #4456, #4572, #4613, #4630, #4631 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4451 `CLEAR-G <- (LENGTH<=0, LOCATION<=9, MATERIAL<=2) [RHS<=0]` | #4200, #4346, #4364, #4453, #4500, #4570, #4574, #4666 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4208 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4539, #4540, #4578, #4605, #4617, #4618 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4367 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #4241, #4246, #4268, #4279, #4316, #4345, #4353, #4400, #4414, #4458, #4668 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #4250 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4265, #4269, #4270, #4271, #4272, #4274, #4275, #4347, #4375, #4376, #4391, #4404, #4405, #4427, #4428, #4430, #4435, #4492, #4512, #4527, #4545, #4548, #4549, #4554, #4559, #4575, #4582, #4589, #4592, #4602, #4604, #4611, #4621, #4655, #4661, #4683, #4692 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4264, #4299, #4480, #4609, #4654, #4679 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4411 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #4295, #4296, #4335, #4425 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4331, #4675 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4326 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4362 `CLEAR-G <- (LENGTH<=30, LOCATION<=9, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #4403, #4531, #4532, #4535, #4536, #4664 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4507 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4550 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=9, TYPE<=3) [RHS<=0]` | #4663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4717 `CLEAR-G <- (LANES<=0.9, LENGTH<=10, LOCATION<=4, TYPE<=7) [RHS<=0]` | #4567, #4599, #4628, #4632, #4718, #4719 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4911 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4726, #4741, #4743, #4756, #4839, #4840, #4962, #5014, #5113, #5114, #5181 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4765, #4880, #4891, #4943, #5161 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4834 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #4728, #4974 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4730 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4759, #4815, #4849, #4886, #4964, #4988, #5088, #5123, #5189, #5190 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4735 `T-OR-D <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=0]` | #4966, #4968, #5056 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4736 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #4843, #5098 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #4790, #4907, #5109, #5178 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4740 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #4796, #4870, #4933, #5162 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4742 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #4897, #4992, #5015 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4744 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=0]` | #4950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4986 `T-OR-D <- (ERECTED<=3, ID<=1, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4745, #4772, #4810, #4894, #4987 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4800 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #4746, #4761, #4778, #4781, #4786, #4817, #4887, #4921, #4971, #4989, #5084, #5093, #5105, #5107 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5127 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #4747, #4831 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4748 `T-OR-D <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=0]` | #4811, #4925, #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4749 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #4820, #4854, #5076 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4757 `T-OR-D <- (ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4760 `T-OR-D <- (ID<=2, LENGTH<=20, MATERIAL<=4, RIVER<=9, TYPE<=5) [RHS<=0]` | #4868, #4896, #4942, #5063, #5167 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4762 `T-OR-D <- (ID<=2, LANES<=0.9, LENGTH<=90, RIVER<=9, TYPE<=5) [RHS<=0]` | #4768 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4764 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #4955, #5133 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4766 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #4866 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5082 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4767, #4806 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5095 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=9, TYPE<=5) [RHS<=0]` | #4771, #4785, #4788, #4856, #5062, #5085, #5106 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4910 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=40, REL-L<=1) [RHS<=0]` | #4779, #4824, #4864, #4958, #4970, #4997, #4998, #5008, #5011, #5020, #5060, #5121, #5132 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4780, #4901 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5094 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #4782, #5030, #5031, #5036, #5183 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4783 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #5033 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4935 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4895 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4789, #5097, #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4798 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4951, #5027, #5092 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4799 `T-OR-D <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4842, #4844, #5075, #5108, #5149 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4803 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4861, #5032 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4804 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4805 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #5074 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4807 `T-OR-D <- (ERECTED<=7, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4851, #4930, #5180 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #4809, #4927, #4999 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4812 `T-OR-D <- (ERECTED<=5, LENGTH<=90, LOCATION<=9, REL-L<=1) [RHS<=0]` | #4813, #4871, #4915, #5012, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4814 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #4883, #5028 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4902 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #4816, #5010, #5111 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4819 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4983, #4984, #5016, #5119, #5120, #5195 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4822 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #4823, #4909, #4922, #4977, #5140 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4826 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=40) [RHS<=0]` | #4885, #4936, #5157 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4827 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4828, #4830, #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4829 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=4, TYPE<=6) [RHS<=0]` | #5086, #5156 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4833, #4949, #5081 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5017 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #4841, #5034, #5191 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4845 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #4847, #4913 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4846 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=7, PURPOSE<=6) [RHS<=0]` | #4944, #5077 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5177 `T-OR-D <- (ERECTED<=4, LENGTH<=90, REL-L<=1, TYPE<=5) [RHS<=0]` | #4848, #4924, #5135 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4850 `T-OR-D <- (LENGTH<=40, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5170 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4852 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #4869, #5002 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5188 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4853, #5035, #5182 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4855 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=9, TYPE<=4) [RHS<=0]` | #4980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #5041 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5185 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, TYPE<=5) [RHS<=0]` | #4863, #4912, #4952, #5067, #5110, #5184 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #4923 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=50, RIVER<=9) [RHS<=0]` | #4865, #4994, #5198 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5163 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #4872 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4873 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #4972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5009 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #4878, #4879, #5071 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5069 `T-OR-D <- (LANES<=0.9, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #4882, #5044 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4890 `T-OR-D <- (ERECTED<=5, LENGTH<=90, REL-L<=1, RIVER<=9) [RHS<=0]` | #4900, #5194, #5196 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5055 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #4892, #4937, #5083, #5173 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #5125 `T-OR-D <- (ERECTED<=3, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4908, #5112 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5073 `T-OR-D <- (LANES<=0.9, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #4938 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4957 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #5000, #5166 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | #4959 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5080 `T-OR-D <- (ERECTED<=9, LENGTH<=50, RIVER<=9, TYPE<=6) [RHS<=0]` | #4961 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4978, #5172 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4967 `T-OR-D <- (ERECTED<=3, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5072 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4981 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=90) [RHS<=0]` | #4979 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4985 `T-OR-D <- (ERECTED<=5, ID<=1, LENGTH<=70, REL-L<=1) [RHS<=0]` | #5160 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4993 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=9) [RHS<=0]` | #5021, #5158 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5001 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #5053, #5175 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5003 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5022, #5146 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5126 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #5013, #5070 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5019 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=50, LOCATION<=9) [RHS<=0]` | #5040, #5103, #5122, #5169 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5026 `T-OR-D <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5064 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5054 `T-OR-D <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #5029, #5174, #5176 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5046 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=90, LOCATION<=7, PURPOSE<=6) [RHS<=0]` | #5047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5065 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #5134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5078 `T-OR-D <- (ERECTED<=9, LENGTH<=90, RIVER<=9, TYPE<=5) [RHS<=0]` | #5079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5087 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, RIVER<=1, TYPE<=5) [RHS<=0]` | #5168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5186 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5104 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5128 `T-OR-D <- (ERECTED<=7, LENGTH<=50, REL-L<=1) [RHS<=0]` | #5155 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5220 `MATERIAL <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5325 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5221 `MATERIAL <- (LENGTH<=20, LOCATION<=0, TYPE<=7) [RHS<=3]` | #5254, #5351 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5369, #5447 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5225 `MATERIAL <- (LENGTH<=0, PURPOSE<=6, RIVER<=9, SPAN<=3, TYPE<=7) [RHS<=3]` | #5386, #5405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5265 `MATERIAL <- (ERECTED<=9, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #5226, #5433 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5228 `MATERIAL <- (ERECTED<=9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5288, #5307, #5404 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5308, #5402, #5460 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5230 `MATERIAL <- (LENGTH<=20, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=7) [RHS<=3]` | #5339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5231 `MATERIAL <- (ERECTED<=9, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #5237, #5329, #5355, #5378, #5443, #5474 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5232 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5234 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #5304 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5411 `MATERIAL <- (LENGTH<=90, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #5235, #5373 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5336 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5236, #5320, #5343 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5257 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5239, #5291, #5382, #5439 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5241 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, REL-L<=9, RIVER<=9, TYPE<=7) [RHS<=3]` | #5279, #5365, #5375, #5376 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5425 `MATERIAL <- (LENGTH<=50, LOCATION<=7, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #5242, #5299, #5300, #5426, #5430 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5246 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=70, LOCATION<=9, SPAN<=5) [RHS<=3]` | #5243, #5276, #5277, #5281, #5319, #5330, #5406, #5407, #5412 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5323 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=7, REL-L<=0) [RHS<=3]` | #5244, #5275, #5283, #5324, #5400, #5463 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5248 `MATERIAL <- (ID<=1, LENGTH<=30, LOCATION<=9, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5353 `MATERIAL <- (ERECTED<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5249, #5284 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5419 `MATERIAL <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5250, #5253, #5260, #5295, #5453, #5454 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5310 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=9) [RHS<=3]` | #5251, #5262, #5294, #5379, #5399, #5416, #5417 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5267 `MATERIAL <- (LENGTH<=0, LOCATION<=0) [RHS<=3]` | #5255, #5350 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5256 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=7, TYPE<=6) [RHS<=3]` | #5438 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5269 `MATERIAL <- (LENGTH<=0, LOCATION<=9, SPAN<=3, TYPE<=7) [RHS<=3]` | #5258, #5338, #5340, #5432, #5456, #5457 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5259 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3) [RHS<=3]` | #5328, #5354 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5448 `MATERIAL <- (CLEAR-G<=9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #5263, #5370 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5303 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5264 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5266 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5286, #5287, #5388, #5389 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=MATERIAL, soglia 3 | #5268 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #5270, #5271, #5272, #5341, #5424, #5427, #5428, #5431 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5280 `MATERIAL <- (LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=1, RIVER<=9, TYPE<=7) [RHS<=3]` | #5381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5429 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5282, #5440 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5289 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #5305, #5374, #5380, #5401, #5408, #5458 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5293 `MATERIAL <- (ID<=1, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #5326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5296 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=9, SPAN<=3, T-OR-D<=9) [RHS<=3]` | #5409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5297, #5418 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5301 `MATERIAL <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, LOCATION<=1) [RHS<=3]` | #5364, #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5311 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #5302 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5309 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #5346, #5372, #5444 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5327 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LOCATION<=0) [RHS<=3]` | #5312, #5356, #5357, #5403, #5415, #5455 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5465 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=9, SPAN<=3) [RHS<=3]` | #5313, #5394, #5395, #5397, #5398, #5410, #5467, #5468 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5314 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=3]` | #5393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5316 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #5387, #5459 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5317 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, REL-L<=9, SPAN<=3) [RHS<=3]` | #5359, #5377 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5332 `MATERIAL <- (LENGTH<=90, LOCATION<=0, PURPOSE<=7, SPAN<=5, TYPE<=7) [RHS<=3]` | #5470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5342 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, RIVER<=9) [RHS<=3]` | #5383, #5413, #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5344 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5384 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5371 `MATERIAL <- (CLEAR-G<=9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=3]` | #5347, #5437 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5471 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #5349, #5420 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5361 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #5362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5464 `MATERIAL <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=3]` | #5421, #5422, #5445, #5472, #5473 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5461 `MATERIAL <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=3]` | #5466, #5469 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5720 `MATERIAL <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=0]` | #5478, #5484, #5530, #5539, #5577, #5583, #5585, #5593, #5599, #5829, #5988 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #5482 `MATERIAL <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #5479, #5489, #5524, #5533, #5544, #5555, #5576, #5591, #5612, #5623, #5638, #5677, #5681, #5693, #5743, #5781, #5828, #5841, #5848, #5859, #5870, #5948, #5949, #5991, #6011, #6027 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5506, #5812, #5973 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5695, #5981 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5485 `MATERIAL <- (LENGTH<=20, LOCATION<=0, TYPE<=5) [RHS<=0]` | #5486, #5487, #5526, #5527, #5587, #5590, #5769, #5780, #6018 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5488 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #5509, #5589, #5804, #5986, #6022 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5491, #5786, #5787, #6010 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6026 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #5492, #5499, #5528, #5571, #5572, #5573, #5729, #5730, #5764, #5836, #5837, #5860, #5861, #5920, #5921, #5922, #5926, #5934 | condizione ridondante × 18 |
| RHS=MATERIAL, soglia 0 | #5726 `MATERIAL <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #5493, #5543, #5618, #5628, #5629, #5757, #5766, #5770, #5773, #5782, #5784, #5785, #5807, #5811, #5941, #5942, #5978 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5759 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #5494, #5678, #5716, #5717, #5800, #5801, #5802, #5827, #5854, #5855, #5856, #5862, #5863, #5899, #5909, #5984, #6005 | condizione ridondante × 10; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5495 `MATERIAL <- (LENGTH<=20, PURPOSE<=7, RIVER<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #5511, #5647, #5763, #5778, #5891 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5496 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #5722, #5788, #5972 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5497 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=9) [RHS<=0]` | #5538, #5540, #5578, #5598, #5702, #5789, #5845 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5498 `MATERIAL <- (ERECTED<=1, LENGTH<=90, RIVER<=9) [RHS<=0]` | #5596, #5696 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5564 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5500, #5501, #5512, #5513, #5514, #5515, #5516, #5517, #5529, #5531, #5566, #5586, #5650, #5824, #5925 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5502 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #5746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5546 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #5503, #5541, #5542, #5548, #5559, #5561, #5747, #5956 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5504 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5570, #5665, #5843, #5878, #5918, #5927 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5537 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=90, SPAN<=5, TYPE<=3) [RHS<=0]` | #5508, #5636, #5698, #5731, #5741, #5742, #5749, #5777, #5820, #5933, #5947 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5518 `MATERIAL <- (ERECTED<=6, LENGTH<=90, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5520, #5553, #5568, #5602, #5605, #5651, #5751, #5814, #5816, #5817, #5871, #5910, #6004, #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5519 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=7, RIVER<=9) [RHS<=0]` | #5549, #5601, #5604, #5750, #5813, #5850, #5872, #5919 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5521 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, TYPE<=5) [RHS<=0]` | #5581, #5635, #5706, #5768, #5897 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5864 `MATERIAL <- (LANES<=0.9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #5522, #5613, #6009 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5523 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5563, #5652, #5704, #5767, #5886 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5940 `MATERIAL <- (LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=0]` | #5525, #5606, #5692, #5793, #5853, #5913, #6006 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5532 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=80, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #6007 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #6036 `MATERIAL <- (LANES<=0.9, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #5534, #5536, #5607, #5608, #5639, #5640, #5641, #5668, #5670, #5728, #5806, #5833, #5876, #5879, #5881, #5882, #5917, #5936, #5937 | condizione ridondante × 19 |
| RHS=MATERIAL, soglia 0 | #5556 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #5535, #5672, #5805, #5892, #5904, #5930, #5935, #6038 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5547 `MATERIAL <- (ERECTED<=1, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5792 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #5550, #5551, #5552, #5565, #5567, #5594, #5603, #5614, #5740, #5752, #5818, #5825, #5851, #5866, #5867, #5868, #5915, #5952, #5953, #5954, #6002, #6014, #6029, #6030, #6031, #6035 | condizione ridondante × 26 |
| RHS=MATERIAL, soglia 0 | #5655 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=9, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5554, #5656, #5658, #5689, #5877 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5631 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #5562, #5626, #5700, #5701, #5758, #5779, #5960, #5962, #5963, #5967, #5968, #5977, #6024 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5939 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #5574, #5575, #5582, #5584, #5685, #5705, #5756, #5772 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5588 `MATERIAL <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5671, #5880, #6023 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5721 `MATERIAL <- (ERECTED<=3, LENGTH<=10, LOCATION<=9) [RHS<=0]` | #5610, #5611, #5755, #5809, #5893 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #6008 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #5615, #5644, #5735, #5783, #5946, #6019 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5616 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5617, #5645, #5648, #5666, #5667, #5711, #5715, #5732, #5733, #5857, #5874, #5883, #5911, #5912, #5923, #5928, #6003, #6020, #6021 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5660 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5621 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5659, #5663, #5794, #5799, #5961, #5965, #5976 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5622 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=1, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5662 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5630 `MATERIAL <- (LENGTH<=40, LOCATION<=2, SPAN<=5, TYPE<=4) [RHS<=0]` | #5624, #5625, #5632, #5633, #5634, #5760, #5774, #5797, #5890, #5964, #5969, #6025 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #5627 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5838 `MATERIAL <- (ERECTED<=6, LENGTH<=20, REL-L<=9, SPAN<=5) [RHS<=0]` | #5637, #5679, #5739, #5753 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5822 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5761 `MATERIAL <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6, SPAN<=3, TYPE<=7) [RHS<=0]` | #5646, #5762, #5826, #5888, #5898, #6012 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5653 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, REL-L<=9, SPAN<=5) [RHS<=0]` | #5694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5657 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #5661, #5690 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5791 `MATERIAL <- (ERECTED<=1, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5664 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5673 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=0]` | #5713, #5798, #5957, #5958 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5674 `MATERIAL <- (ERECTED<=6, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=0]` | #5683, #5808, #5989, #6001 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5840 `MATERIAL <- (ERECTED<=5, LENGTH<=30, REL-L<=9, SPAN<=5) [RHS<=0]` | #5675, #5682, #5737, #6034 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5676 `MATERIAL <- (ID<=1, LENGTH<=20, PURPOSE<=6, RIVER<=9, TYPE<=7) [RHS<=0]` | #5714, #5754, #5771, #5844, #6016 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5894 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #5680, #5736, #5738, #5803, #5839, #5873, #5983, #6015 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5971 `MATERIAL <- (ERECTED<=3, LENGTH<=90, REL-L<=0) [RHS<=0]` | #5684, #5686, #5745, #5869, #5975 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5688 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5823, #5900, #6033 | sbilanciata × 3 |
| RHS=MATERIAL, soglia 0 | #5719 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #5699, #5831, #5849, #5885, #5992 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5959 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=1, SPAN<=5) [RHS<=0]` | #5712 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5718 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5832 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5907 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #5765, #5795, #5796 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5790 `MATERIAL <- (ERECTED<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5815, #5916 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5821 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5835 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #5889 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5884 `MATERIAL <- (LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=3) [RHS<=0]` | #5865 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5875 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=0]` | #5914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5896 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #5985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5924 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=7, SPAN<=5, TYPE<=7) [RHS<=0]` | #5993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6037 `MATERIAL <- (LANES<=0.9, LENGTH<=40, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5938 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5970 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=9) [RHS<=0]` | #5980, #5987 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6040, #6074, #6075, #6083, #6126, #6142, #6215 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6041, #6044, #6088, #6120, #6217 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6051, #6162 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6052 `SPAN <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #6172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6054 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=9) [RHS<=6]` | #6089, #6216 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6056, #6096, #6097, #6207 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6113 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=4, T-OR-D<=9) [RHS<=6]` | #6057, #6106, #6107, #6114, #6180, #6181, #6187, #6202, #6204 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6060 `SPAN <- (ERECTED<=9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #6065, #6072, #6085, #6116, #6118, #6166, #6195, #6212 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6070 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6073, #6086, #6117, #6128, #6194, #6208, #6209, #6223 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #6087 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6103, #6151, #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6099 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #6100 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6133 `SPAN <- (LOCATION<=0, PURPOSE<=5, REL-L<=9, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6136, #6185, #6214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6203 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6179, #6182, #6188, #6213 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #6237 `SPAN <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #6233, #6302, #6338, #6429, #6522 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6392 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #6250, #6251, #6261, #6274, #6531, #6533 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #6255 `SPAN <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #6258, #6265, #6290, #6291, #6375, #6396, #6413, #6426, #6456, #6468, #6513, #6523 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6259 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #6282, #6348, #6408, #6481, #6496 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6722, #6751, #6769 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6557 `REL-L <- (ID<=1, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6558 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=9, SPAN<=5) [RHS<=2]` | #6645, #6770, #6810 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6560 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=7) [RHS<=2]` | #6657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6612, #6644 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6563 `REL-L <- (LENGTH<=40, LOCATION<=9, TYPE<=4) [RHS<=2]` | #6673 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6564 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=9) [RHS<=2]` | #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6565 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6624, #6739 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6742 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6677, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6571 `REL-L <- (ERECTED<=9, LENGTH<=0, RIVER<=9) [RHS<=2]` | #6679, #6689, #6707, #6708 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6813 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #6572, #6618, #6682, #6710, #6814 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6623 `REL-L <- (LENGTH<=30, LOCATION<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6573 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6780 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #6576, #6787 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6649 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=2]` | #6577 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6598, #6613, #6637 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6667 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #6579, #6715, #6773 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6580 `REL-L <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=7, TYPE<=5) [RHS<=2]` | #6714, #6781 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6581 `REL-L <- (ERECTED<=9, LENGTH<=70, PURPOSE<=7, RIVER<=9) [RHS<=2]` | #6642, #6696, #6746, #6791 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #6705 `REL-L <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6584 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6586, #6587, #6605, #6629, #6703 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6589 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6588, #6776 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6590 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6593 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=2]` | #6619, #6701 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6762 `REL-L <- (ERECTED<=9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6595, #6754 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6764 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, SPAN<=9, TYPE<=4) [RHS<=2]` | #6596, #6672 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6599 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6602 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=2]` | #6664 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6607 `REL-L <- (ERECTED<=2, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6609 `REL-L <- (ERECTED<=8, LOCATION<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6610 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6615, #6616, #6795 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6663 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=9) [RHS<=2]` | #6622 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6765 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6626, #6685, #6761 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6627 `REL-L <- (ID<=2, LENGTH<=20, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6688, #6783 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6661 `REL-L <- (ID<=1, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6632 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6633 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6634, #6635, #6807 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6636 `REL-L <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6759, #6768 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6640 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9) [RHS<=2]` | #6665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6734 `REL-L <- (LENGTH<=10, PURPOSE<=7, RIVER<=9, TYPE<=7) [RHS<=2]` | #6643 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647, #6771, #6806 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6668 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6669 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=2]` | #6725, #6726, #6735, #6789, #6792 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 2 | #6680 `REL-L <- (ERECTED<=4, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6671 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6790 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6693 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6692 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6697 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6700 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=9, TYPE<=7) [RHS<=2]` | #6811, #6812 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6718 `REL-L <- (ERECTED<=9, LENGTH<=70, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #6785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6728 `REL-L <- (ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6729 `REL-L <- (LANES<=0.9, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6740 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=9) [RHS<=2]` | #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6750 `REL-L <- (ERECTED<=9, LOCATION<=9, MATERIAL<=4, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6760 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6815 `REL-L <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=1]` | #6816, #6840, #6851, #6878, #6879, #6881, #6925, #6947, #6948, #7027, #7041, #7042, #7090 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6842, #6866, #6867, #7047, #7091 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #6918 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6821, #7128 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6823 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #6825, #6848, #6929, #6980, #7020, #7122, #7123 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6824 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=1]` | #7127, #7132 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6826 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #7118, #7124, #7131 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6828 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=5, MATERIAL<=2, T-OR-D<=9) [RHS<=1]` | #6856, #6889, #7135 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7136 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #6829, #7016 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6833 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=6, SPAN<=9, TYPE<=4) [RHS<=1]` | #6834, #6837, #6896, #6897, #6898, #6899, #6938, #6941, #6942, #7022, #7023, #7025, #7038, #7039, #7062, #7076, #7078 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #6835 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=9, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #6836, #6937, #6939, #7061 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6841 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6855, #6880, #7028, #7064, #7117 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6844, #6845, #6861, #6917, #6920, #6931, #6932, #6933, #6934, #6944, #6951, #6952, #6953, #6956, #6984, #6987, #6998, #7004, #7065, #7095, #7096, #7097, #7099, #7102, #7104, #7105, #7129 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=REL-L, soglia 1 | #6846 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6950, #6972, #7006, #7008, #7050, #7103 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6849 `REL-L <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #6935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6868 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=1]` | #6850, #6875, #6876, #6904, #6905, #6992 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7018 `REL-L <- (ERECTED<=0, LENGTH<=70, T-OR-D<=9) [RHS<=1]` | #6865, #6923, #6964, #7015, #7093, #7094, #7133 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #6968 `REL-L <- (ERECTED<=3, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6869, #6870, #7056 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6982 `REL-L <- (LANES<=0.9, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=1]` | #6900, #6901, #7137, #7138 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6903 `REL-L <- (LENGTH<=10, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6979 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7070 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=1, T-OR-D<=9) [RHS<=1]` | #6910, #7086 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7069 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=1]` | #6911 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7098 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #6919, #6985, #6997, #7001, #7007 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #7111 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #6922, #6928, #6991, #7058, #7134 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6927 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #7067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6936 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=1]` | #7021, #7029, #7092 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6963 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #6946, #7063 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6960 `REL-L <- (LENGTH<=90, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6978 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6961 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=1, TYPE<=4) [RHS<=1]` | #7109 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7101 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6971, #6973, #6988, #7002, #7005 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #7068 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #6986, #7100 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7003 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #7037 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7088 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #7017, #7051 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7030 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #7031, #7107, #7108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7089 `REL-L <- (ERECTED<=9, LOCATION<=1, TYPE<=4) [RHS<=1]` | #7053, #7054, #7059, #7116 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #7125 `REL-L <- (LENGTH<=20, LOCATION<=0, RIVER<=1, TYPE<=5) [RHS<=1]` | #7126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7359 `REL-L <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #7149, #7154, #7171, #7174, #7228, #7229, #7264, #7274, #7275, #7276, #7279, #7282, #7283, #7284, #7306, #7307, #7330, #7331, #7362, #7376, #7379, #7381, #7382, #7407, #7408, #7409, #7415, #7420, #7421, #7426, #7465, #7483, #7484, #7537, #7589, #7622, #7637, #7662, #7663 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7151 `REL-L <- (LENGTH<=90, LOCATION<=0, TYPE<=4) [RHS<=0]` | #7152, #7153, #7199, #7200, #7233, #7234, #7235, #7611, #7678 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7155 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #7159, #7207, #7208, #7348, #7349, #7350, #7395, #7396, #7398, #7428, #7429, #7522, #7523, #7631, #7632, #7634 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=REL-L, soglia 0 | #7272 `REL-L <- (LENGTH<=10, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #7170, #7175, #7197, #7260, #7270, #7273, #7277, #7278, #7280, #7281, #7285, #7287, #7296, #7339, #7383, #7405, #7406, #7410, #7411, #7412, #7413, #7427, #7445, #7459, #7496, #7497, #7535, #7536, #7538, #7543, #7620 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 0 | #7308 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #7187, #7361, #7363, #7482, #7485, #7614, #7615, #7671 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7222 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=0]` | #7201, #7262 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7567 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #7226, #7227, #7312, #7313, #7568 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7301 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=0) [RHS<=0]` | #7240, #7386, #7387, #7579, #7603, #7646 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7261 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=6, TYPE<=4) [RHS<=0]` | #7263, #7524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7271 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=0]` | #7314, #7566, #7569 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7472 `REL-L <- (ERECTED<=0, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #7302, #7346, #7347, #7402, #7442, #7461, #7464, #7525, #7602, #7613, #7651, #7654, #7655, #7668 | condizione ridondante × 14 |
| RHS=REL-L, soglia 0 | #7676 `REL-L <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7311, #7446, #7508, #7572, #7574, #7575, #7576, #7590, #7607, #7609, #7610, #7677 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7354 `REL-L <- (ERECTED<=9, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #7327, #7328, #7341, #7342, #7355, #7356, #7518, #7519, #7521 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7372 `REL-L <- (LANES<=0.9, LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7573, #7608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7380 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #7377, #7468, #7509, #7539, #7557, #7586, #7673 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7505 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=3, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7605 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7507 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7548 `REL-L <- (CLEAR-G<=9, LENGTH<=10, LOCATION<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #7540, #7621 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7549 `REL-L <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #7556, #7656 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7666 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7690 `TYPE <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=8]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7729 `TYPE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #7701, #7741, #7805, #7827 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7845 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #7705, #7735, #7795, #7812 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7760 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7912 `TYPE <- (ID<=2, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #8041, #8085 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8172 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #7933, #7969, #7971, #8045, #8097, #8162 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #7995 `TYPE <- (ERECTED<=0, LANES<=0.9, REL-L<=0) [RHS<=6]` | #7953, #8003, #8010, #8013, #8051 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5199 | `MATERIAL <- (LANES<=0.9) [RHS<=5]` | 476 |
| 5206 | `MATERIAL <- (SPAN<=9) [RHS<=5]` | 711 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 51.43%; il minimo è 51.43%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6244 regole riduce il termine quadratico di circa **2.1 volte** ((8961/6244)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5387 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_5/soglia_9/rfd_potate_bridges_56_5_soglia_9.csv`
