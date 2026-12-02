# Potatura semantica delle RFD — bridges_56_1, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_56_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 3753 |
| RFD rimosse | 1628 |
| Riduzione | 30.3% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 3753 |
| Cluster con più di una RFD | 210 |
| Cluster da una sola RFD | 3543 |
| RFD con donor set vuoto (non fuse) | 3424 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.06x |

## Lettura del risultato

La riduzione è 30.3% (1628 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 210 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 2 regole; rappresentante scelta: #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3730 | `SPAN <- (ID<=3, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | 4 | 13 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3844 | `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | 3 | 13 | 0.0000 | 0.0000 | **rappresentante** |

La regola #3730 ha 4 attributi LHS contro 3 di #3844, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 16 regole; rappresentante scelta: #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2469 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | 4 | 5 | 2.4000 | 0.2000 | sbilanciata (somma distanze 2.4000 contro 0.8000) |
| 2639 | `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | 4 | 5 | 0.8000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #2639 ha la somma di distanze minima (0.8000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #2469 (2.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #754 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #747, #755, #761, #766, #767, #768, #791, #793, #801, #802, #817, #823, #850, #866, #869, #870, #889, #898, #903, #909, #910, #922, #923, #933 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #748, #749, #758, #762, #763, #764, #770, #771, #772, #773, #774, #776, #777, #778, #780, #781, #782, #783, #784, #785, #787, #788, #789, #790, #792, #796, #797, #798, #799, #804, #805, #808, #809, #810, #819, #820, #821, #824, #827, #829, #830, #831, #832, #833, #838, #842, #843, #845, #846, #848, #852, #860, #861, #862, #863, #864, #865, #868, #871, #872, #874, #875, #877, #878, #881, #882, #883, #884, #885, #886, #891, #892, #893, #896, #897, #899, #900, #905, #914, #915, #916, #917, #918, #924, #925, #926 | condizione ridondante × 81; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #876 `LOCATION <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #759, #855, #906 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #894 `LOCATION <- (ERECTED<=3, LANES<=0.6, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #929 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #936 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #953, #955, #974, #979, #990, #997, #1039 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #976 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=6, TYPE<=6) [RHS<=5]` | #942, #956, #960, #964, #965, #978, #989, #998, #1014, #1019, #1023, #1028, #1046, #1047, #1048, #1061, #1066, #1068 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #1026 `LOCATION <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #945, #947, #961, #967, #970, #977, #999, #1029, #1035, #1057, #1074, #1075, #1076 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 5 | #951 `LOCATION <- (LANES<=0.6, LENGTH<=10, RIVER<=6) [RHS<=5]` | #959, #963, #966, #968, #992, #993, #1000, #1002, #1012, #1013, #1016, #1022, #1033, #1044, #1049, #1050, #1051, #1082, #1083, #1084 | condizione ridondante × 20 |
| RHS=LOCATION, soglia 5 | #1045 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #1005, #1040, #1041, #1042 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 5 | #1053 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=10, RIVER<=6) [RHS<=5]` | #1073 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1106 `LOCATION <- (ID<=1, LANES<=0.6, LENGTH<=60, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1086, #1096, #1097, #1107, #1108, #1109, #1117, #1119, #1130 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #1090 `LOCATION <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=4]` | #1087, #1088, #1089, #1092, #1093, #1095, #1098, #1103, #1104, #1105, #1113, #1114, #1115, #1116, #1123, #1124, #1125, #1131, #1132, #1134 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1153 `LOCATION <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #1135, #1142, #1144, #1157, #1161, #1171, #1172, #1181, #1184, #1185, #1190, #1193, #1194 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 3 | #1148 `LOCATION <- (ERECTED<=3, LENGTH<=20, RIVER<=6) [RHS<=3]` | #1137, #1139, #1145, #1146, #1156, #1165, #1170, #1177, #1178, #1183, #1186, #1192, #1196, #1206, #1208, #1210, #1212, #1216 | condizione ridondante × 18 |
| RHS=LOCATION, soglia 3 | #1189 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #1164, #1175, #1203, #1214 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 2 | #1285 `LOCATION <- (ERECTED<=3, LENGTH<=20, REL-L<=0) [RHS<=2]` | #1222, #1223, #1224, #1227, #1231, #1232, #1236, #1239, #1240, #1243, #1245, #1248, #1254, #1255, #1256, #1257, #1258, #1261, #1262, #1267, #1271, #1272, #1273, #1275, #1276, #1279, #1284, #1286, #1287, #1288, #1290, #1298, #1300, #1302, #1303, #1306, #1309 | condizione ridondante × 37 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1391, #1408 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #1394 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=6) [RHS<=6]` | #1382, #1386, #1392, #1395, #1396, #1397, #1401, #1402, #1403, #1407, #1409, #1411 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #1393 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1383, #1384, #1388, #1389, #1390, #1404 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1415, #1417, #1421, #1424, #1427, #1433 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1414 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1420, #1425, #1431, #1441 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1423 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1426, #1430, #1434, #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1460 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #1445, #1479 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1456 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1447, #1449, #1452, #1466, #1467, #1473, #1480, #1484, #1487, #1488, #1514, #1519, #1526, #1528, #1538, #1549, #1552, #1556, #1576, #1580, #1594, #1595, #1601, #1609, #1611, #1613, #1614, #1635, #1641, #1652, #1655, #1666, #1671, #1696, #1709, #1719, #1730, #1733, #1746, #1761, #1776, #1803, #1809, #1812, #1818, #1819, #1833 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1505, #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1551 `PURPOSE <- (ERECTED<=0, LANES<=0.6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1468, #1485, #1513, #1529, #1547, #1554, #1557, #1578, #1592, #1600, #1608, #1626, #1629, #1630, #1638, #1651, #1654, #1665, #1676, #1703, #1711, #1712, #1741, #1774, #1783, #1800, #1817, #1830, #1841 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1682 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1470, #1506, #1541, #1542, #1550, #1559, #1596, #1597, #1669, #1732, #1753, #1767, #1773, #1792, #1799, #1810, #1815, #1821 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1472 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1475, #1486, #1494, #1499, #1509, #1516, #1637, #1662, #1672, #1689, #1716, #1760, #1829, #1840 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1474 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1477, #1492, #1497, #1504, #1510, #1545, #1636, #1657, #1673, #1707, #1731, #1759, #1828, #1839 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1527 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=6) [RHS<=0]` | #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1639, #1659, #1660, #1764, #1797, #1798, #1831 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #1642 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1691, #1754, #1769, #1796 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2341 `LANES <- (CLEAR-G<=6, ERECTED<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #2026, #2027, #2186, #2193, #2211, #2221, #2222, #2240, #2241, #2244, #2253, #2254, #2289, #2361 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2035 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #2065, #2084, #2125, #2170, #2180, #2233, #2329, #2331, #2364, #2386 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2066, #2131, #2291, #2367 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2383 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #2058, #2122, #2223, #2332 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2255 `LANES <- (CLEAR-G<=6, ERECTED<=1, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #2062, #2256, #2390 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2135 `LANES <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #2086 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2296 `LANES <- (LENGTH<=0, LOCATION<=6, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #2123 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2263 `LANES <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, SPAN<=3, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #2264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2297 `LANES <- (LENGTH<=0, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #2303 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2320 `LANES <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=0, T-OR-D<=6) [RHS<=0]` | #2376 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2401, #2483, #2517, #2548, #2580, #2695, #2728, #2758, #2759, #2830 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2397, #2413, #2480, #2560, #2569, #2610, #2616, #2665, #2674, #2681, #2742, #2792, #2818 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2675 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2406 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #2395, #2434, #2451, #2470, #2473, #2594, #2693, #2696, #2724, #2757, #2794 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2396 `CLEAR-G <- (LENGTH<=30, LOCATION<=6, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2435, #2472, #2544, #2568, #2676 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2422 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2399, #2443, #2593, #2612, #2646 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2438 `CLEAR-G <- (ID<=1, LENGTH<=60, SPAN<=5, TYPE<=3) [RHS<=0]` | #2400, #2421, #2433, #2445, #2456, #2462, #2465, #2476, #2477, #2486, #2509, #2510, #2524, #2529, #2558, #2602, #2624, #2641, #2677, #2822, #2823, #2833 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2414 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2419, #2561, #2666, #2812 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2485 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2418, #2461, #2506, #2539, #2588, #2613, #2614, #2683, #2684, #2687, #2706, #2708, #2762, #2774, #2780, #2819 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2491 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #2420, #2425, #2605, #2809 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2591 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, REL-L<=1, RIVER<=6, TYPE<=4) [RHS<=0]` | #2427, #2439, #2481, #2482, #2576, #2595, #2663, #2682, #2704, #2791, #2807 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2430, #2432, #2463, #2469, #2494, #2508, #2543, #2545, #2577, #2686, #2753, #2773, #2777, #2790, #2810 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #2615 `CLEAR-G <- (LENGTH<=60, LOCATION<=2, REL-L<=0, TYPE<=6) [RHS<=0]` | #2436, #2519, #2520, #2552, #2596, #2607, #2640, #2722, #2747, #2775, #2776 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2444 `CLEAR-G <- (LANES<=0.6, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #2437, #2498, #2499, #2500, #2514, #2521, #2550, #2551, #2553, #2567, #2618, #2648, #2767 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2452, #2471, #2475, #2504, #2546, #2570, #2632, #2725, #2731, #2796 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2454, #2563 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2455, #2547 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2459 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #2457, #2527, #2670, #2690, #2746, #2752, #2754, #2760, #2842 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2460 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2513, #2636, #2691, #2718, #2748, #2761 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #2801 `CLEAR-G <- (ERECTED<=6, LENGTH<=60, SPAN<=5, TYPE<=3) [RHS<=0]` | #2484, #2803 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2642 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, TYPE<=5) [RHS<=0]` | #2501, #2532, #2556, #2604, #2679, #2705 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2554 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #2526, #2586, #2597, #2619, #2667, #2669, #2688, #2689, #2711, #2712, #2723, #2729, #2732, #2734, #2800 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2537 `CLEAR-G <- (ID<=1, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #2565, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2581 `CLEAR-G <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=0]` | #2538, #2623, #2673, #2707, #2787, #2799 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2751 `CLEAR-G <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=0]` | #2540, #2716 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2549 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2564 `CLEAR-G <- (LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2743 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #2589, #2611 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2744 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2590, #2764, #2778, #2813, #2825 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2651 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2671 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2709 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, PURPOSE<=6, REL-L<=6, TYPE<=3) [RHS<=0]` | #2680, #2797 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2694 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2697 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2821 `CLEAR-G <- (LENGTH<=60, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #2786, #2788 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3046 `T-OR-D <- (ERECTED<=1, LENGTH<=60, TYPE<=6) [RHS<=0]` | #2844, #2877, #2883, #2943, #2944, #2957, #2962, #2979, #2983, #2990, #2991, #2998, #2999, #3004, #3005, #3037, #3052, #3068, #3127, #3166, #3205 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #2874, #2878, #2918, #2984, #3021, #3026, #3027, #3035, #3116, #3130, #3220, #3221, #3222 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2900 `T-OR-D <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #2862, #2901, #2914, #2915, #2922, #2926, #2927, #2928, #2931, #3023, #3032, #3076, #3077, #3091, #3101, #3109 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #2902 `T-OR-D <- (CLEAR-G<=6, ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #2865, #2869, #2893, #2895, #2910, #2964, #2982, #3017, #3039, #3066, #3093, #3102, #3121, #3157, #3179, #3212 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2891 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #3090, #3106 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2906 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2907, #3084, #3124, #3139, #3186 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2966 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #2908, #2911, #2947, #3010, #3018, #3031, #3036, #3051, #3087, #3088, #3094, #3105, #3131, #3132, #3140, #3141, #3142, #3144, #3150, #3151, #3152, #3158, #3159, #3169, #3176, #3177, #3180, #3181, #3182 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3167 `T-OR-D <- (ERECTED<=4, LENGTH<=60, REL-L<=1) [RHS<=0]` | #2912, #2981, #3056, #3083 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3085 `T-OR-D <- (LANES<=0.6, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2937, #2956, #3128, #3168, #3174, #3219 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3165 `T-OR-D <- (ERECTED<=6, LENGTH<=50, REL-L<=1) [RHS<=0]` | #2942, #3122, #3192 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2946 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2961, #3029, #3034, #3063, #3065, #3113, #3200 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3064 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #3072, #3185 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3115 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #3129, #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3156 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=60, REL-L<=1) [RHS<=0]` | #3178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3362 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #3244, #3268, #3363 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3293 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3249, #3267, #3270, #3275, #3316, #3341 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #3250 `MATERIAL <- (ID<=1, LANES<=0.6, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=3]` | #3266, #3289, #3314, #3343 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3282, #3283, #3307, #3348, #3349 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #3253 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1) [RHS<=3]` | #3258 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3256, #3287 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3259 `MATERIAL <- (LENGTH<=20, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3279, #3352 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3300 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3271, #3317 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3332 `MATERIAL <- (ERECTED<=4, LENGTH<=60, REL-L<=0) [RHS<=3]` | #3272, #3312, #3333, #3334, #3357 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3319 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3274 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3276 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #3304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3277 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3320 `MATERIAL <- (LANES<=0.6, LOCATION<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #3284, #3295, #3361 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3303 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=3) [RHS<=3]` | #3321 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3440, #3497, #3522, #3562, #3645, #3652 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3371 `MATERIAL <- (ERECTED<=1, LENGTH<=60, SPAN<=3) [RHS<=0]` | #3384, #3396, #3405, #3424, #3460, #3463, #3470, #3486, #3496, #3503, #3513, #3514, #3558, #3569, #3579, #3596, #3607, #3618, #3622, #3653, #3656, #3681 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #3490 `MATERIAL <- (LANES<=0.6, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #3377, #3378, #3397, #3442, #3542, #3559, #3584, #3591, #3665, #3666 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3393, #3408, #3465, #3466, #3561, #3563, #3590 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3398 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3493, #3549, #3659 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3499 `MATERIAL <- (CLEAR-G<=6, ERECTED<=4, LENGTH<=60, PURPOSE<=6) [RHS<=0]` | #3459, #3462, #3469, #3540, #3577, #3586, #3651, #3655, #3673 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3489 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3491 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #3589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3552 `MATERIAL <- (CLEAR-G<=6, LOCATION<=0, REL-L<=0, SPAN<=6, TYPE<=5) [RHS<=0]` | #3581, #3585, #3600 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3686, #3705, #3720, #3772, #3782, #3785, #3817, #3820, #3847, #3848 | condizione ridondante × 10 |
| RHS=SPAN, soglia 6 | #3707 `SPAN <- (LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #3687, #3690 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3688 `SPAN <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3736, #3768, #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #3689 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691, #3740, #3829 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3694 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=6) [RHS<=6]` | #3812 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3698 `SPAN <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=6) [RHS<=6]` | #3748, #3763, #3766, #3787, #3792, #3803, #3815 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3712 `SPAN <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=6]` | #3703, #3752, #3833, #3840 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3704 `SPAN <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3816 `SPAN <- (LENGTH<=60, LOCATION<=2, RIVER<=6) [RHS<=6]` | #3706, #3841 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3713 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, TYPE<=4) [RHS<=6]` | #3731, #3733, #3798, #3799 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3714 `SPAN <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=4) [RHS<=6]` | #3750, #3764, #3832, #3850 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3723 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, RIVER<=6, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3824 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3728 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3845 `SPAN <- (LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #3729, #3757 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3730 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3741 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #3835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3756 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=6) [RHS<=6]` | #3758, #3805, #3826, #3836 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3760 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=6, PURPOSE<=3, REL-L<=6, RIVER<=6) [RHS<=6]` | #3761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3804 `SPAN <- (ID<=1, LENGTH<=60, TYPE<=5) [RHS<=6]` | #3767, #3786, #3842 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3783, #3821 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #4073 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=0, TYPE<=6) [RHS<=0]` | #3871, #3947, #3948, #3955, #4043, #4055, #4075 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3958 `SPAN <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #3877, #3896, #3897, #3920, #3993 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #4026 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #3943, #3997, #4005, #4028 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #3959 `SPAN <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #3982, #4044 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #4019 `SPAN <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #4037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4110 `REL-L <- (LANES<=0.6, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #4088, #4130, #4163 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4135 `REL-L <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4089, #4151, #4231 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4105 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4092, #4112, #4117, #4140, #4167, #4168 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4094, #4113, #4196, #4201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4095 `REL-L <- (ID<=1, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=2]` | #4128, #4139, #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4101, #4116, #4205, #4226, #4240 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4104 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #4211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4107 `REL-L <- (ERECTED<=6, LENGTH<=60, RIVER<=6) [RHS<=2]` | #4118, #4127, #4238 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4176 `REL-L <- (ERECTED<=6, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #4108 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4109 `REL-L <- (LANES<=0.6, LENGTH<=30, RIVER<=6, TYPE<=6) [RHS<=2]` | #4194, #4206 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4111 `REL-L <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4119 `REL-L <- (ERECTED<=6, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4120 `REL-L <- (ERECTED<=6, LENGTH<=20, TYPE<=6) [RHS<=2]` | #4131, #4132, #4150, #4164, #4173, #4212, #4213, #4223 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4121 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4184 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #4136, #4137 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4141 `REL-L <- (ERECTED<=6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4166 `REL-L <- (LENGTH<=60, LOCATION<=0) [RHS<=2]` | #4142 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4162 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4148 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #4187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4149, #4154, #4227 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4152, #4228 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4155 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, TYPE<=5) [RHS<=2]` | #4236 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4156 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4190 `REL-L <- (ID<=2, LENGTH<=60, MATERIAL<=4, RIVER<=6) [RHS<=2]` | #4157, #4185 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #4169 `REL-L <- (LENGTH<=40, LOCATION<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4181, #4183 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4177 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4203 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #4191 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4200 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=6, T-OR-D<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4222 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4413 `REL-L <- (ERECTED<=0, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=1]` | #4243, #4256, #4257, #4259, #4312, #4314, #4347, #4374, #4376, #4378, #4406, #4408, #4442, #4443, #4446, #4447, #4465 | condizione ridondante × 17 |
| RHS=REL-L, soglia 1 | #4247 `REL-L <- (CLEAR-G<=6, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #4309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4258, #4263, #4278, #4279, #4308, #4311, #4313, #4315, #4316, #4324, #4325, #4326, #4336, #4353, #4360, #4362, #4375, #4377, #4379, #4391, #4392, #4393, #4402, #4404, #4407, #4409, #4431, #4432, #4434, #4444, #4445, #4448, #4454, #4455, #4466, #4469 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #4264 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4265, #4267, #4300, #4301, #4302, #4339, #4351, #4363 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4366 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=6, T-OR-D<=6) [RHS<=1]` | #4281, #4288, #4319, #4429, #4440 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #4507 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4476, #4503, #4504, #4506, #4509, #4511, #4512, #4532, #4533, #4583, #4588, #4597, #4603, #4609, #4617, #4618, #4629, #4630, #4632, #4633, #4642, #4645, #4646, #4649, #4654, #4659, #4660, #4671, #4680, #4708, #4709, #4715, #4739, #4746, #4754, #4760, #4761, #4762, #4764, #4782, #4784, #4785, #4802, #4808 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4771 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4841 `TYPE <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4821, #4822, #4830, #4836, #4844, #4846, #4856, #4862, #4867, #4871, #4872, #4873, #4886, #4888, #4889, #4898, #4900, #4906, #4914, #4917, #4925, #4926, #4927, #4931, #4933, #4934, #4937, #4938, #4940, #4941, #4946, #4948, #4952, #4954, #4956, #4960, #4964, #4972, #4988, #4994, #4996, #4997 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 6 | #4987 `TYPE <- (ERECTED<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4825, #4829, #4833, #4837, #4850, #4890, #4924, #4969, #4974 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #4826 `TYPE <- (ID<=2, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4864, #4897, #4968, #4999 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #4839 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #4827, #4834, #4848, #4854, #4857, #4865, #4869, #4874, #4893, #4905, #4911, #4916, #4935, #4942, #4947, #4955, #4959, #4965, #4966, #4973, #4975, #4977, #4978, #4984, #4986, #4991 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4832 `TYPE <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=6]` | #4828, #4831, #4843, #4851, #4853, #4855, #4878, #4880, #4884, #4885, #4891, #4896, #4910, #4928, #4939, #4962, #4980 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #4835 `TYPE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=1) [RHS<=6]` | #4876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4838 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4849, #4866, #4875, #4915, #4961, #4963, #4981, #4985 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4892 `TYPE <- (ERECTED<=3, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=6]` | #4842, #4845, #4868, #4879, #4895, #4929, #4950 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4887, #4902, #4913 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4945 `TYPE <- (ERECTED<=2, LENGTH<=60, REL-L<=1) [RHS<=6]` | #4882, #4883, #4894, #4904, #4919, #4921, #4992 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4899, #4912, #4943, #4967 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #4944 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #4909, #4951, #4993 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4920 `TYPE <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=3, T-OR-D<=6) [RHS<=6]` | #4923, #4936, #4971, #4982 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5011 `TYPE <- (CLEAR-G<=6, ERECTED<=3, LANES<=0.6, LENGTH<=60, REL-L<=1) [RHS<=5]` | #5001, #5004, #5028, #5034, #5051 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5015 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #5005, #5006, #5008, #5017, #5018, #5019, #5021, #5022, #5025, #5029, #5035, #5037, #5039, #5040, #5041, #5050, #5052 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #5007, #5010, #5020, #5024, #5026, #5031, #5045 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #5027 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=5]` | #5033, #5042 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #5056 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5053, #5054, #5055, #5057, #5058 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5076 `TYPE <- (ERECTED<=2, LENGTH<=20, RIVER<=6) [RHS<=0]` | #5060, #5065, #5071, #5073, #5078, #5082, #5085, #5086, #5089, #5091, #5094, #5099, #5102, #5105, #5114, #5115, #5120, #5124, #5126, #5128, #5132, #5138, #5141, #5143, #5146, #5148, #5154, #5156, #5157, #5159, #5161, #5162, #5164, #5169, #5171, #5176, #5178, #5180, #5186, #5187, #5188, #5191, #5193, #5196, #5201, #5205, #5209, #5217, #5223, #5226, #5230, #5233, #5239, #5241, #5242, #5244, #5249, #5255, #5257, #5259, #5262, #5264, #5271, #5272, #5275, #5277, #5283, #5288, #5295, #5296, #5297, #5304, #5310, #5312, #5321, #5325, #5328, #5329, #5334, #5337, #5342, #5348, #5352, #5353, #5358, #5361, #5362, #5365, #5370, #5372, #5374, #5376 | condizione ridondante × 90; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5202 `TYPE <- (ERECTED<=2, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #5061, #5072, #5074, #5077, #5087, #5113, #5118, #5121, #5129, #5149, #5165, #5168, #5173, #5175, #5192, #5199, #5214, #5220, #5236, #5265, #5268, #5286, #5315, #5326, #5341, #5350, #5366, #5380 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5204 `TYPE <- (ERECTED<=3, LENGTH<=60, LOCATION<=1) [RHS<=0]` | #5064, #5067, #5068, #5083, #5084, #5095, #5103, #5110, #5112, #5133, #5136, #5144, #5152, #5153, #5184, #5197, #5218, #5225, #5227, #5243, #5247, #5254, #5260, #5274, #5281, #5282, #5285, #5289, #5290, #5293, #5294, #5298, #5305, #5306, #5311, #5314, #5320, #5324, #5332, #5338, #5345, #5357, #5377 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5343 `TYPE <- (ERECTED<=2, LENGTH<=30, REL-L<=1) [RHS<=0]` | #5075, #5081, #5092, #5096, #5097, #5101, #5117, #5119, #5123, #5135, #5158, #5160, #5166, #5172, #5174, #5179, #5189, #5190, #5194, #5200, #5212, #5213, #5216, #5229, #5237, #5266, #5267, #5269, #5300, #5318, #5319, #5335, #5347, #5364, #5367 | condizione ridondante × 35 |
| RHS=TYPE, soglia 0 | #5080 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=0]` | #5284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5378 `TYPE <- (ERECTED<=2, LENGTH<=0) [RHS<=0]` | #5088, #5090, #5100, #5104, #5106, #5116, #5122, #5125, #5131, #5137, #5140, #5142, #5145, #5147, #5163, #5167, #5170, #5182, #5195, #5198, #5203, #5206, #5210, #5219, #5224, #5228, #5231, #5238, #5240, #5245, #5246, #5250, #5256, #5258, #5263, #5270, #5276, #5278, #5292, #5301, #5302, #5303, #5316, #5323, #5327, #5333, #5336, #5340, #5346, #5351, #5354, #5360, #5363, #5368 | condizione ridondante × 54 |
| RHS=TYPE, soglia 0 | #5349 `TYPE <- (CLEAR-G<=6, ID<=2, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #5287 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 334 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 352 |

Copertura: Cov(A→B) = 68.47%, Cov(B→A) = 66.15%; il minimo è 66.15%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 3753 regole riduce il termine quadratico di circa **2.1 volte** ((5381/3753)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3424 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_1/soglia_6/rfd_potate_bridges_56_1_soglia_6.csv`
