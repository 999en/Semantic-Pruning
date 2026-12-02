# Potatura semantica delle RFD — bridges_42_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_42_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6240 |
| RFD rimosse | 2721 |
| Riduzione | 30.4% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6240 |
| Cluster con più di una RFD | 440 |
| Cluster da una sola RFD | 5800 |
| RFD con donor set vuoto (non fuse) | 5621 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.06x |

## Lettura del risultato

La riduzione è 30.4% (2721 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 440 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6566 | `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | 3 | 17 | 0.0588 | 0.0000 | **rappresentante** |
| 6568 | `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=4) [RHS<=2]` | 3 | 16 | 0.1176 | 0.0588 | sbilanciata (somma distanze 0.1176 contro 0.0588) |
| 6699 | `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, RIVER<=9) [RHS<=2]` | 4 | 17 | 0.0588 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #6699 ha 4 attributi LHS contro 3 di #6566, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 18 regole; rappresentante scelta: #4819 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4819 | `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | 4 | 8 | 0.2000 | 0.0000 | **rappresentante** |
| 5027 | `T-OR-D <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 5 | 3.4000 | 0.2000 | sbilanciata (somma distanze 3.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4819 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5027 (3.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 8 | #1196 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1229 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1198 `LOCATION <- (ID<=1, LENGTH<=30, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #1200, #1202, #1205, #1206, #1210, #1215, #1216, #1217, #1218, #1227, #1228, #1231, #1233, #1234, #1242, #1243, #1248, #1251, #1253, #1256, #1258, #1259 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1204 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=9, TYPE<=6) [RHS<=8]` | #1213 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1219, #1220, #1221, #1238, #1245, #1247, #1254, #1255, #1257 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1264 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #1298, #1301, #1304, #1309, #1322, #1358, #1371, #1374, #1432, #1445, #1452, #1458 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1268 `LOCATION <- (ID<=1, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #1265, #1266, #1269, #1275, #1277, #1280, #1287, #1290, #1291, #1292, #1302, #1305, #1306, #1307, #1312, #1313, #1314, #1315, #1318, #1319, #1320, #1323, #1325, #1326, #1327, #1328, #1329, #1338, #1339, #1345, #1346, #1362, #1363, #1364, #1368, #1369, #1370, #1372, #1376, #1378, #1379, #1381, #1382, #1383, #1385, #1391, #1393, #1397, #1398, #1402, #1403, #1404, #1405, #1411, #1412, #1419, #1423, #1424, #1425, #1427, #1428, #1433, #1444, #1447, #1448, #1450, #1462, #1467, #1473, #1475 | condizione ridondante × 66; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #1281 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=30, REL-L<=0, TYPE<=6) [RHS<=7]` | #1270, #1286, #1303, #1367, #1416, #1449, #1465 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1276 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=7]` | #1321, #1357, #1365, #1413, #1420, #1456, #1457, #1469 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 7 | #1279 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1442 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1373, #1470 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #1634 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=9, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1485, #1531, #1566, #1588, #1651, #1675, #1712 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1765 `LOCATION <- (LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #1490, #1491, #1492, #1493, #1500, #1501, #1508, #1509, #1510, #1513, #1515, #1516, #1532, #1533, #1534, #1535, #1542, #1543, #1544, #1545, #1546, #1547, #1549, #1550, #1553, #1554, #1555, #1557, #1558, #1569, #1570, #1571, #1572, #1574, #1582, #1586, #1587, #1589, #1590, #1591, #1602, #1603, #1608, #1609, #1615, #1616, #1617, #1618, #1619, #1620, #1625, #1626, #1630, #1631, #1632, #1633, #1638, #1650, #1652, #1653, #1656, #1657, #1658, #1659, #1666, #1667, #1676, #1677, #1684, #1687, #1688, #1693, #1694, #1695, #1696, #1697, #1701, #1702, #1706, #1707, #1708, #1709, #1710, #1711, #1715, #1716, #1717, #1724, #1733, #1737, #1746, #1747, #1748, #1752, #1753, #1761, #1762 | condizione ridondante × 97 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1497 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1499 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #1681, #1689, #1764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1511 `LOCATION <- (CLEAR-G<=9, ERECTED<=8, LANES<=0.9, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=6]` | #1607, #1614, #1621, #1622, #1670, #1671, #1738, #1749 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 5 | #1829 `LOCATION <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=5]` | #1777, #1781, #1785, #1789, #1790, #1801, #1802, #1803, #1805, #1813, #1815, #1816, #1817, #1818, #1819, #1820, #1821, #1822, #1824, #1831, #1833, #1834, #1835, #1836, #1837, #1839, #1840, #1842, #1843, #1845, #1846, #1849, #1850, #1857, #1860, #1861, #1867, #1869, #1872, #1877, #1879, #1883, #1884, #1886, #1887, #1890, #1891, #1893, #1902, #1904, #1905, #1907, #1909, #1913, #1915, #1917, #1919, #1920, #1923, #1924, #1925, #1927 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #1788 `LOCATION <- (LENGTH<=10, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1794, #1814 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1914 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1827, #1881, #1918 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #1936 `LOCATION <- (CLEAR-G<=9, ERECTED<=8, LANES<=0.9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #1964, #1975, #2001, #2003, #2008, #2031 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 2 | #2247 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #2287 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2403, #2440, #2454, #2495, #2534 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #2404 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=9, SPAN<=9) [RHS<=7]` | #2410, #2426, #2475, #2476, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2531 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #2407, #2415, #2474, #2491 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2409 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #2450, #2451 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2429, #2462, #2505 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2464 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2427, #2492, #2520 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2428, #2486 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2442, #2456, #2465, #2496, #2517, #2525, #2526 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 7 | #2446 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2503, #2504, #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2481 `PURPOSE <- (CLEAR-G<=9, ERECTED<=1) [RHS<=7]` | #2463, #2539 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2470 `PURPOSE <- (ERECTED<=3, LOCATION<=9, REL-L<=0, RIVER<=9) [RHS<=7]` | #2487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2472 `PURPOSE <- (ERECTED<=9, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=7]` | #2498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2477 `PURPOSE <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=3) [RHS<=7]` | #2497 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2508 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #2479, #2480, #2502, #2522, #2541 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2532 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2987 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #2624, #2812, #2814, #2835, #2837, #2938 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2767, #2820, #2919, #3108 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2728 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=9) [RHS<=0]` | #2944, #2951 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2804 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #2763, #2817, #2957, #3091, #3123 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #2913 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3089 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #3229 `LENGTH <- (ERECTED<=4, LANES<=0.9, LOCATION<=1, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=20]` | #3217, #3258, #3272, #3284 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3313 `LENGTH <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #3302, #3317, #3330, #3331, #3332, #3338, #3352, #3368, #3384, #3385, #3402, #3406, #3413 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #3849 `LANES <- (ERECTED<=2, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #3430, #3558, #3942, #4005, #4104 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3523 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=2, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3432, #3867, #3870, #4098 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3834 `LANES <- (CLEAR-G<=9, ERECTED<=5, LOCATION<=1, PURPOSE<=6, REL-L<=1, SPAN<=9) [RHS<=0]` | #3433, #3434, #3723, #3724, #3775, #3805, #3835, #3869, #3875, #3894 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3678 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3443 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3554, #3642, #3666, #3752 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3476 `LANES <- (CLEAR-G<=9, ERECTED<=0, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #3444, #3495, #3576, #3596, #3641, #3697, #3728, #3788, #3842, #3874, #3897, #3899, #3903, #3916, #3928, #3953, #3960, #3999, #4018, #4047, #4071, #4113 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3615 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3445, #3446, #3463, #3464, #3496, #3498, #3522, #3538, #3544, #3545, #3597, #3600, #3646, #3657, #3675, #3720, #3721, #3725, #3755, #3774, #3776, #3777, #3779, #3780, #3781, #3782, #3787, #3832, #3833, #3876, #3900, #3930, #3933, #3938, #3941, #3945, #3946, #3947, #3948, #3956, #3959, #4000, #4001, #4002, #4030, #4035, #4037, #4038, #4079, #4081, #4105 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3448 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #3500, #3502, #3584, #3621, #3630, #3638, #3794, #3796, #3858, #3996, #4060, #4111 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3797 `LANES <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #3450, #3501, #3535, #3586, #3616, #3622, #3629, #3636, #3637, #3650, #3651, #3854, #3924, #4025, #4026 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=LANES, soglia 0 | #3520 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9, REL-L<=0, TYPE<=5) [RHS<=0]` | #3453, #3494, #3497, #3521, #3539, #3577, #3614, #3648, #3674, #3719, #3729, #3791, #3873, #3877, #3898, #3902, #3906, #3915, #3929, #3954, #3961, #4017, #4019, #4048, #4080, #4085, #4114 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #4073 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3475 `LANES <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #3455, #3459, #3460, #3483, #3492, #3503, #3509, #3510, #3511, #3514, #3526, #3531, #3532, #3542, #3556, #3559, #3562, #3570, #3598, #3602, #3611, #3619, #3625, #3626, #3627, #3659, #3661, #3662, #3670, #3702, #3713, #3716, #3717, #3747, #3768, #3772, #3785, #3790, #3813, #3816, #3827, #3836, #3837, #3839, #3841, #3843, #3846, #3848, #3855, #3857, #3860, #3861, #3883, #3888, #3889, #3912, #3919, #3920, #3943, #3967, #3968, #3973, #3974, #3985, #3986, #3987, #3993, #3997, #4007, #4028, #4051, #4058, #4061, #4062, #4063, #4072 | condizione ridondante × 74; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3473 `LANES <- (ERECTED<=3, LENGTH<=30, RIVER<=9) [RHS<=0]` | #3461, #3477, #3478, #3479, #3480, #3481, #3484, #3512, #3527, #3541, #3543, #3555, #3557, #3567, #3568, #3583, #3589, #3599, #3601, #3603, #3604, #3606, #3607, #3608, #3609, #3610, #3624, #3632, #3640, #3658, #3665, #3677, #3690, #3696, #3709, #3710, #3715, #3745, #3749, #3751, #3757, #3758, #3759, #3784, #3786, #3799, #3800, #3802, #3803, #3817, #3818, #3819, #3830, #3831, #3844, #3845, #3853, #3856, #3863, #3864, #3865, #3879, #3880, #3881, #3907, #3908, #3909, #3911, #3914, #3917, #3918, #3934, #3935, #3936, #3944, #3957, #3964, #3965, #3966, #3975, #3977, #3978, #3983, #4008, #4009, #4014, #4029, #4031, #4043, #4053, #4056, #4087, #4090, #4094, #4101, #4102, #4109 | condizione ridondante × 92; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3471 `LANES <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3491 `LANES <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #3485, #3486, #3493, #3653, #3654, #3669, #3688, #3689, #3691, #3693, #3694, #3695, #3699, #3708, #3760, #3767, #3820, #3821, #3822, #3824, #3825, #3862, #3922, #4032, #4054, #4055, #4057, #4065, #4066, #4067, #4068, #4110, #4117 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=LANES, soglia 0 | #3847 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #3513, #3561, #3671, #3714 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3524 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3579, #3628, #3722, #3726, #3754, #3958 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3569 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3536, #3578, #3868, #3891, #3939, #4049 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3537 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3850, #3892 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3546 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #3649, #3810, #3962, #3992 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3582 `LANES <- (LENGTH<=40, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3618, #3969, #3982, #3988, #4040, #4044, #4045, #4093 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4116 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #3587, #3687, #3771, #3801, #3808, #3811, #3812 | condizione ridondante × 7 |
| RHS=LANES, soglia 0 | #3623 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=9, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #3727, #3901, #3950, #3955, #4069 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3904 `LANES <- (CLEAR-G<=9, ERECTED<=9, LOCATION<=1, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3635, #3679, #3756, #3792, #3905, #3951, #3952, #4050, #4099, #4100, #4106 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3730, #3829, #3949, #4024, #4070, #4084 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3718 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #3890, #3998 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3823 `LANES <- (CLEAR-G<=9, ERECTED<=6, LENGTH<=90, LOCATION<=6, SPAN<=5) [RHS<=0]` | #3764, #4016 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #4039 `LANES <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #3783, #3871, #3893, #3963, #4082 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #3927 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3940 `LANES <- (CLEAR-G<=9, ERECTED<=0, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4152, #4207, #4260, #4280, #4283, #4304, #4313, #4327, #4350, #4365, #4415, #4441, #4462, #4474, #4502, #4503, #4504, #4505, #4523, #4524, #4529, #4562, #4586, #4588, #4635, #4636, #4637, #4638, #4641, #4642, #4651, #4696, #4697, #4701 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4363 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4123, #4148, #4155, #4157, #4158, #4176, #4188, #4210, #4249, #4250, #4271, #4277, #4294, #4321, #4332, #4337, #4347, #4381, #4407, #4422, #4446, #4514, #4555, #4557, #4591, #4592, #4598, #4653, #4656, #4690, #4692 | condizione ridondante × 26; sbilanciata × 5 |
| RHS=CLEAR-G, soglia 0 | #4124 `CLEAR-G <- (LENGTH<=0, LOCATION<=9, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4723 `CLEAR-G <- (ERECTED<=0, LENGTH<=30) [RHS<=0]` | #4125, #4129, #4137, #4143, #4190, #4279, #4317, #4345, #4353, #4366, #4377, #4452, #4497, #4564, #4663, #4665 | condizione ridondante × 16 |
| RHS=CLEAR-G, soglia 0 | #4126 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4146, #4175, #4295, #4334, #4346, #4406, #4509, #4513, #4590, #4657, #4719 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4127 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #4162, #4454, #4576 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4128 `CLEAR-G <- (LENGTH<=30, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4161, #4211, #4349, #4414, #4525 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4134 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4130, #4184, #4213, #4218, #4235, #4281, #4303, #4307, #4339, #4340, #4341, #4343, #4344, #4380, #4384, #4402, #4485, #4487, #4488, #4489, #4552, #4579, #4607, #4608, #4688, #4698, #4712, #4713, #4714, #4715 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=CLEAR-G, soglia 0 | #4305 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #4131, #4166, #4191, #4247, #4267, #4319, #4342, #4465, #4472, #4476, #4615, #4616 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4290 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4132, #4133, #4164, #4178, #4214, #4251, #4291, #4302, #4308, #4315, #4330, #4387, #4388, #4442, #4443, #4477, #4515, #4516, #4517, #4551, #4565, #4624, #4670 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4139 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #4173, #4174, #4268, #4316, #4338, #4400, #4675 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #4440 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=0]` | #4144, #4193, #4212, #4220, #4243, #4244, #4248, #4285, #4309, #4359, #4420, #4470, #4481, #4494, #4575, #4640, #4645, #4672, #4673, #4706 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4147, #4154, #4156, #4165, #4182, #4186, #4205, #4239, #4240, #4270, #4293, #4298, #4329, #4336, #4378, #4396, #4398, #4399, #4427, #4492, #4510, #4512, #4554, #4559, #4583, #4589, #4600, #4603, #4604, #4655, #4682 | condizione ridondante × 29; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4151, #4167, #4169, #4311, #4392, #4447, #4493, #4522, #4537 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4150 `CLEAR-G <- (ERECTED<=7, LENGTH<=40, RIVER<=9) [RHS<=0]` | #4168, #4196, #4221, #4222, #4245, #4300, #4301, #4310, #4355, #4356, #4370, #4372, #4439, #4460, #4461, #4478, #4518, #4519, #4520, #4521, #4538, #4669, #4671, #4674 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4401 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #4163, #4322 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4259 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=0]` | #4170, #4255, #4383, #4394, #4408, #4463, #4499, #4681 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4171 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4198 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4172, #4261, #4361, #4409, #4416, #4471, #4646, #4695 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4177, #4189, #4269, #4272, #4287, #4297, #4325, #4333, #4375, #4376, #4404, #4405, #4428, #4527, #4548, #4549, #4568, #4581, #4582, #4610, #4611 | condizione ridondante × 21 |
| RHS=CLEAR-G, soglia 0 | #4273 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=9) [RHS<=0]` | #4179, #4328, #4403, #4445, #4566, #4631 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4547 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, T-OR-D<=9) [RHS<=0]` | #4180, #4203, #4227, #4265, #4391, #4567, #4632 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4475 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #4185, #4192, #4382, #4710 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4187 `CLEAR-G <- (LANES<=0.9, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #4411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4284 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4194, #4335, #4417, #4558, #4561, #4700 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4206, #4266, #4374, #4464, #4541, #4580, #4594, #4597 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4569 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #4199, #4226, #4444, #4614, #4622 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4451 `CLEAR-G <- (LENGTH<=0, LOCATION<=9, MATERIAL<=2) [RHS<=0]` | #4200, #4570, #4628, #4666, #4718 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4201 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #4289, #4556, #4572 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4202, #4209, #4263, #4395, #4397, #4680, #4683 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #4362 `CLEAR-G <- (LENGTH<=30, LOCATION<=9, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #4208, #4473, #4501, #4511, #4530, #4722 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4367 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #4219, #4232, #4241, #4242, #4246, #4292, #4331, #4348, #4368, #4410, #4429, #4432, #4458, #4507, #4571, #4585, #4629, #4639, #4647, #4678 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4369 `CLEAR-G <- (ERECTED<=7, LENGTH<=10, LOCATION<=9) [RHS<=0]` | #4223, #4357, #4491 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4667 `CLEAR-G <- (ID<=1, LENGTH<=70, REL-L<=0, TYPE<=3) [RHS<=0]` | #4233, #4234, #4314, #4426, #4455, #4702 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4358 `CLEAR-G <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4238, #4418, #4526, #4602 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4264, #4320, #4578, #4605, #4609, #4654 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4360 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4286, #4542 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4296 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=9, TYPE<=4) [RHS<=0]` | #4425, #4544, #4599 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4352 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, LOCATION<=9, MATERIAL<=2) [RHS<=0]` | #4299, #4679 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4385 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4318 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4532 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4323, #4326, #4536, #4677 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4371 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=7) [RHS<=0]` | #4354, #4459, #4540, #4574 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4364 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4658 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4389 `CLEAR-G <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4716 `CLEAR-G <- (LANES<=0.9, LENGTH<=30, LOCATION<=1, TYPE<=7) [RHS<=0]` | #4421, #4508 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4431 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, REL-L<=0, TYPE<=7) [RHS<=0]` | #4423, #4436, #4468, #4563, #4691 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4430 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #4424, #4433, #4434, #4435, #4528, #4545, #4553, #4619, #4626, #4627, #4661, #4693 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4438 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, TYPE<=5) [RHS<=0]` | #4496, #4550, #4720 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4453, #4456, #4534, #4577, #4613, #4664, #4717 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4467 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #4617, #4707 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4480 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, RIVER<=9, SPAN<=5) [RHS<=0]` | #4500, #4539, #4618 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4531 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4535, #4584, #4630 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4621 `CLEAR-G <- (LENGTH<=50, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #4543, #4546 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4593 `CLEAR-G <- (ERECTED<=3, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #4633, #4634, #4668, #4689, #4694 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4595 `CLEAR-G <- (ERECTED<=9, LENGTH<=70, RIVER<=1, TYPE<=5) [RHS<=0]` | #4596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4644 `CLEAR-G <- (LENGTH<=50, REL-L<=1, RIVER<=9, SPAN<=3, TYPE<=5) [RHS<=0]` | #4650, #4652 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4762, #4765, #4768, #4816, #4833, #4902, #4943, #4949, #4983, #5010, #5081, #5120, #5148, #5161, #5194 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5179 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #4730, #4894, #5189, #5190 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #5164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4735 `T-OR-D <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=0]` | #4753, #4807, #4812, #4837, #4871, #4891, #4930, #5043 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #4736 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5092, #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #4897, #5051, #5113 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4903, #4993 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4740 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #4760, #4776, #4796, #4896, #4942, #5022, #5099, #5146, #5162 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4742, #4743, #4757, #4849, #4992, #5172 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4744 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=0]` | #4951, #5108 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4829 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4747, #4831, #4961, #5080, #5086 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4748 `T-OR-D <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=0]` | #4763, #4808, #4813, #4838, #4883, #4905, #4925, #4932, #5124 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4936 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=9, REL-L<=1) [RHS<=0]` | #4756, #4840, #5040 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4764 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #4841, #4865, #4923, #4955, #4994, #5017, #5019, #5046, #5047 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4766 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #4780, #4882, #4934, #5156 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5082 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4767, #4783, #4806, #4893 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #5052 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #4772, #4826, #5157 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4773 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4819 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4774, #4844, #4878, #4879, #4880, #4916, #4931, #4948, #4973, #4984, #5016, #5027, #5071, #5091, #5097, #5111, #5196 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #5188 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4775, #4791, #4842, #4843, #4846, #4917, #4944, #5035, #5098 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #5109 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #4779, #4958, #4963 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4790 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #4803, #4804, #4805, #4907, #5004, #5074, #5178 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4966 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #4792, #4793, #4811, #4814, #4827, #4828, #4830, #4860, #4890, #4920, #4968, #5024, #5025, #5056, #5078, #5079, #5087, #5168 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4809, #4950 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5123 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=40, RIVER<=9) [RHS<=0]` | #4810 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4909 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, REL-L<=0) [RHS<=0]` | #4824, #4910, #5006 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4845 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #4847, #4913, #5021, #5147, #5158 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #5012 `T-OR-D <- (ERECTED<=7, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=0]` | #4848, #4889, #4915, #4924, #4991, #5013, #5028, #5034, #5059, #5153, #5155, #5170, #5191 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4850 `T-OR-D <- (LENGTH<=40, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4866, #4868, #4870, #4933, #5001, #5033, #5053, #5075, #5167, #5175 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #4964 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=40, LOCATION<=9) [RHS<=0]` | #4851 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #4852, #5063, #5064, #5077, #5165, #5166 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4853 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4957, #5182 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4911 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4861 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5184 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, TYPE<=4) [RHS<=0]` | #4863, #4912, #4952, #5110, #5185 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5002 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #4869 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4881 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #5163 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4886 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #5009, #5088, #5103 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #5083 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=6) [RHS<=0]` | #4892 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #5000, #5135 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5128 `T-OR-D <- (ERECTED<=7, LENGTH<=50, REL-L<=1) [RHS<=0]` | #4937, #5055, #5173 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4938 `T-OR-D <- (LANES<=0.9, LENGTH<=80, LOCATION<=9, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #5176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | #4959, #5104, #5186 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5126 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #5003, #5177 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5011 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=0]` | #5020, #5114 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5068 `T-OR-D <- (LANES<=0.9, LENGTH<=90, REL-L<=1, TYPE<=4) [RHS<=0]` | #5026, #5045, #5069 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5127 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #5029, #5054, #5134, #5171, #5174 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #5193 `T-OR-D <- (ERECTED<=9, LENGTH<=10) [RHS<=0]` | #5042 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5057 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, REL-L<=1) [RHS<=0]` | #5119, #5195 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5200 `MATERIAL <- (ERECTED<=6, LOCATION<=9) [RHS<=5]` | #5218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5219 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=9, SPAN<=5) [RHS<=3]` | #5469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5220, #5297, #5315, #5348, #5418, #5476 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5350, #5351, #5369, #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5339 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5256 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=7, TYPE<=6) [RHS<=3]` | #5225, #5241, #5248, #5257, #5264, #5265, #5268, #5269, #5270, #5271, #5272, #5277, #5292, #5338, #5341, #5366, #5376, #5438 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #5227 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5245 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5402 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5230, #5462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5316 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #5231, #5274, #5459 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5323 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=7, REL-L<=0) [RHS<=3]` | #5232, #5283, #5318 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5234 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #5281, #5293, #5319, #5384, #5405, #5406, #5466 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5458 `MATERIAL <- (LENGTH<=90, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #5235, #5346, #5373, #5374, #5380, #5411, #5444 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #5317 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, REL-L<=9, SPAN<=3) [RHS<=3]` | #5237, #5365, #5377 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5239 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #5345, #5427, #5431 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5242, #5314 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5275 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, REL-L<=0, RIVER<=9) [RHS<=3]` | #5244, #5331, #5383, #5463 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5465 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=9, SPAN<=3) [RHS<=3]` | #5246, #5313, #5330, #5398, #5407, #5412, #5468 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5303 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5249, #5253, #5352, #5368, #5399, #5450 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5387 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5250, #5251, #5262, #5310, #5329, #5364, #5416, #5453, #5454 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=MATERIAL, soglia 3 | #5307 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5254, #5255, #5298, #5325, #5332, #5414 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5291 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, REL-L<=1, TYPE<=7) [RHS<=3]` | #5259, #5328, #5347, #5382 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5417 `MATERIAL <- (ERECTED<=6, LENGTH<=50, REL-L<=0) [RHS<=3]` | #5260, #5294, #5295, #5342, #5419, #5434 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5263 `MATERIAL <- (CLEAR-G<=9, ID<=2, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #5371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5266 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5287 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5305 `MATERIAL <- (LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=3]` | #5280 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5284, #5324, #5353, #5400 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5362 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #5286, #5308, #5361, #5389, #5460 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5289 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #5309, #5372, #5401 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5440 `MATERIAL <- (CLEAR-G<=9, LENGTH<=50, PURPOSE<=6, REL-L<=9, SPAN<=3) [RHS<=3]` | #5296, #5388 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #5426 `MATERIAL <- (LENGTH<=40, LOCATION<=9, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #5299 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5425 `MATERIAL <- (LENGTH<=50, LOCATION<=7, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #5300, #5430 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5302 `MATERIAL <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, LOCATION<=6) [RHS<=3]` | #5355, #5442 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5304 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5375, #5385, #5413 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5311 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #5378, #5379 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5356, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5336 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5320, #5343, #5456 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5321 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5446 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5326 `MATERIAL <- (ERECTED<=2, ID<=2, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5424 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5344 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5410 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5354 `MATERIAL <- (LANES<=0.9, LOCATION<=2, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=3) [RHS<=3]` | #5437 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5359 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=3]` | #5443, #5474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5360 `MATERIAL <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, REL-L<=9, TYPE<=7) [RHS<=3]` | #5363, #5390, #5441 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5367 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=9) [RHS<=3]` | #5428, #5452 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5448 `MATERIAL <- (CLEAR-G<=9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #5370 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5408 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #5381 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5467 `MATERIAL <- (ID<=1, LENGTH<=70, LOCATION<=7, SPAN<=5) [RHS<=3]` | #5394, #5395, #5397 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5439 `MATERIAL <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, T-OR-D<=9, TYPE<=7) [RHS<=3]` | #5435 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5482 `MATERIAL <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #5507, #5576, #5635, #5677, #5706, #5729, #5730, #5742, #5842, #5848, #5869, #5920, #5922 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5498, #5533, #5695, #5724, #5791, #5955 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5488 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #5484, #5493, #5496, #5503, #5519, #5555, #5556, #5574, #5575, #5584, #5589, #5605, #5610, #5611, #5615, #5624, #5625, #5629, #5633, #5634, #5646, #5647, #5674, #5676, #5697, #5698, #5718, #5721, #5722, #5735, #5747, #5757, #5761, #5762, #5763, #5764, #5773, #5783, #5808, #5813, #5816, #5829, #5835, #5844, #5846, #5870, #5888, #5889, #5891, #5916, #5964, #5986, #6008 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #5486 `MATERIAL <- (LENGTH<=90, LOCATION<=0, TYPE<=4) [RHS<=0]` | #5543, #5590, #5597, #5628, #5769, #5782, #5784, #5843, #5950, #5951, #6018, #6026 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5487 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #5587, #5780 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5949 `MATERIAL <- (ID<=1, LENGTH<=80, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5489, #5544, #5896, #5931 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5811 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #5490, #5491, #5807, #6010 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5497 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=9) [RHS<=0]` | #5494, #5523, #5542, #5546, #5548, #5550, #5551, #5552, #5559, #5561, #5564, #5566, #5588, #5599, #5616, #5643, #5691, #5733, #5759, #5814, #5823, #5867, #5868, #5876, #5915, #5954, #5956, #5984, #5996, #6014 | condizione ridondante × 30 |
| RHS=MATERIAL, soglia 0 | #5632 `MATERIAL <- (LENGTH<=20, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #5495, #5499, #5531, #5637, #5714, #5760, #5767, #5774, #5778, #5921 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5720 `MATERIAL <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=0]` | #5500, #5512, #5517, #5567, #5578, #5598, #5702, #5707, #5710, #5725, #5736, #5752, #5754, #5756, #5777, #5817, #5839, #5971, #5998 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5501 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #5866, #6035 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5894 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #5502, #5539, #5745, #5849, #5885, #5886, #5985, #6011 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5530 `MATERIAL <- (ERECTED<=9, ID<=1, LENGTH<=90, LOCATION<=9, TYPE<=5) [RHS<=0]` | #5508, #5577, #5582, #5693, #5947, #5948 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5904 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=0]` | #5509, #5510, #5660, #5797, #6019 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5511 `MATERIAL <- (LENGTH<=20, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #5571, #5753, #6016 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5513 `MATERIAL <- (ERECTED<=6, LENGTH<=90, LOCATION<=9, PURPOSE<=6, REL-L<=9) [RHS<=0]` | #5581, #5737, #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5565 `MATERIAL <- (ERECTED<=7, LENGTH<=40, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5514, #5586, #5594, #5602, #5603, #5604, #5684, #5803, #5831, #5832, #5919, #5952, #5953, #5983, #5988, #6002, #6015, #6029, #6030, #6031 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=MATERIAL, soglia 0 | #5650 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=90, REL-L<=1) [RHS<=0]` | #5515, #5708, #5709, #5825 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5699 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, PURPOSE<=6) [RHS<=0]` | #5516, #5529, #5738, #5841, #6034 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5719 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #5520, #5675, #5818, #6000 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5991 `MATERIAL <- (ID<=1, LENGTH<=90, REL-L<=0, TYPE<=3) [RHS<=0]` | #5521, #5524, #5591, #5623, #5681, #5741, #5743, #5820, #5828 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #5668 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, REL-L<=9, TYPE<=4) [RHS<=0]` | #5522, #5608, #5613, #5641, #5864 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5617 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5525, #5557, #5606, #5645, #5648, #5657, #5661, #5690, #5692, #5700, #5715, #5732, #5793, #5800, #5801, #5853, #5857, #5874, #5875, #5913, #5914, #5923, #5940, #5994, #6003, #6005, #6006, #6020, #6021 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #5528 `MATERIAL <- (ID<=1, LENGTH<=30, SPAN<=5, TYPE<=3) [RHS<=0]` | #5685, #5704, #5705, #5939, #6025 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5532 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=80, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #6007 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5534 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5535, #5659, #5794, #5965, #5976 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5536 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5537 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=90, SPAN<=5, TYPE<=3) [RHS<=0]` | #5749, #5768, #5827, #5899 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5547 `MATERIAL <- (ERECTED<=1, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5781 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5788 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=7) [RHS<=0]` | #5549, #5563, #5585, #5592, #5593, #5683, #5739, #5790, #5809, #5838, #5932, #5970, #5972, #5989, #6001 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5553 `MATERIAL <- (ERECTED<=5, LENGTH<=30, PURPOSE<=7, TYPE<=7) [RHS<=0]` | #5568, #5682, #5840 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5656 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=6, PURPOSE<=7, REL-L<=1, SPAN<=3) [RHS<=0]` | #5554, #5655, #5658, #5877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #5558 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #5580, #5600, #5775, #5979 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5960 `MATERIAL <- (LENGTH<=50, LOCATION<=9, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5562, #5765, #5795, #5967, #5977 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5651 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=90, REL-L<=9) [RHS<=0]` | #5583, #5680, #5740, #5744, #5845, #5893, #5987, #6027 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595, #5727, #5887 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5851 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5601, #5815, #5871, #5999 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5670 `MATERIAL <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | #5607, #5639, #5640, #5711, #5881, #5882, #6033 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5612 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9, TYPE<=5) [RHS<=0]` | #5731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5618 `MATERIAL <- (LENGTH<=70, LOCATION<=1, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5766, #5942 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5653, #5826, #5890, #5898, #5957 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5621 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5663 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5622 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=1, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5662 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5631 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #5626, #5758, #5779 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5995 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5627, #5689 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5798, #5799, #5802, #5862, #5863 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5672 `MATERIAL <- (LANES<=0.9, LENGTH<=20, REL-L<=0, RIVER<=9) [RHS<=0]` | #5644, #5804 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5649 `MATERIAL <- (ERECTED<=5, LENGTH<=90, LOCATION<=9, RIVER<=9, SPAN<=5) [RHS<=0]` | #5925, #6004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5654 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #5666, #5716, #5728, #5833, #5854, #5900, #5911 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #5667 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=5) [RHS<=0]` | #5717, #5855, #5883, #5912 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5671 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, REL-L<=1, TYPE<=5) [RHS<=0]` | #5880 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5673 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=0]` | #5694, #5902, #5924, #5993 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5678 `MATERIAL <- (LANES<=0.9, LENGTH<=90, REL-L<=9, SPAN<=5, TYPE<=3) [RHS<=0]` | #5856 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5688 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5879, #5928 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6024 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #5701, #5961, #5962, #5963, #5968 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5959 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=1, SPAN<=5) [RHS<=0]` | #5712 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5746 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5785 `MATERIAL <- (LENGTH<=90, LOCATION<=1, REL-L<=9, TYPE<=4) [RHS<=0]` | #5978 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #6039 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #5789, #5792, #5910 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5992 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=90, PURPOSE<=6) [RHS<=0]` | #5810, #5873, #5980 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5973 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5819 `MATERIAL <- (ERECTED<=6, ID<=1, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5982 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5821 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=7, REL-L<=1, TYPE<=7) [RHS<=0]` | #5930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5897 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=80, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=0]` | #5859, #5933 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5946 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #5969 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5997, #6022 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6040 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6041, #6044, #6088, #6095, #6120, #6133, #6217 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6043 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6081, #6129, #6157 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6139 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6047, #6053, #6055, #6084, #6130, #6141, #6147, #6159, #6170 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6048 `SPAN <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=5, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6077, #6132, #6161, #6171, #6186, #6189 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6049 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=6]` | #6056, #6096, #6104, #6207 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6203 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6057, #6065, #6073, #6085, #6086, #6101, #6116, #6128, #6166, #6179, #6182, #6187, #6188, #6194, #6195, #6208, #6209, #6213, #6223 | condizione ridondante × 19 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6078 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6059, #6110, #6152, #6165 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6060 `SPAN <- (ERECTED<=9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #6075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6061, #6185, #6214 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6064 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=5, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6193, #6196 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6070 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6072 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=7, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6117, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6087, #6215 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6089 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6162 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6105 `SPAN <- (ERECTED<=3, LOCATION<=3, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6144, #6176 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6114 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6106, #6180, #6204 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6113 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=4, T-OR-D<=9) [RHS<=6]` | #6107, #6181, #6202 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6112 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6127 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6156 `SPAN <- (ERECTED<=0, LOCATION<=9, TYPE<=5) [RHS<=6]` | #6175 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6238 `SPAN <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4, REL-L<=9) [RHS<=0]` | #6244, #6262, #6275, #6278, #6314, #6325, #6333, #6400, #6475, #6478, #6492, #6519, #6545, #6546 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6243 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=9, TYPE<=6) [RHS<=0]` | #6287, #6362, #6469, #6474, #6477 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6283 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=8) [RHS<=0]` | #6249, #6326, #6373, #6420, #6433, #6442, #6443, #6444, #6462, #6470, #6488, #6499, #6502, #6547 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6252 `SPAN <- (ERECTED<=1, ID<=1, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=9, RIVER<=1) [RHS<=0]` | #6267, #6268, #6279, #6365, #6388, #6495 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6387, #6458, #6517 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6636, #6721, #6722, #6751, #6759, #6768, #6769, #6787 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6556, #6582, #6664, #6745 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6602 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=2]` | #6557, #6619, #6691 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6564 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=9) [RHS<=2]` | #6558, #6645, #6694, #6728, #6770, #6779, #6804, #6810 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6652 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6559, #6608, #6660, #6661, #6738, #6809 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6560 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=7) [RHS<=2]` | #6657, #6748 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6561, #6613, #6643, #6658 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6563 `REL-L <- (LENGTH<=40, LOCATION<=9, TYPE<=4) [RHS<=2]` | #6578, #6598, #6610, #6637, #6650, #6673, #6686, #6764, #6794, #6812 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6565 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6624, #6739 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6571, #6676, #6677, #6679, #6707, #6708, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6765 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6573, #6623, #6626, #6685, #6761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6575, #6577, #6599, #6600, #6622, #6648, #6649, #6659, #6662, #6663, #6674, #6690, #6702, #6744 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6579, #6580, #6629, #6667, #6688, #6700, #6734, #6780, #6781, #6811 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6581, #6642, #6669, #6696, #6718, #6725, #6726, #6735, #6746, #6785, #6789, #6790, #6791, #6792 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #6693 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #6584 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6585, #6668, #6737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6605 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6586, #6587, #6627, #6703, #6783 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6731 `REL-L <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #6590, #6687, #6729, #6747 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6591 `REL-L <- (ERECTED<=9, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #6592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6597, #6625, #6798 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6612, #6644, #6760 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6620 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6621 `REL-L <- (LENGTH<=90, LOCATION<=0) [RHS<=2]` | #6704, #6793 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6630 `REL-L <- (ERECTED<=9, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #6706 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6633, #6634, #6635 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647, #6771, #6806 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6670 `REL-L <- (ERECTED<=9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6675 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6732, #6799 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6705 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6714, #6807 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6715 `REL-L <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5, TYPE<=5) [RHS<=2]` | #6773 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6823 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #6815, #6816, #6825, #6826, #6848, #6851, #6878, #6879, #6881, #6900, #6901, #6925, #6929, #6947, #6948, #6982, #7020, #7027, #7041, #7042, #7118, #7122, #7123, #7124, #7137, #7138 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6818 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6927, #7067 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6861 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6821, #6857, #6858, #6863, #6864, #6917, #6918, #6919, #6920, #6941, #6942, #6944, #6956, #6997, #6998, #7022, #7023, #7025, #7044, #7045, #7061, #7062, #7076, #7078, #7128, #7129 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6824 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=1]` | #6841, #6880, #6930, #7028, #7127 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6868 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=1]` | #6829, #6850, #6875, #6876, #6904, #6905, #6936, #6960, #6978, #7021, #7030, #7107, #7109 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6999 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #6831, #6902, #7125, #7126 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6867 `REL-L <- (ERECTED<=0, ID<=2, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6838, #6877, #7057 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6903 `REL-L <- (LENGTH<=10, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6979 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6913 `REL-L <- (ERECTED<=0, ID<=2, SPAN<=5, TYPE<=4) [RHS<=1]` | #7091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6963 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #6946, #7063 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7136 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #6961, #7016, #7029, #7031, #7108 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6992 `REL-L <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7089 `REL-L <- (ERECTED<=9, LOCATION<=1, TYPE<=4) [RHS<=1]` | #7053, #7054, #7086, #7116 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #7151 `REL-L <- (LENGTH<=90, LOCATION<=0, TYPE<=4) [RHS<=0]` | #7141, #7142, #7148, #7152, #7153, #7199, #7200, #7233, #7234, #7235, #7297, #7325, #7337, #7338, #7450, #7451, #7467, #7611, #7678 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7663 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #7147, #7149, #7154, #7174, #7193, #7209, #7228, #7262, #7274, #7276, #7283, #7299, #7307, #7331, #7361, #7363, #7381, #7407, #7409, #7421, #7437, #7447, #7463, #7482, #7484, #7537, #7614, #7637, #7672 | condizione ridondante × 29 |
| RHS=REL-L, soglia 0 | #7279 `REL-L <- (LENGTH<=0, LOCATION<=9, SPAN<=3, TYPE<=5) [RHS<=0]` | #7150, #7171, #7196, #7222, #7261, #7330, #7376, #7415, #7426, #7524, #7622 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7359 `REL-L <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #7163, #7187, #7201, #7224, #7229, #7263, #7275, #7282, #7284, #7306, #7308, #7362, #7379, #7382, #7408, #7420, #7436, #7438, #7462, #7465, #7483, #7485, #7589, #7615, #7662, #7671 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7272 `REL-L <- (LENGTH<=10, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #7170, #7175, #7197, #7260, #7270, #7278, #7280, #7281, #7285, #7339, #7406, #7410, #7411, #7412, #7413, #7427, #7445, #7459, #7468, #7497, #7507, #7508, #7509, #7535, #7538, #7556, #7620, #7621, #7656 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7194 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #7457, #7458, #7612 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7567 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #7226, #7227, #7312, #7313, #7568 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7296 `REL-L <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #7271, #7311, #7314, #7566 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #7273 `REL-L <- (LENGTH<=20, LOCATION<=2, SPAN<=5, TYPE<=4) [RHS<=0]` | #7277, #7383, #7405, #7496, #7536, #7548, #7673 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7549 `REL-L <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #7287 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7354 `REL-L <- (ERECTED<=9, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #7327, #7341, #7342, #7355, #7356, #7518, #7519, #7521 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7652 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #7372, #7573, #7608 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #7586 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #7377 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7380 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #7557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7676 `REL-L <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7446, #7539, #7540, #7569, #7572, #7574, #7575, #7576, #7590, #7607, #7609, #7610, #7677 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7505 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=3, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7666 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7688 `TYPE <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7696 `TYPE <- (ERECTED<=9, ID<=1, RIVER<=9) [RHS<=8]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7851 `TYPE <- (ERECTED<=4, LENGTH<=90, REL-L<=0) [RHS<=7]` | #7700, #7719, #7730, #7731, #7743, #7752, #7783, #7814, #7871, #7886, #7901 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7703 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7717 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #7723 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7724, #7898 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7726 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #7745, #7822, #7831, #7834, #7875 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7732, #7737, #7864 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7742 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #7905 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7815 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7751 `TYPE <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #7766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7754 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7798 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7756, #7799 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7762 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=1) [RHS<=7]` | #7833, #7899 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7765 `TYPE <- (ERECTED<=9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7855, #7885, #7903 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7810 `TYPE <- (LENGTH<=90, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #7768, #7817, #7828, #7829, #7868, #7869 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7772 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=7]` | #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7818, #7863 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7777 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7778, #7830, #7862, #7870, #7896 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7786 `TYPE <- (CLEAR-G<=9, LENGTH<=90, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7824 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #7873 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8202 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7911 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7975 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #7916, #7931, #8039, #8122, #8159, #8201, #8203 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #7917, #7920, #7927, #8066, #8073, #8098, #8100, #8151, #8152, #8206, #8207 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7995 `TYPE <- (ERECTED<=0, LANES<=0.9, REL-L<=0) [RHS<=6]` | #7953, #8010, #8076, #8081, #8125, #8143 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8027 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #7969, #7971, #7979, #8004, #8023, #8116, #8219 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8037 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=1, RIVER<=1) [RHS<=6]` | #8070 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8224 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8275 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8317 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=5, REL-L<=1) [RHS<=5]` | #8251, #8295 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8271 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=5]` | #8294, #8307, #8311 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #8284 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=9) [RHS<=5]` | #8316 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8560 `TYPE <- (CLEAR-G<=9, ID<=2, LANES<=0.9, LENGTH<=70, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8480 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8498 `TYPE <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #8875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8546 `TYPE <- (ID<=2, LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #8740 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5199 | `MATERIAL <- (LANES<=0.9) [RHS<=5]` | 205 |
| 5202 | `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | 651 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 49.49%; il minimo è 49.49%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6240 regole riduce il termine quadratico di circa **2.1 volte** ((8961/6240)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5621 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_2/soglia_9/rfd_potate_bridges_42_2_soglia_9.csv`
