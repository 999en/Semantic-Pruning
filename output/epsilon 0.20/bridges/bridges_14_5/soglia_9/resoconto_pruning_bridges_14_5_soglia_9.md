# Potatura semantica delle RFD — bridges_14_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_14_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 8071 |
| RFD rimosse | 890 |
| Riduzione | 9.9% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 8071 |
| Cluster con più di una RFD | 183 |
| Cluster da una sola RFD | 7888 |
| RFD con donor set vuoto (non fuse) | 7799 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.23x |

## Lettura del risultato

La riduzione è 9.9% (890 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 183 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 5 regole; rappresentante scelta: #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1306 | `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | 6 | 7 | 0.0000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 1447 | `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | 4 | 7 | 0.0000 | 0.0000 | **rappresentante** |

La regola #1306 ha 6 attributi LHS contro 4 di #1447, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 35 regole; rappresentante scelta: #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1271 | `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | 4 | 5 | 6.4000 | 0.2000 | sbilanciata (somma distanze 6.4000 contro 2.6000) |
| 1343 | `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | 4 | 5 | 2.6000 | 0.0000 | **rappresentante** |
| 1344 | `LOCATION <- (LANES<=0.9, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | 4 | 5 | 2.6000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1380 | `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=7]` | 4 | 4 | 5.0000 | 0.2000 | sbilanciata (somma distanze 5.0000 contro 2.6000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1343 ha la somma di distanze minima (2.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1271 (6.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1187 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1207 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #1202, #1204, #1213, #1216, #1217, #1218, #1219, #1220, #1221, #1222, #1227, #1230, #1231, #1242, #1243, #1244, #1245, #1247, #1250, #1251, #1254, #1257, #1258, #1261 | condizione ridondante × 24 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1232 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1248 `LOCATION <- (CLEAR-G<=9, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=8]` | #1205 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1206 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #1215, #1228, #1256, #1259 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1209 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #1252 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1211 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=8]` | #1226 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1262 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #1212, #1249 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1238, #1255 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1235, #1241, #1246, #1263 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1264 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #1301, #1304, #1358 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1442 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1266, #1284, #1295, #1303, #1373, #1420 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1293 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #1267, #1289, #1312, #1313, #1328, #1329, #1364, #1365, #1367, #1369, #1370, #1376, #1378, #1394, #1398, #1407, #1415, #1433, #1435, #1437, #1444, #1457, #1465 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 7 | #1287 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1269, #1307, #1315, #1318, #1363, #1385, #1467 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1342 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #1270, #1275, #1276, #1277, #1280, #1281, #1323, #1372, #1383, #1413, #1448, #1451, #1469 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1271, #1302, #1324, #1333, #1336, #1337, #1338, #1339, #1344, #1354, #1359, #1360, #1377, #1380, #1384, #1386, #1387, #1390, #1402, #1403, #1404, #1405, #1408, #1409, #1411, #1412, #1429, #1430, #1431, #1441, #1446, #1461, #1466, #1476 | condizione ridondante × 31; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1272 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #1335, #1477 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1309 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #1278, #1434, #1445, #1452, #1458 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1419 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #1279 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1478 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #1282, #1296, #1297, #1421, #1454, #1455 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1417 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #1283, #1449, #1450, #1453, #1459 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1321 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1286, #1456 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1288 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=9, TYPE<=5) [RHS<=7]` | #1345, #1351, #1352, #1353, #1381, #1392 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1290 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=9, TYPE<=4) [RHS<=7]` | #1292, #1327, #1424, #1473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1291 `LOCATION <- (ID<=1, LENGTH<=40, MATERIAL<=4, RIVER<=9, TYPE<=6) [RHS<=7]` | #1325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1298 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #1322, #1374, #1432 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1305 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=0, RIVER<=9, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1423, #1427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | #1306, #1326, #1425, #1428 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1331 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=7]` | #1316, #1471 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1319 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1382 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1330 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=40, RIVER<=9) [RHS<=7]` | #1334, #1346, #1355, #1460, #1475, #1480 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1479 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #1366, #1422 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1440 `LOCATION <- (CLEAR-G<=9, ID<=2, LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1406 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1485, #1486, #1498, #1501, #1512, #1521, #1531, #1532, #1533, #1534, #1535, #1538, #1550, #1551, #1552, #1554, #1555, #1557, #1558, #1559, #1560, #1561, #1566, #1573, #1574, #1575, #1582, #1584, #1589, #1590, #1591, #1600, #1601, #1602, #1603, #1625, #1626, #1630, #1631, #1632, #1633, #1637, #1640, #1643, #1648, #1650, #1652, #1653, #1675, #1676, #1677, #1678, #1679, #1680, #1687, #1692, #1697, #1701, #1702, #1705, #1706, #1707, #1708, #1709, #1712, #1715, #1716, #1717, #1723, #1724, #1727, #1728, #1729, #1734, #1746, #1752, #1753, #1761, #1762, #1763, #1771 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1491, #1493, #1497, #1513, #1516, #1543, #1553, #1609, #1617, #1638, #1711, #1737, #1765 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1499 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #1621, #1622, #1764 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1696 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #1500, #1666, #1667 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #1620 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=6]` | #1508, #1542, #1571 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #1618 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1509 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1684 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=6]` | #1510, #1515, #1546, #1547, #1549, #1572, #1608, #1615, #1619, #1658, #1688, #1695, #1733 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1511 `LOCATION <- (CLEAR-G<=9, ERECTED<=8, LANES<=0.9, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=6]` | #1607, #1614, #1670, #1671, #1738, #1749 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 6 | #1544 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1569, #1587, #1657, #1694, #1747 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1545 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1570, #1748 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1656 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1693 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1888 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #1776, #1780, #1793, #1823, #1838, #1854, #1856, #1863, #1874, #1875, #1889, #1911, #1921, #1922 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 5 | #1828 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #1781, #1787, #1788, #1789, #1791, #1794, #1814, #1816, #1818, #1851, #1902, #1903, #1905, #1906, #1907, #1909, #1910, #1927 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #1783 `LOCATION <- (LANES<=0.9, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1873 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1893 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #1792, #1843, #1882, #1928, #1929 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #1977 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1931, #1949, #1950, #1961, #1978, #1980, #1981, #1995, #1996, #2000, #2009, #2032 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #1936 `LOCATION <- (CLEAR-G<=9, ERECTED<=8, LANES<=0.9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #1964, #2003, #2008, #2031 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #1946 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=4]` | #2005, #2012 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #2001 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=4]` | #1975 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #2071 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=3]` | #2054, #2060, #2063, #2072, #2079, #2085, #2115, #2117, #2120, #2128, #2135, #2141, #2143, #2162 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 2 | #2247 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #2287 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 90 | #3147 `LENGTH <- (ERECTED<=4, LOCATION<=0, T-OR-D<=9) [RHS<=90]` | #3146 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3396 `LENGTH <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=0, T-OR-D<=9) [RHS<=0]` | #3422 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3569 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3432, #3523, #3537, #3578, #3718, #3850, #3867, #3868, #3870, #3890, #3891, #3892, #3938, #3940, #3998, #4098 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3939 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3433, #3434, #3536, #3723, #3724, #3805, #3869, #3871, #3893, #3894, #3963, #4049, #4112 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3678 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3443 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3554, #3642, #3666, #3752 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4206, #4266, #4374, #4464, #4468, #4541, #4547, #4580, #4594, #4597 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4507, #4508 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4385 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4318, #4331, #4496, #4497, #4550, #4663, #4675 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5210 `MATERIAL <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=5]` | #5216, #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5335 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5234 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #5385 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247, #5446 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5314, #5393 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5462 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=7) [RHS<=3]` | #5282, #5360 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5440 `MATERIAL <- (CLEAR-G<=9, LENGTH<=50, PURPOSE<=6, REL-L<=9, SPAN<=3) [RHS<=3]` | #5296, #5409, #5441 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5476 `MATERIAL <- (ERECTED<=9, LENGTH<=0) [RHS<=3]` | #5297, #5306, #5315, #5322, #5348, #5353, #5387, #5418, #5419 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #5388 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=3) [RHS<=3]` | #5389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6008 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #5557, #5642, #5643, #5821, #5822, #5823, #6032 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5621, #5663, #5673, #5713, #5902, #5957, #5958 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5635 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5933 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5653 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, REL-L<=9, SPAN<=5) [RHS<=0]` | #5993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5728 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=9) [RHS<=0]` | #5655, #5656, #5658, #5689, #5833, #5877, #5995 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5688 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5690 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #5692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5994 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=1, SPAN<=3) [RHS<=0]` | #5996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6172, #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6557, #6574, #6582, #6651, #6653, #6692, #6745, #6763 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6575, #6577, #6599, #6600, #6622, #6648, #6649, #6659, #6662, #6663, #6674, #6690, #6702, #6744 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #6585 `REL-L <- (ERECTED<=9, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6588 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6589, #6602, #6608, #6632, #6664, #6675, #6776 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6593 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=2]` | #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6594 `REL-L <- (ERECTED<=9, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6609 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6762 `REL-L <- (ERECTED<=9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6595, #6754 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6639 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=1) [RHS<=2]` | #6611, #6656, #6767, #6802 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6619 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6786 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=9) [RHS<=2]` | #6616, #6758, #6795 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6630 `REL-L <- (ERECTED<=9, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #6752 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6668, #6737 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6672 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6788 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, TYPE<=5) [RHS<=2]` | #6673, #6739, #6771, #6806 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6724 `REL-L <- (ERECTED<=8, LOCATION<=9, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6740, #6743, #6800 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6777 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #6793 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6818, #6927, #7067 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6820, #6833, #6835, #6836, #6837, #6857, #6858, #6863, #6864, #6897, #6899, #6924, #6937, #6942, #6953, #6967, #7001, #7023, #7025, #7044, #7045, #7095 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6821 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #7037, #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6844 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6931, #6933, #6951, #6984, #7065, #7096, #7104 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6845 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6952, #6956, #7102 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7053 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=1, TYPE<=4) [RHS<=1]` | #6846, #6896, #6898, #7038, #7039, #7054, #7076, #7078, #7116 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7088 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #6870, #7017, #7056, #7059, #7089 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6917 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=1]` | #6944, #6971, #7002 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6918 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6920, #6998, #7003, #7004, #7005, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6919 `REL-L <- (ERECTED<=4, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7097 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #6932, #6934, #6950, #6987, #7105 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6973 `REL-L <- (ERECTED<=4, ID<=1, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7206 `REL-L <- (CLEAR-G<=9, ERECTED<=5, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #7290, #7291, #7315, #7369, #7399, #7425, #7500, #7501, #7541, #7597, #7599, #7657, #7664 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7505, #7506, #7542, #7567, #7568 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7690 `TYPE <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=8]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7827 `TYPE <- (LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7701 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7702, #7876, #7898 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7703 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #7831, #7900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7761, #7866 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7797 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7705, #7735, #7749, #7769, #7771, #7773, #7774, #7782, #7795, #7812, #7840, #7844, #7845 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7717 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #7706, #7747, #7759, #7775, #7807, #7861 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7714 `TYPE <- (CLEAR-G<=9, ERECTED<=6, LENGTH<=90, RIVER<=9) [RHS<=7]` | #7734, #7739, #7789, #7790, #7842, #7874, #7877, #7892, #7893 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7715 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #7726, #7745, #7767, #7772, #7822, #7879 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7718 `TYPE <- (ERECTED<=9, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #7784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7724 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, RIVER<=9) [RHS<=7]` | #7754, #7820 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7725, #7846, #7884, #7889 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7736, #7798, #7800, #7826, #7870, #7888 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #7857 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #7742, #7858 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7751 `TYPE <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #7778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7762 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7766 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7768 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7786, #7863 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7777 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7836, #7838, #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7796 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, REL-L<=1, SPAN<=3) [RHS<=7]` | #7799 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7801 `TYPE <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=9) [RHS<=7]` | #7847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7824 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #7809, #7828, #7829, #7873 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7811 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #7834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7817 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #7869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8167 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7911, #7915, #7964, #8144 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #8163 `TYPE <- (LANES<=0.9, LENGTH<=20, MATERIAL<=4, RIVER<=9) [RHS<=6]` | #7916, #7987, #8122 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #7983, #8033, #8091, #8128, #8151, #8174 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7927 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=3, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #8062, #8160, #8202 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7928 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #7949, #7953, #7991, #8013, #8199 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7930 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=6]` | #7933, #7934, #7942, #7963, #7969, #7971, #7979, #7981, #7986, #8004, #8023, #8027, #8045, #8050, #8076, #8081, #8097, #8110, #8112, #8116, #8162, #8172, #8219 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7935 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #8002, #8071, #8078, #8155 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8131 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, MATERIAL<=4) [RHS<=6]` | #7946, #7965, #7977, #7992, #8137, #8138, #8139, #8164, #8192 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #7966 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=6, SPAN<=5, T-OR-D<=9) [RHS<=6]` | #8183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7989 `TYPE <- (LANES<=0.9, LENGTH<=20, LOCATION<=9, MATERIAL<=4) [RHS<=6]` | #8141, #8195, #8207 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8010 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.9) [RHS<=6]` | #8125 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8098 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #8073, #8201, #8203 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #8230 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #8223, #8229, #8233, #8234, #8247, #8249, #8251, #8252, #8253, #8254, #8255, #8263, #8284, #8290, #8291, #8295, #8303, #8304, #8305, #8306, #8316, #8317, #8324 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 5 | #8302 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #8248, #8314 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8262 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8256, #8332 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8294 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=9, T-OR-D<=9) [RHS<=5]` | #8311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8871 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #8347, #8363, #8369, #8370, #8371, #8372, #8373, #8442, #8487, #8503, #8534, #8628, #8634, #8643, #8707, #8708, #8746, #8788, #8789, #8821, #8822, #8842, #8916, #8951 | condizione ridondante × 24 |
| RHS=TYPE, soglia 0 | #8359 `TYPE <- (ERECTED<=9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #8448, #8648 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8676 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, SPAN<=5) [RHS<=0]` | #8499, #8504, #8505, #8798, #8888, #8905 | condizione ridondante × 6 |
| RHS=TYPE, soglia 0 | #8583 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #8533, #8839 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5199 | `MATERIAL <- (LANES<=0.9) [RHS<=5]` | 59 |
| 5206 | `MATERIAL <- (SPAN<=9) [RHS<=5]` | 91 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 64.56%; il minimo è 64.56%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 8071 regole riduce il termine quadratico di circa **1.2 volte** ((8961/8071)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7799 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_5/soglia_9/rfd_potate_bridges_14_5_soglia_9.csv`
