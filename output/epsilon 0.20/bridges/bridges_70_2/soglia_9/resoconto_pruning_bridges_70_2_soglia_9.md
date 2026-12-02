# Potatura semantica delle RFD — bridges_70_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_70_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7132 |
| RFD rimosse | 1829 |
| Riduzione | 20.4% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7132 |
| Cluster con più di una RFD | 388 |
| Cluster da una sola RFD | 6744 |
| RFD con donor set vuoto (non fuse) | 6569 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.58x |

## Lettura del risultato

La riduzione è 20.4% (1829 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 388 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2454 | `PURPOSE <- (ERECTED<=6, MATERIAL<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | 4 | 9 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 2546 | `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | 3 | 9 | 0.0000 | 0.0000 | **rappresentante** |

La regola #2454 ha 4 attributi LHS contro 3 di #2546, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 26 regole; rappresentante scelta: #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1343 | `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | 4 | 6 | 1.1667 | 0.0000 | **rappresentante** |
| 1344 | `LOCATION <- (LANES<=0.9, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | 4 | 6 | 4.9667 | 0.1667 | sbilanciata (somma distanze 4.9667 contro 1.1667) |
| 1380 | `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=7]` | 4 | 5 | 5.0000 | 0.2000 | sbilanciata (somma distanze 5.0000 contro 1.1667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1343 ha la somma di distanze minima (1.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1380 (5.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1189 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=9]` | #1193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1196 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1197, #1229, #1239, #1240 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1234 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=8]` | #1200, #1242 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1204, #1205, #1206, #1212, #1215, #1217, #1218, #1219, #1220, #1222, #1228, #1230, #1243, #1244, #1245, #1249, #1250, #1255, #1258 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1209 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #1213, #1216, #1231, #1247, #1251, #1252, #1256, #1259 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #1211 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=8]` | #1226 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1227, #1232, #1238, #1248, #1254, #1257, #1263 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1261 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=8]` | #1221 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1224 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #1223 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1235 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1246 `LOCATION <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #1241 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1442 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1266, #1284, #1295, #1303, #1373 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1267 `LOCATION <- (LANES<=0.9, LENGTH<=70, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=7]` | #1269, #1298, #1307, #1312, #1313, #1315, #1320, #1364, #1374, #1378, #1415, #1432 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1272 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #1294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1273 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #1275, #1277, #1280, #1323, #1372, #1383, #1413, #1448, #1469 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 7 | #1278 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #1322, #1435, #1452 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1287 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1279, #1289, #1297, #1318, #1328, #1359, #1363, #1365, #1390, #1394, #1419, #1437, #1457 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1282, #1283, #1302, #1336, #1337, #1338, #1339, #1344, #1354, #1377, #1380, #1387, #1402, #1403, #1409, #1411, #1412, #1423, #1425, #1430, #1441, #1453, #1454, #1455, #1461 | condizione ridondante × 23; sbilanciata × 2 |
| RHS=LOCATION, soglia 7 | #1330 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=40, RIVER<=9) [RHS<=7]` | #1288, #1290, #1292, #1309, #1327, #1345, #1346, #1352, #1355, #1371, #1424, #1460, #1473 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 7 | #1291 `LOCATION <- (ID<=1, LENGTH<=40, MATERIAL<=4, RIVER<=9, TYPE<=6) [RHS<=7]` | #1325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1305 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=0, RIVER<=9, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1306, #1427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1331 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=7]` | #1316, #1351, #1353, #1392, #1458, #1471 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1319 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1382, #1393 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1321 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1333, #1369, #1407, #1421, #1456, #1476 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | #1326, #1360, #1384, #1386, #1408, #1417, #1428, #1429, #1431, #1459 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 7 | #1400 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #1399, #1401, #1463, #1464 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1467 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=7]` | #1440 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1468 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #1445, #1480 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1485, #1500, #1531, #1555, #1557, #1566, #1574, #1582, #1603, #1653, #1666, #1675, #1696, #1712, #1716, #1746, #1761 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 6 | #1486 `LOCATION <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=3) [RHS<=6]` | #1498, #1512, #1515, #1532, #1534, #1538, #1546, #1550, #1559, #1584, #1591, #1600, #1615, #1621, #1631, #1637, #1650, #1676, #1679, #1695, #1705, #1727, #1728, #1729, #1752, #1763 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=LOCATION, soglia 6 | #1575 `LOCATION <- (LANES<=0.9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #1521, #1533, #1535, #1542, #1547, #1558, #1590, #1608, #1620, #1630, #1633, #1648, #1658, #1678, #1692, #1702, #1733, #1753 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1618 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1544, #1545, #1656, #1657, #1693, #1694 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 6 | #1551 `LOCATION <- (LANES<=0.9, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1552, #1560, #1561, #1589, #1601, #1619, #1622, #1632, #1643, #1652, #1677, #1680, #1701, #1723, #1734, #1771 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1691 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1592, #1593, #1594, #1636, #1641, #1642, #1718, #1719, #1722, #1742, #1743, #1769, #1770, #1775 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 5 | #1888 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #1776, #1793, #1838, #1863, #1874, #1911, #1921, #1922 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 5 | #1823 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #1780, #1854, #1875, #1889 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1893 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #1792, #1843 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1795 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #1856 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1878 `LOCATION <- (ERECTED<=2, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #1808, #1809, #1810, #1811, #1812, #1826, #1832, #1847, #1848, #1894, #1895, #1897 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 5 | #1928 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #1929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1977 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1931, #1949, #1950, #1961, #1975, #1996 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 4 | #1978 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=4]` | #2000, #2001, #2009, #2032 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2057 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=30, PURPOSE<=6, T-OR-D<=9) [RHS<=3]` | #2068 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #2178 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=30, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #2180 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2404, #2426, #2442, #2465, #2476 | sbilanciata × 5 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2406, #2443, #2516 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2531 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #2407, #2415, #2474, #2491 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2409 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #2449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2459, #2480, #2487, #2505 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2427, #2429, #2462, #2468, #2470, #2493, #2500, #2502, #2522 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2428, #2501 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2446 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2483, #2547 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2503, #2504, #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2549 `PURPOSE <- (ERECTED<=1, SPAN<=5) [RHS<=7]` | #2450, #2451 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2481 `PURPOSE <- (CLEAR-G<=9, ERECTED<=1) [RHS<=7]` | #2453, #2463, #2539 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2454, #2495, #2534 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2526 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2456, #2489, #2497, #2525 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467, #2492, #2520, #2524 | sbilanciata × 4 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528, #2541 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2475 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2479, #2486 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2496 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, SPAN<=9) [RHS<=7]` | #2517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2532 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2555, #2556, #2557, #2558, #2559, #2560, #2561, #2562, #2563, #2564, #2565, #2566, #2567, #2568, #2569, #2570, #2571, #2572, #2573, #2574, #2575, #2576, #2577, #2578, #2579, #2580, #2581, #2582, #2583, #2584, #2585, #2586, #2587, #2588, #2589, #2590, #2591 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2593, #2594, #2595, #2596, #2597, #2599, #2600, #2601, #2602, #2603, #2604, #2605, #2606, #2607, #2609, #2610, #2611, #2612, #2613, #2614, #2615, #2616, #2617, #2618, #2620, #2621 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2767, #2820, #2919, #3108 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2645 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2724, #2833, #2940, #3074 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2650 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=0.9, MATERIAL<=4) [RHS<=0]` | #2664, #2673, #2747, #2816, #2823, #2883, #2924, #2941, #3023, #3024 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2719 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=5, SPAN<=5) [RHS<=0]` | #2763, #2817, #2957, #3123 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2728 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=9) [RHS<=0]` | #2944, #2951 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2788 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2743, #2781, #2785, #2805, #2810, #2827, #2846, #2847, #2874, #2875, #2886, #2933, #2934, #3019, #3030, #3031, #3102 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2804 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #3091 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2987 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #2835, #2837, #2938 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 20 | #3277 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9) [RHS<=20]` | #3263 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3927 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4121 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=0]` | #4210, #4481, #4544 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4264, #4651 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4152, #4153, #4181, #4211, #4260, #4283, #4379, #4510, #4635, #4641, #4696 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4126 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4509 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4369 `CLEAR-G <- (ERECTED<=7, LENGTH<=10, LOCATION<=9) [RHS<=0]` | #4127, #4130, #4170, #4184, #4191, #4218, #4235, #4255, #4259, #4303, #4307, #4319, #4343, #4344, #4394, #4444, #4450, #4453, #4463, #4485, #4552, #4584, #4607, #4613, #4664, #4698, #4717 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4128 `CLEAR-G <- (LENGTH<=30, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4179, #4180, #4491 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4339 `CLEAR-G <- (ERECTED<=9, ID<=1, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4131, #4207, #4213, #4278, #4340, #4341, #4402, #4472, #4487, #4489 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4134 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4161, #4166, #4182, #4247, #4281, #4305, #4325, #4342, #4380, #4384, #4525, #4579, #4608, #4688, #4712, #4713, #4714 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4143 `CLEAR-G <- (ERECTED<=2, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4144, #4164, #4176, #4189, #4205, #4244, #4287, #4293, #4304, #4309, #4314, #4315, #4426, #4462, #4502, #4504, #4505, #4527, #4528, #4529, #4562, #4581, #4583, #4596, #4598, #4600, #4610, #4626, #4693, #4702 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4147, #4148, #4194, #4250, #4313, #4572 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4150, #4151, #4167, #4168, #4222, #4245, #4286, #4300, #4301, #4310, #4311, #4352, #4354, #4356, #4360, #4371, #4372, #4392, #4401, #4478, #4493, #4518, #4520, #4521, #4522, #4537, #4538, #4669, #4671 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4155, #4165, #4173, #4177, #4178, #4204, #4234, #4239, #4240, #4251, #4308, #4378, #4388, #4399, #4415, #4424, #4430, #4435, #4465, #4506, #4551, #4565, #4576, #4577, #4619, #4636, #4642, #4655, #4667, #4697, #4708 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #4433 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=0]` | #4156, #4158, #4421, #4434, #4589, #4591, #4637 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4157 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, MATERIAL<=4, REL-L<=0, TYPE<=7) [RHS<=0]` | #4174, #4422 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4227 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #4162, #4620, #4643 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4439 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4163, #4196, #4322, #4707 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4370 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #4169, #4221, #4355, #4363, #4467, #4519 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4461 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, LOCATION<=9, PURPOSE<=7) [RHS<=0]` | #4171, #4351, #4447 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4368 `CLEAR-G <- (ERECTED<=2, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #4188, #4220, #4285, #4438, #4440, #4494, #4503, #4582, #4587, #4595, #4672 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4294 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #4190, #4297, #4332, #4333, #4365 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4569 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #4199, #4223, #4226, #4357, #4488, #4614 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4202, #4209, #4263, #4395, #4397, #4543, #4546, #4621, #4644, #4650, #4652, #4680, #4683 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4203, #4396, #4682 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4208 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4530, #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4233 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=0]` | #4276, #4327, #4398, #4545 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4645 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=0]` | #4248, #4705 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4715 `CLEAR-G <- (ID<=1, LENGTH<=20, LOCATION<=9, SPAN<=5) [RHS<=0]` | #4267, #4383, #4408, #4476, #4630, #4681 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4468 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, TYPE<=5) [RHS<=0]` | #4268, #4316, #4338, #4496, #4497, #4550, #4663 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #4337 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #4269, #4359, #4603 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4387 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #4280, #4282, #4291, #4330, #4526, #4656 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4284 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4602, #4700 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4290 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4329, #4534 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4459 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=9, PURPOSE<=7) [RHS<=0]` | #4299, #4679 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4507, #4675 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4362 `CLEAR-G <- (LENGTH<=30, LOCATION<=9, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #4320, #4473, #4501, #4511 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4674 `CLEAR-G <- (ERECTED<=9, LENGTH<=30, SPAN<=5, TYPE<=6) [RHS<=0]` | #4323 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4460 `CLEAR-G <- (ERECTED<=9, LENGTH<=70, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #4326 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4331 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4364 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4500, #4539, #4574, #4677 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4417 `CLEAR-G <- (LENGTH<=20, LOCATION<=9, SPAN<=3, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4407, #4555, #4558, #4575, #4611 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4609, #4654 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4531 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4535, #4536 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4605 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4578 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4592 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #4638 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4615 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #4616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4673 `CLEAR-G <- (ERECTED<=9, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #4622 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4727 `T-OR-D <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4725, #4733, #4734, #4752, #4763, #4774, #4789, #4800, #4811, #4817, #4838, #4888, #4917, #4931, #5120 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4726 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4728, #4743, #4750, #4757, #4834, #4974 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #4730, #4846, #5017 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #4731, #4742, #4760, #4791, #4843, #4942, #5182 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4735 `T-OR-D <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=0]` | #5052, #5056 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #4744, #4868, #4933, #4964, #5178 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4751, #4755, #4765, #4786, #4802, #4850, #4880, #4930, #4973, #5161, #5194 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4740, #4756, #4824, #5011, #5162 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4810, #4849, #4894 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5115 `T-OR-D <- (ERECTED<=0, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #4746, #4956, #5049 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4799 `T-OR-D <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4747, #4753, #4769, #4771, #4776, #4856, #4999, #5043 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4748 `T-OR-D <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=0]` | #4886, #4925, #5035 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4790 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #4758, #4941, #4995, #5116, #5154 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4766 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #4761, #4770, #4775, #4785, #4794, #4832, #4929, #4940, #4954, #4976, #5050 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4762, #4768, #4809, #4833, #4950, #5071, #5168 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4764 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #4908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5082 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4767, #4893 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4772 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, SPAN<=5) [RHS<=0]` | #4851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4773, #4804, #4805, #4866 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4777 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LOCATION<=4, REL-L<=1) [RHS<=0]` | #4780, #4882, #5108, #5170 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4825 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #4778, #4787, #4795, #4814, #5075 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4779 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, SPAN<=5, TYPE<=5) [RHS<=0]` | #4839 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5127 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #4781, #4782, #4788, #4792, #4807, #4813, #4819, #4852, #5097 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #4783 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #5033, #5065, #5073, #5134 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5128 `T-OR-D <- (ERECTED<=7, LENGTH<=50, REL-L<=1) [RHS<=0]` | #4793, #4808, #4815, #4842, #4891, #5057, #5098 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4796 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #4841, #4896, #4922, #4923, #4944, #4994, #5018, #5019, #5046, #5047 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #4835 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=7, PURPOSE<=6, REL-L<=9, TYPE<=4) [RHS<=0]` | #4797, #4898 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4798 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4803, #4911, #5092 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4812 `T-OR-D <- (ERECTED<=5, LENGTH<=90, LOCATION<=9, REL-L<=1) [RHS<=0]` | #4806, #4818, #4844, #5129 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4816 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #4837 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4822 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #4823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4926 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #4827, #4828, #4889, #4916, #4982, #4983, #5087, #5091, #5165 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #4829 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4924, #5034, #5059, #5155, #5159, #5191 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4830 `T-OR-D <- (ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=6) [RHS<=0]` | #4831, #4912, #5086 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4901 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4836, #5099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5006 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4840, #5113 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4913 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #4847, #4859, #4990, #5013, #5180 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4848 `T-OR-D <- (ERECTED<=9, LENGTH<=90, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=0]` | #5081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4853 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4870, #4951, #5000, #5064, #5166 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4857, #5197 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4899, #5041, #5181 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4860, #4920, #5042, #5171, #5177 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4861 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=0]` | #5032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4862 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4975, #5139 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5179 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #4863, #5014, #5022 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4867 `T-OR-D <- (LANES<=0.9, LOCATION<=0, REL-L<=1, SPAN<=9) [RHS<=0]` | #4993, #5021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4902 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #4869, #4878, #4879, #4932, #4949, #5010, #5196 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #5124 `T-OR-D <- (ERECTED<=9, LENGTH<=30, REL-L<=1) [RHS<=0]` | #4871, #5053 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5163 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #4872, #4943, #5169 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5007 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4874, #5072 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4877 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #5151 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4881 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #5167 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4967 `T-OR-D <- (ERECTED<=3, LENGTH<=90, TYPE<=5) [RHS<=0]` | #4883, #5198 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5126 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #4887, #4892, #5083 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5125 `T-OR-D <- (ERECTED<=3, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4890, #4991, #5063, #5078 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4895 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5029, #5089, #5090 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4910 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=40, REL-L<=1) [RHS<=0]` | #4897, #4909, #4992, #5051, #5112, #5114 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #5025 `T-OR-D <- (ERECTED<=5, LANES<=0.9, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4900 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4903 `T-OR-D <- (LENGTH<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #5109 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4904 `T-OR-D <- (ERECTED<=3, LOCATION<=4, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4905 `T-OR-D <- (ERECTED<=4, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4906 `T-OR-D <- (ERECTED<=3, LOCATION<=7, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #5119, #5135 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5111 `T-OR-D <- (LENGTH<=40, REL-L<=1, RIVER<=9, TYPE<=5) [RHS<=0]` | #4915, #5037, #5148 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5016 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #4918 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4919 `T-OR-D <- (ERECTED<=3, LANES<=0.9, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5156 `T-OR-D <- (LENGTH<=30, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #4921 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #5088 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4966 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #4928, #4939, #4953, #4968, #5012, #5028, #5100, #5147 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4935 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=10) [RHS<=0]` | #5189 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4936 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=9, REL-L<=1) [RHS<=0]` | #5020, #5040, #5074, #5123 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5070 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4937, #4947, #5005, #5055, #5058, #5173 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #5054 `T-OR-D <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4938, #5174 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4946 `T-OR-D <- (CLEAR-G<=9, ERECTED<=3, ID<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4952 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #5146 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4957 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #5003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5009 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #4958, #5190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5093 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4959, #5030, #5031, #5036, #5044, #5061, #5066, #5068, #5069, #5095, #5096, #5106, #5107, #5186 | condizione ridondante × 9; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4961 `T-OR-D <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, RIVER<=9, TYPE<=6) [RHS<=0]` | #4989, #5175 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5187 `T-OR-D <- (LENGTH<=0, LOCATION<=9, PURPOSE<=6) [RHS<=0]` | #4963 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4969 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #5195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4970 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #5024, #5183 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5102 `T-OR-D <- (ERECTED<=2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #4971, #5048, #5117 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4996 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5136, #5152 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5002 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5026, #5085, #5104, #5105 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #5188 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #5015, #5077, #5103 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5027 `T-OR-D <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5045, #5062, #5084 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5184 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, TYPE<=4) [RHS<=0]` | #5067, #5172, #5185 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5079 `T-OR-D <- (ERECTED<=5, LENGTH<=90, RIVER<=9, TYPE<=6) [RHS<=0]` | #5137, #5153 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5080 `T-OR-D <- (ERECTED<=9, LENGTH<=50, RIVER<=9, TYPE<=6) [RHS<=0]` | #5138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5094 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #5110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5141 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5219 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=9, SPAN<=5) [RHS<=3]` | #5246, #5313, #5330, #5394, #5395, #5397, #5398, #5407, #5410, #5412, #5465, #5467, #5468, #5469 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5476 `MATERIAL <- (ERECTED<=9, LENGTH<=0) [RHS<=3]` | #5220 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5233, #5278, #5350, #5369, #5449 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5340, #5432 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5308, #5361, #5362, #5402, #5460 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #5335 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #5230, #5274, #5339, #5390, #5435 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #5314 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=3]` | #5235, #5374, #5380 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5236 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=6) [RHS<=3]` | #5341, #5438, #5439 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5334 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=3]` | #5239 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5429 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5242, #5291, #5300, #5345, #5346, #5382, #5425, #5427, #5430, #5431, #5444 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247, #5266, #5286, #5287, #5389, #5396 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5252 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5285, #5351, #5447, #5470 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5259 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3) [RHS<=3]` | #5263, #5328, #5347, #5354, #5370, #5371, #5437, #5448 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5289 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #5280, #5305, #5309, #5372, #5373, #5381, #5393, #5401, #5408, #5411, #5423, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5440 `MATERIAL <- (CLEAR-G<=9, LENGTH<=50, PURPOSE<=6, REL-L<=9, SPAN<=3) [RHS<=3]` | #5296, #5409, #5441 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #5297 `MATERIAL <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=20) [RHS<=3]` | #5315, #5316, #5418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5356, #5403, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5477 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #5348, #5433 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5459 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5695, #5810, #5894, #5987, #6034 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5491, #5786, #5787, #5858, #5884, #6010 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5528 `MATERIAL <- (ID<=1, LENGTH<=30, SPAN<=5, TYPE<=3) [RHS<=0]` | #5495, #5499, #5531, #5537, #5571, #5612, #5632, #5637, #5653, #5673, #5685, #5714, #5731, #5749, #5753, #5760, #5774, #5826, #5827, #5898, #5899, #5921, #5957, #6016 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5511, #5778, #5890, #5902, #5993 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5864 `MATERIAL <- (LANES<=0.9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #5522, #5613, #6009 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5523 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5563, #5568 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5645 `MATERIAL <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #5525, #5689, #5692, #5857, #5874, #5913 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5527 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5621, #5622, #5662, #5663, #5780, #5887, #5889, #5891, #5978, #5986 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #5534 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5606, #5639, #5640, #5641, #5648, #5654, #5655, #5657, #5658, #5661, #5666, #5667, #5688, #5690, #5711, #5716, #5717, #5728, #5793, #5801, #5802, #5833, #5853, #5854, #5855, #5875, #5879, #5881, #5883, #5900, #5911, #5912, #5914, #5928, #5940, #5962, #5968, #6003, #6006, #6020, #6021 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=MATERIAL, soglia 0 | #5560 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5541, #5542, #5561 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5554, #5562, #5607, #5608, #5617, #5627, #5642, #5656, #5659, #5668, #5670, #5671, #5700, #5701, #5715, #5732, #5765, #5794, #5795, #5798, #5799, #5800, #5862, #5863, #5877, #5880, #5882, #5995, #6023 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5564 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595, #5727 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5643 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5687 `MATERIAL <- (LANES<=0.9, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #5807, #5811, #5865, #5901 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6025 `MATERIAL <- (LENGTH<=20, REL-L<=9, SPAN<=3, TYPE<=3) [RHS<=0]` | #5694 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5699 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, PURPOSE<=6) [RHS<=0]` | #5849, #5980 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5939 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #5704, #5705, #5767 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5718 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5910 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5719 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #5809, #6013 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6036 `MATERIAL <- (LANES<=0.9, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #5806, #5936, #5937 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5973 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #6033 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #6024 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #5917, #5923, #5960, #5961, #5963, #5965, #5967, #5976, #5977, #5994, #6005 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5924 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6095, #6119, #6121, #6133, #6190, #6206 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6098 `SPAN <- (ERECTED<=9, ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0) [RHS<=6]` | #6043, #6084, #6109, #6125, #6127, #6129, #6130, #6154, #6159, #6170, #6184 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045, #6100 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6050 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #6211 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6054 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=9) [RHS<=6]` | #6088, #6089, #6120, #6216, #6217 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6056, #6096, #6097, #6104, #6155, #6207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6057 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, MATERIAL<=2, REL-L<=9) [RHS<=6]` | #6065, #6072, #6086, #6117, #6188, #6209 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6061, #6136, #6185, #6214 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6070 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6172 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6106 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=2, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6073, #6085, #6116, #6187 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6153 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=0, RIVER<=9, TYPE<=7) [RHS<=6]` | #6081, #6131, #6157 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6162 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6099 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #6102 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6101 `SPAN <- (ERECTED<=9, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=5, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6114 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6118, #6128, #6194, #6195, #6223 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #6139 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6145 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #6148 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6174 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #6192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6179 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, REL-L<=1, RIVER<=9) [RHS<=6]` | #6180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6203 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6204, #6213 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #6228 `SPAN <- (ERECTED<=2, LENGTH<=70, REL-L<=1) [RHS<=4]` | #6225, #6227, #6230 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #6549 `SPAN <- (ERECTED<=2, LENGTH<=10) [RHS<=0]` | #6240, #6277, #6288, #6300, #6301, #6359, #6386, #6412, #6413, #6438, #6456, #6479, #6486, #6501, #6538 | condizione ridondante × 15 |
| RHS=SPAN, soglia 0 | #6383 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #6242, #6243, #6286, #6287, #6349, #6469, #6474, #6530, #6541 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6410 `SPAN <- (CLEAR-G<=9, ID<=1, LENGTH<=0, LOCATION<=9) [RHS<=0]` | #6269, #6509 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6276 `SPAN <- (CLEAR-G<=9, ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #6322, #6354, #6355, #6403, #6414, #6432, #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6504 `SPAN <- (CLEAR-G<=9, ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #6402, #6415 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6480 `SPAN <- (ERECTED<=7, LANES<=0.9, LENGTH<=0) [RHS<=0]` | #6510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6553 `REL-L <- (CLEAR-G<=9, LENGTH<=10, RIVER<=9) [RHS<=2]` | #6577, #6579, #6580, #6598, #6599, #6600, #6643, #6644, #6734 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6556, #6582, #6602, #6619, #6664 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6660 `REL-L <- (ID<=1, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6559 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6563, #6613, #6812 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6705 `REL-L <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6565, #6624, #6739 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699, #6798 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6610, #6637, #6641, #6662, #6744, #6788 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6584, #6648, #6693, #6702, #6713, #6748 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6585, #6668 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6589 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6593, #6692, #6763, #6776 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #6617 `REL-L <- (ERECTED<=9, SPAN<=5, TYPE<=4) [RHS<=2]` | #6591, #6592, #6630, #6638, #6675, #6706 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6596 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6607 `REL-L <- (ERECTED<=2, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6786 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=9) [RHS<=2]` | #6616, #6701 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6778 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #6618, #6766, #6767, #6772, #6800, #6801 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6667 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #6633, #6717, #6781 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635, #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647, #6771, #6806 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6658 `REL-L <- (LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=2]` | #6649, #6780 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6673, #6686, #6759, #6768 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6656 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=2]` | #6758, #6795 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6785, #6790 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6694 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6728 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6697 `REL-L <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6751 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6818 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6927, #7067 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6936 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=1]` | #6850, #6935, #6989, #6990, #7092 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6861 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6863, #6864, #6941, #6942, #7022, #7025, #7045, #7076, #7078 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #7055 `REL-L <- (ERECTED<=0, LANES<=0.9, LOCATION<=4, T-OR-D<=9) [RHS<=1]` | #6865, #6964, #7058, #7093 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7068 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #6874, #6909 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7019 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #6946, #6963, #7046, #7060, #7063 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6956 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #7023, #7044 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7149 `REL-L <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7244, #7245, #7335, #7376, #7379, #7381, #7545, #7558 | condizione ridondante × 8 |
| RHS=REL-L, soglia 0 | #7165 `REL-L <- (ERECTED<=0, LOCATION<=7, PURPOSE<=6, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #7424, #7449 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7330 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7331, #7422, #7546 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7469 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=5) [RHS<=0]` | #7377, #7380, #7517, #7547, #7557, #7586 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #7666 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7544, #7667 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7688 `TYPE <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7690 `TYPE <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=8]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7721 `TYPE <- (ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7700, #7730, #7748, #7753, #7765, #7849, #7855, #7878, #7881, #7903 | condizione ridondante × 10 |
| RHS=TYPE, soglia 7 | #7777 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7702, #7786, #7806, #7838, #7862, #7876, #7898 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7751 `TYPE <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #7703, #7778, #7809, #7824, #7828, #7829, #7830, #7831, #7873, #7900 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7725, #7810, #7884 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7797 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7705, #7735, #7749, #7771, #7774, #7795, #7812, #7844, #7845 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7747 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #7706, #7815 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7708 `TYPE <- (ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=7]` | #7837, #7847 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7728 `TYPE <- (LANES<=0.9, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #7779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7732 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #7737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7739 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=7) [RHS<=7]` | #7734, #7789, #7790, #7842, #7874, #7892 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7736, #7826, #7870 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7907 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #7740, #7743, #7744, #7783, #7814, #7865, #7871, #7901, #7902 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #7742 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #7819, #7843 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7750 `TYPE <- (CLEAR-G<=9, LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=7]` | #7758, #7780, #7788, #7801, #7841, #7858 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7754 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7759, #7820, #7836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7773, #7782 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7761, #7846, #7866 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7763 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=9) [RHS<=7]` | #7899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7768, #7863 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7769 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #7840 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7775, #7861, #7869 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7813 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #7850, #7889 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7833 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7893 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #7834, #7875 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7859 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7867 `TYPE <- (ID<=1, LENGTH<=40, REL-L<=9, SPAN<=5, T-OR-D<=9) [RHS<=7]` | #7905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7872 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #7885 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7910 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, MATERIAL<=4, RIVER<=9) [RHS<=6]` | #8061, #8212 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7928 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #7930, #7934, #7942, #7949, #7963, #7971, #7981, #7986, #8004, #8013, #8023, #8045, #8097, #8110, #8116, #8162, #8172, #8199 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8011 `TYPE <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=20) [RHS<=6]` | #7935, #8014, #8063, #8133, #8189, #8213 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #7943 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #8037, #8205 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7953 `TYPE <- (ERECTED<=0, ID<=2, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #7991, #8050, #8076, #8081, #8112, #8219 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7966 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=6, SPAN<=5, T-OR-D<=9) [RHS<=6]` | #8183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8091 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #7987, #7989, #8033, #8122, #8144, #8160, #8163, #8195, #8203 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #7995 `TYPE <- (ERECTED<=0, LANES<=0.9, REL-L<=0) [RHS<=6]` | #8143 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8027 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #8042 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8118 `TYPE <- (ID<=1, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=6]` | #8040, #8119 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8167 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #8128, #8174, #8202 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8230 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #8223, #8229, #8233, #8234, #8247, #8252, #8253, #8254, #8255, #8256, #8262, #8263, #8290, #8291, #8303, #8304, #8305, #8306, #8324, #8332 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #8267 `TYPE <- (LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #8224, #8259, #8264, #8282, #8283 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #8327 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8871 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #8347, #8363, #8369, #8370, #8372, #8373, #8442, #8487, #8503, #8533, #8534, #8583, #8628, #8634, #8643, #8707, #8708, #8746, #8788, #8789, #8822, #8839, #8842, #8916, #8951 | condizione ridondante × 25 |
| RHS=TYPE, soglia 0 | #8371 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=0]` | #8821 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8775 `TYPE <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=0]` | #8502 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8939 `TYPE <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=60, T-OR-D<=9) [RHS<=0]` | #8714 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5199 | `MATERIAL <- (LANES<=0.9) [RHS<=5]` | 322 |
| 5206 | `MATERIAL <- (SPAN<=9) [RHS<=5]` | 486 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 51.90%; il minimo è 51.90%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7132 regole riduce il termine quadratico di circa **1.6 volte** ((8961/7132)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6569 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_2/soglia_9/rfd_potate_bridges_70_2_soglia_9.csv`
