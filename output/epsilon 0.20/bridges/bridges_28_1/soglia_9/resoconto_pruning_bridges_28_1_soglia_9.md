# Potatura semantica delle RFD — bridges_28_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_28_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7698 |
| RFD rimosse | 1263 |
| Riduzione | 14.1% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7698 |
| Cluster con più di una RFD | 238 |
| Cluster da una sola RFD | 7460 |
| RFD con donor set vuoto (non fuse) | 7340 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.36x |

## Lettura del risultato

La riduzione è 14.1% (1263 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 238 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2495 | `PURPOSE <- (CLEAR-G<=9, ERECTED<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | 4 | 9 | 0.1111 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 2546 | `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | 3 | 10 | 0.1000 | 0.0000 | **rappresentante** |

La regola #2495 ha 4 attributi LHS contro 3 di #2546, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 26 regole; rappresentante scelta: #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1343 | `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | 4 | 5 | 1.0333 | 0.0000 | **rappresentante** |
| 1447 | `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | 4 | 6 | 3.8667 | 0.1667 | sbilanciata (somma distanze 3.8667 contro 1.0333) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1343 ha la somma di distanze minima (1.0333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1447 (3.8667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 8 | #1234 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=8]` | #1200 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1206, #1215, #1220, #1222, #1230, #1242, #1243, #1244, #1245, #1250, #1257, #1261 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #1248 `LOCATION <- (CLEAR-G<=9, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=8]` | #1205 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1207 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #1231 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1209 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #1252 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1211 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=8]` | #1224, #1226 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1262 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #1212, #1249 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1255 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1216 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=9, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=8]` | #1217, #1228, #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 8 | #1218 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=50, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=8]` | #1219, #1221, #1251, #1256 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 8 | #1227 `LOCATION <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=8]` | #1247, #1254, #1258 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1232, #1235, #1241, #1246, #1263 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1479 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #1266, #1284, #1295, #1303, #1366, #1373, #1422 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1287 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1267, #1269, #1289, #1298, #1312, #1313, #1318, #1329, #1367, #1370, #1378, #1394, #1407, #1432, #1435, #1465 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1272 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #1294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1278 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #1309, #1434, #1445, #1452, #1458 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1419 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #1279 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1280 `LOCATION <- (LENGTH<=30, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=7]` | #1323, #1357 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1417 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #1282, #1283, #1296, #1450, #1453, #1455, #1459 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1321 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1286 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1288 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=9, TYPE<=5) [RHS<=7]` | #1316, #1352, #1353, #1371, #1381, #1392 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1290 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=9, TYPE<=4) [RHS<=7]` | #1292, #1327, #1424, #1473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1291 `LOCATION <- (ID<=1, LENGTH<=40, MATERIAL<=4, RIVER<=9, TYPE<=6) [RHS<=7]` | #1325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1293 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #1307, #1315, #1322, #1364, #1369, #1374, #1385, #1398, #1415, #1433, #1444 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #1478 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #1297, #1421, #1449, #1454 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1302, #1306, #1324, #1326, #1337, #1338, #1360, #1377, #1384, #1386, #1387, #1403, #1405, #1408, #1409, #1412, #1425, #1428, #1429, #1431, #1441, #1446, #1447, #1461, #1466 | condizione ridondante × 24; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #1305 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=0, RIVER<=9, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1423, #1427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1319 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1382, #1393 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1328 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=9, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=7]` | #1363, #1467 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1330 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=40, RIVER<=9) [RHS<=7]` | #1334, #1346, #1355, #1460, #1475, #1480 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1331 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=7]` | #1345, #1351, #1471 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1380 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=7]` | #1333, #1336, #1339, #1354, #1359, #1390, #1402, #1404, #1411, #1430, #1476 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #1457 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1365 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1440 `LOCATION <- (CLEAR-G<=9, ID<=2, LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1406 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1442 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1420 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1716 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #1485, #1761 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1486, #1498, #1499, #1501, #1512, #1521, #1531, #1532, #1533, #1534, #1535, #1538, #1550, #1551, #1552, #1554, #1558, #1559, #1560, #1561, #1573, #1575, #1584, #1589, #1590, #1591, #1600, #1601, #1602, #1603, #1621, #1622, #1625, #1626, #1630, #1631, #1632, #1633, #1637, #1640, #1643, #1648, #1650, #1652, #1653, #1675, #1676, #1677, #1678, #1679, #1680, #1687, #1692, #1697, #1701, #1702, #1705, #1706, #1707, #1708, #1709, #1715, #1717, #1723, #1724, #1727, #1728, #1729, #1734, #1752, #1753, #1762, #1763, #1764, #1771 | condizione ridondante × 72; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #1500 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #1667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1684 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=6]` | #1508, #1510, #1515, #1542, #1546, #1547, #1549, #1571, #1572, #1608, #1615, #1619, #1620, #1658, #1681, #1688, #1695, #1733 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1618 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1509, #1545, #1570, #1748 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1544 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1569, #1587, #1656, #1657, #1689, #1693, #1694, #1747 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1557 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=6]` | #1566, #1574, #1582, #1712, #1746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1696 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #1666 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1888 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #1776, #1780, #1793, #1823, #1838, #1854, #1856, #1863, #1874, #1875, #1889, #1911, #1921, #1922 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 5 | #1788 `LOCATION <- (LENGTH<=10, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1814, #1817, #1827, #1834, #1872, #1881, #1913, #1914 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1928 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #1792, #1843, #1882, #1929 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1977 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1931, #1949, #1950, #1961, #1975, #1978, #1980, #1981, #1995, #1996, #2000, #2001, #2009, #2032 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2413 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #2403, #2438, #2544 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2508 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #2404, #2426, #2470, #2476, #2502, #2517 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2548 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #2407, #2415, #2446, #2491, #2531 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2530 `PURPOSE <- (ERECTED<=9, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #2408, #2457, #2527 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2496 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, SPAN<=9) [RHS<=7]` | #2410, #2459 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2412 `PURPOSE <- (ERECTED<=3, LENGTH<=90, SPAN<=5) [RHS<=7]` | #2518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2414 `PURPOSE <- (ERECTED<=6, LENGTH<=90, SPAN<=3) [RHS<=7]` | #2439, #2515 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2416 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #2418, #2420, #2421, #2431, #2432, #2445 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2417 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #2447, #2485 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2423, #2427, #2456 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2428, #2435, #2543 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2434 `PURPOSE <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=7]` | #2452 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2440, #2495, #2534 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2442 `PURPOSE <- (ERECTED<=3, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=7]` | #2465, #2487 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2443 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=7]` | #2488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2547 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, REL-L<=9) [RHS<=7]` | #2448, #2474, #2483, #2523 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2450, #2529, #2551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2454 `PURPOSE <- (ERECTED<=6, MATERIAL<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2520 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #2462 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2464, #2486, #2528 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2533 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2467 `PURPOSE <- (CLEAR-G<=9, ERECTED<=2, RIVER<=9) [RHS<=7]` | #2492, #2526 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2475 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #2477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2479 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2480, #2522 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2490 `PURPOSE <- (ERECTED<=9, LENGTH<=90, RIVER<=9, TYPE<=5) [RHS<=7]` | #2510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2525 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2497 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2514 `PURPOSE <- (ERECTED<=1, LOCATION<=1) [RHS<=7]` | #2501 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2553 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #2506 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2513 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #2516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2552 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #2519 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2539 `PURPOSE <- (ERECTED<=1, MATERIAL<=2) [RHS<=7]` | #2549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2564 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=2, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2556 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2571 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2559 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2570 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2574, #2585 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #2604 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #2594, #2598, #2601 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 4 | #2605 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=5) [RHS<=4]` | #2600, #2621 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #2606 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #2614 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2692 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #2626, #2630, #2648, #2668, #2693, #2719, #2720, #2721, #2732, #2743, #2748, #2749, #2750, #2769, #2781, #2785, #2788, #2804, #2805, #2806, #2809, #2810, #2817, #2818, #2819, #2827, #2846, #2847, #2874, #2875, #2876, #2884, #2886, #2898, #2913, #2915, #2929, #2933, #2934, #2935, #2943, #2957, #2964, #2997, #3009, #3030, #3037, #3069, #3078, #3084, #3089, #3090, #3118, #3119 | condizione ridondante × 54 |
| RHS=PURPOSE, soglia 0 | #2646 `PURPOSE <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #2628, #2629, #2640, #2699, #2700, #2703, #2726, #2727, #2741, #2744, #2745, #2753, #2780, #2800, #2808, #2815, #2821, #2836, #2838, #2841, #2843, #2844, #2845, #2849, #2850, #2852, #2858, #2867, #2882, #2894, #2897, #2958, #2998, #3006, #3054, #3105, #3126 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2932 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=4) [RHS<=0]` | #2633, #2635, #2686, #2691, #2792, #2793, #2811, #2880, #2916, #2976, #2977, #3065, #3066, #3116, #3117, #3138 | condizione ridondante × 16 |
| RHS=PURPOSE, soglia 0 | #2652 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #2634, #2653, #2730, #2731, #2755, #2756, #2760, #2761, #2786, #2947, #2955, #2966, #3051, #3059 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2931 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #2636, #2684, #2794, #2881, #2992, #3067, #3115, #3137 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #3034 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2637, #2638, #2654, #2885, #2917, #2927, #2928, #2954, #2975, #3079, #3091, #3092, #3107, #3111, #3113 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2832, #2973, #3032 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2996 `PURPOSE <- (ERECTED<=9, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2643, #2778, #2779, #2906, #3014, #3017, #3018, #3120 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #2649 `PURPOSE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2771, #2801, #3033, #3071 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #3135 `PURPOSE <- (ERECTED<=0, LENGTH<=90) [RHS<=0]` | #2650 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2772 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #2676, #2733, #2734, #2746, #2758, #2763, #2764, #2768, #2773, #2784, #2795, #2796, #2797, #2798, #2799, #2824, #2831, #2912, #2999, #3050, #3055, #3056, #3057, #3058, #3062, #3063, #3064, #3070, #3075, #3076, #3110, #3142, #3143, #3144 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #2683 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #2754 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2919 `PURPOSE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #2728, #2767, #2820, #2944, #2951, #2974, #3035, #3108 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #2737 `PURPOSE <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, TYPE<=5) [RHS<=0]` | #2893, #3061, #3104, #3145 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3042 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #2742, #2802, #2803 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #2751 `PURPOSE <- (LANES<=0.9, LENGTH<=0, LOCATION<=9, REL-L<=1, SPAN<=5) [RHS<=0]` | #2752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2949 `PURPOSE <- (LANES<=0.9, LENGTH<=10, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #2782, #2783, #2854, #2855, #2891, #2918, #2971, #2984, #2991, #3025, #3027, #3028, #3029, #3080, #3140 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #3125 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #2807, #2965 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3082 `PURPOSE <- (ERECTED<=6, LENGTH<=0, REL-L<=0) [RHS<=0]` | #2848, #2864, #2868, #2895, #2936, #2963, #3109 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #3102 `PURPOSE <- (ID<=1, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #2914, #2926, #2942, #2972, #3019, #3031, #3052, #3077, #3123, #3124, #3132, #3133 | condizione ridondante × 12 |
| RHS=PURPOSE, soglia 0 | #2946 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=0]` | #3112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2950 `PURPOSE <- (LANES<=0.9, LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=0]` | #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642, #3666, #3678, #3752 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3576, #3754, #3788, #3928, #4084 | condizione ridondante × 9 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3686 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #3513, #3561, #3671, #3714, #3847 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3657 `LANES <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3544, #3545 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3546 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #3810, #3829 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3556 `LANES <- (ERECTED<=9, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #3570, #3827 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3871 `LANES <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3720, #3893, #3948 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3994 `LANES <- (ERECTED<=9, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #3782, #3814 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4162, #4203, #4210, #4227, #4264, #4273, #4275, #4326, #4396, #4531, #4544, #4620, #4643, #4651, #4679, #4682 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4126, #4509, #4510 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4159 `CLEAR-G <- (ERECTED<=9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #4160, #4192, #4288, #4382, #4475, #4479, #4612, #4676 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4171, #4202, #4209, #4263, #4395, #4397, #4543, #4546, #4621, #4644, #4650, #4652, #4680, #4683 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4532 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4299 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4331 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4550, #4663 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5298 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #5222, #5263, #5293, #5369, #5371, #5447 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5239, #5256, #5257, #5274, #5438, #5439 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5308, #5362, #5402, #5460 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5231 `MATERIAL <- (ERECTED<=9, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #5260, #5265, #5284, #5295, #5359, #5434, #5474 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5232 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, TYPE<=7) [RHS<=3]` | #5244, #5281, #5318 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5234 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #5304 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5314 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=3]` | #5235, #5388 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5433 `MATERIAL <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #5237, #5459 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5400 `MATERIAL <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=3]` | #5241, #5275, #5277, #5319, #5390 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5389 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=3]` | #5242 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247, #5266, #5286, #5287, #5373, #5393, #5396, #5411, #5423, #5425, #5430, #5458 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 3 | #5249 `MATERIAL <- (ERECTED<=9, ID<=1, LENGTH<=90, REL-L<=0, TYPE<=7) [RHS<=3]` | #5253, #5317, #5358, #5377 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5296, #5409, #5440 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5321 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5280, #5289, #5305, #5309, #5372, #5381, #5401, #5408, #5446 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #5462 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=7) [RHS<=3]` | #5282 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5323 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=7, REL-L<=0) [RHS<=3]` | #5283, #5299, #5313, #5324, #5344, #5375, #5376, #5383, #5394, #5395, #5397, #5398, #5406, #5407, #5410, #5413, #5426, #5465, #5467, #5468 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5297, #5315, #5316, #5348, #5418, #5477 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5385 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5331, #5463 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5350 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #5470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5352 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=90, REL-L<=0) [RHS<=3]` | #5399, #5454 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5419 `MATERIAL <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5353, #5364, #5453 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5448 `MATERIAL <- (CLEAR-G<=9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #5370, #5449 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5374 `MATERIAL <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9, T-OR-D<=9, TYPE<=6) [RHS<=3]` | #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5596, #5696, #5812, #5973 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5482 `MATERIAL <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #5489, #5508, #5576, #5626, #5681, #5706, #5758, #5796, #5948 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #5551 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5484, #5501, #5803, #6029 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5488 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #5510, #5535, #5588, #5589, #5986, #6022, #6023 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5597, #5842, #6009, #6010 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5616 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5494, #5544, #5623, #5677, #5733, #5779, #5870, #5984 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5500 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #5736, #5873 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5502 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #5503, #5956 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5631 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #5521, #5612, #5731, #5759, #5859, #5949, #5991 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6039 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #5523, #5549, #5553, #5563, #5568, #5699, #5704, #5718, #5719, #5789, #5809, #5910, #5980, #6013 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 0 | #5693 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=7, REL-L<=0, RIVER<=9) [RHS<=0]` | #5524, #5555, #5591, #5691, #5698, #5742, #5820, #5828 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5715 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #5525, #5689, #5692, #5913 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5566 `MATERIAL <- (ERECTED<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5529, #5584, #5738, #6014 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5534 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5536, #5875, #5914 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5546 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #5548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5617 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5554, #5562, #5606, #5648, #5655, #5656, #5657, #5658, #5661, #5701, #5732, #5765, #5793, #5795, #5801, #5802, #5853, #5967, #5968 | condizione ridondante × 19 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5994, #5995 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5567 `MATERIAL <- (ERECTED<=6, LENGTH<=90, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5583, #6031 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6030 `MATERIAL <- (ERECTED<=9, LENGTH<=90, REL-L<=0, TYPE<=3) [RHS<=0]` | #5577, #5586 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5627 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5857 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5635 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5741, #5743, #5933 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5639, #5640, #5641, #5654, #5666, #5667, #5678, #5688, #5711, #5716, #5717, #5728, #5833, #5854, #5855, #5856, #5879, #5881, #5883, #5900, #5911, #5912, #5928, #6033 | condizione ridondante × 24 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5822 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5643, #5821 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5645 `MATERIAL <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #5874 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #6024 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #5862, #5863, #5877, #5907, #5923, #5940, #5960, #5962, #5963, #5977, #6003, #6006, #6020, #6021 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 0 | #5896 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #5897, #5931 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5952 `MATERIAL <- (ERECTED<=9, LENGTH<=70, PURPOSE<=7, REL-L<=0, RIVER<=9) [RHS<=0]` | #5954, #6015 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5993 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6040, #6072, #6077, #6078, #6110, #6117, #6161, #6165, #6186 | condizione ridondante × 9 |
| RHS=SPAN, soglia 6 | #6061 `SPAN <- (LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=6]` | #6041, #6044, #6045, #6062, #6063, #6100, #6185, #6198, #6214 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6094, #6134, #6190, #6206 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6218 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #6054, #6076 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6056, #6096, #6097, #6207 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6083 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6059, #6118, #6126, #6152 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6075 `SPAN <- (ERECTED<=9, ID<=1, LENGTH<=90) [RHS<=6]` | #6162, #6173 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6089 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6158 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=6]` | #6121, #6192 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6132 `SPAN <- (ERECTED<=4, ID<=1, LANES<=0.9, PURPOSE<=6, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #6189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6149 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=6]` | #6220 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6373 `SPAN <- (CLEAR-G<=9, ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #6462, #6502, #6547 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6628 `REL-L <- (CLEAR-G<=9, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=2]` | #6555, #6755 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6774 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6567 `REL-L <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=9) [RHS<=2]` | #6568, #6569, #6666, #6689, #6699 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6663 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=9) [RHS<=2]` | #6575, #6622, #6744 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715, #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7690, #7697, #7698 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7701, #7707, #7774, #7827 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7702, #7703, #7751, #7766, #7778, #7796, #7799, #7806, #7810, #7811, #7829, #7831, #7834, #7875, #7876, #7898, #7900 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #7754 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7706, #7736, #7759, #7762, #7763, #7800, #7820, #7826, #7836, #7866, #7888, #7899 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7709, #7732, #7760, #7797, #7844, #7864 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7714, #7721, #7730, #7731, #7733, #7739, #7743, #7752, #7770, #7789, #7790, #7793, #7837, #7846, #7847, #7877, #7880, #7881, #7892, #7893, #7897 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7724, #7756, #7798, #7809, #7815, #7821, #7824, #7838, #7873 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7768, #7777, #7786, #7818, #7828, #7830, #7862, #7863, #7868, #7870, #7896 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #7943 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #7911, #7936, #7987, #8037, #8070, #8128, #8167, #8174, #8202, #8205 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8010 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.9) [RHS<=6]` | #7942, #7991, #8050, #8081, #8112 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #7995 `TYPE <- (ERECTED<=0, LANES<=0.9, REL-L<=0) [RHS<=6]` | #7953, #7981, #8003, #8013, #8051, #8076, #8110, #8125, #8143, #8209 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7960 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, REL-L<=1) [RHS<=6]` | #8005, #8025, #8028, #8031, #8056, #8113, #8156, #8157, #8193 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #8116 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #7969, #7971, #7979, #8042, #8065, #8086, #8190, #8219 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #8039 `TYPE <- (LENGTH<=60, LOCATION<=9, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=6]` | #8154 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8201 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #8203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8230 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #8223, #8229, #8240, #8247, #8300, #8310, #8322 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8224 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8232, #8246, #8264, #8275, #8282, #8327, #8328 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8252 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #8233, #8239, #8245, #8256, #8262, #8268, #8274, #8280, #8291, #8292, #8326, #8332 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8307 `TYPE <- (LENGTH<=70, LOCATION<=9, PURPOSE<=6, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=5]` | #8273 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8294 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=9, T-OR-D<=9) [RHS<=5]` | #8311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8344 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=70, MATERIAL<=4, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8435, #8436, #8480, #8560 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8347 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8349, #8355, #8363, #8369, #8440, #8533, #8591, #8634, #8643, #8708, #8819, #8839, #8842, #8951 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #8365 `TYPE <- (CLEAR-G<=9, ERECTED<=7, LENGTH<=70, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #8366, #8443, #8486, #8500, #8737, #8756 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2397 | `PURPOSE <- (SPAN<=9) [RHS<=8]` | 498 |
| 2400 | `PURPOSE <- (LOCATION<=9) [RHS<=8]` | 232 |

Copertura: Cov(A→B) = 38.61%, Cov(B→A) = 100.00%; il minimo è 38.61%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7698 regole riduce il termine quadratico di circa **1.4 volte** ((8961/7698)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7340 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_1/soglia_9/rfd_potate_bridges_28_1_soglia_9.csv`
