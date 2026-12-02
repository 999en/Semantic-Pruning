# Potatura semantica delle RFD — bridges_14_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_14_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 8225 |
| RFD rimosse | 736 |
| Riduzione | 8.2% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 8225 |
| Cluster con più di una RFD | 96 |
| Cluster da una sola RFD | 8129 |
| RFD con donor set vuoto (non fuse) | 8082 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.19x |

## Lettura del risultato

La riduzione è 8.2% (736 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 96 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6566 | `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | 3 | 7 | 0.0000 | 0.0000 | **rappresentante** |
| 6568 | `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=4) [RHS<=2]` | 3 | 7 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 6699 | `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, RIVER<=9) [RHS<=2]` | 4 | 7 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #6699 ha 4 attributi LHS contro 3 di #6566, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #4208 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4208 | `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | 5 | 4 | 0.4000 | 0.0000 | **rappresentante** |
| 4605 | `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | 5 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.4000) |
| 4722 | `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4, SPAN<=5) [RHS<=0]` | 5 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.4000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4208 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4605 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1187, #1188, #1189, #1190, #1191, #1193, #1194, #1195 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1196, #1197, #1199, #1200, #1206, #1207, #1214, #1215, #1222, #1226, #1228, #1229, #1232, #1233, #1234, #1237, #1238, #1239, #1240, #1246, #1255, #1256, #1259 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1264, #1269, #1285, #1286, #1287, #1288, #1290, #1291, #1292, #1293, #1298, #1305, #1306, #1307, #1308, #1310, #1311, #1315, #1316, #1317, #1318, #1319, #1320, #1321, #1324, #1325, #1326, #1327, #1330, #1331, #1344, #1348, #1351, #1352, #1353, #1354, #1355, #1363, #1371, #1374, #1380, #1382, #1384, #1385, #1390, #1393, #1394, #1395, #1408, #1409, #1415, #1417, #1423, #1424, #1425, #1426, #1427, #1428, #1429, #1430, #1447, #1456, #1458, #1459, #1461, #1467, #1471, #1473, #1480 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1431, #1432, #1441, #1446 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1730 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #1481, #1482, #1483, #1487, #1489, #1496, #1498, #1502, #1503, #1504, #1505, #1506, #1507, #1508, #1509, #1510, #1511, #1512, #1514, #1515, #1517, #1518, #1520, #1522, #1523, #1524, #1525, #1526, #1527, #1528, #1529, #1530, #1536, #1537, #1538, #1539, #1540, #1541, #1542, #1544, #1545, #1546, #1547, #1548, #1549, #1551, #1552, #1556, #1562, #1563, #1564, #1565, #1567, #1568, #1569, #1570, #1571, #1572, #1573, #1575, #1576, #1577, #1578, #1579, #1580, #1581, #1584, #1585, #1587, #1592, #1593, #1594, #1595, #1598, #1599, #1600, #1604, #1605, #1606, #1607, #1608, #1610, #1611, #1612, #1613, #1614, #1615, #1618, #1619, #1620, #1621, #1622, #1623, #1624, #1628, #1636, #1641, #1642, #1644, #1645, #1647, #1648, #1649, #1654, #1656, #1657, #1658, #1660, #1661, #1662, #1663, #1664, #1665, #1668, #1669, #1670, #1671, #1672, #1673, #1674, #1678, #1679, #1680, #1681, #1684, #1685, #1686, #1688, #1689, #1690, #1692, #1693, #1694, #1695, #1698, #1699, #1700, #1703, #1704, #1705, #1718, #1719, #1720, #1721, #1723, #1725, #1726, #1727, #1728, #1729, #1733, #1736, #1738, #1739, #1740, #1741, #1742, #1743, #1744, #1745, #1747, #1748, #1749, #1750, #1751, #1754, #1755, #1756, #1757, #1759, #1760, #1763, #1766, #1768, #1769, #1770, #1771, #1772, #1774 | condizione ridondante × 179 |
| RHS=PURPOSE, soglia 8 | #2392 `PURPOSE <- (RIVER<=9) [RHS<=8]` | #2400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2403, #2440, #2441, #2495, #2534 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2404, #2410, #2442, #2459, #2465, #2470, #2487, #2493, #2505, #2517, #2545 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2409 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #2549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2508 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #2426, #2468, #2475, #2476, #2479, #2480, #2502, #2522, #2541 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2464, #2486, #2496, #2528 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2477 `PURPOSE <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=3) [RHS<=7]` | #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2536 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #2498 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3432 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=9, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3719, #3890, #3892, #3962 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3522 `LANES <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=0]` | #3434, #3445, #3463, #3498, #3538, #3635, #3679, #3720, #3723, #3756, #3774, #3805, #3871, #3893, #3905, #3930, #3948, #3963, #4000, #4050, #4099, #4106 | condizione ridondante × 22 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642, #3666, #3678, #3752 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3448 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #3500, #3501, #3502, #3534, #3535, #3616, #3630, #3631, #3637, #3638, #3731, #3760, #3766, #3858, #3931, #3990, #4026, #4077, #4110, #4111 | condizione ridondante × 20 |
| RHS=LANES, soglia 0 | #3449 `LANES <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #3499, #3533, #3629, #3636, #3643, #3667, #3692, #3813, #3949, #4003, #4010, #4025, #4083, #4088, #4109 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #4092 `LANES <- (ERECTED<=9, LOCATION<=0, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3656 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3686 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #3808, #3827 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3843 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #3889, #3967 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4147, #4148, #4156, #4157, #4158, #4174, #4249, #4250, #4421, #4422, #4433, #4434, #4588, #4589, #4591, #4592, #4602, #4637, #4638, #4651 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #4363 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4146, #4364, #4420, #4431, #4590, #4639, #4691, #4694 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4154 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4190, #4294, #4297, #4313, #4332, #4333, #4365, #4407, #4555, #4572, #4575, #4611 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4163, #4202, #4265, #4319, #4322, #4330, #4358, #4395, #4534, #4543, #4559, #4604, #4615, #4708 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4284 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4194, #4417, #4558, #4561, #4700 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4208 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4473, #4530, #4578, #4605, #4722 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4264, #4320, #4501, #4609, #4654 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4362 `CLEAR-G <- (LENGTH<=30, LOCATION<=9, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #4511 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4467 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #4500 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5208 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #5216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5209 `MATERIAL <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=5]` | #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5298 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #5222, #5263, #5293, #5312, #5326, #5356, #5357, #5369, #5370, #5371, #5436, #5447, #5448, #5449, #5455 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #5227 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5245 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5229 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=9) [RHS<=3]` | #5460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5230, #5435 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5314 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=3]` | #5235, #5374, #5380 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5316 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #5237, #5387, #5459 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5242, #5390, #5429, #5440, #5441 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5446 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=8) [RHS<=3]` | #5280, #5289, #5305, #5309, #5372, #5373, #5381, #5393, #5401, #5408, #5411, #5423, #5458 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5360 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5286 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=3]` | #5287, #5308, #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5361 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #5362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5388 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=3) [RHS<=3]` | #5389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5505, #5506, #5546, #5547, #5548, #5569, #5696, #5775, #5955, #5956, #5979 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5596 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5490, #5491, #5502, #5503, #5541, #5542, #5558, #5559, #5560, #5561, #5595, #5597, #5664, #5727, #5746, #5747, #5819, #5834, #5842, #5943, #5982, #6009, #6010 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5719 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #5501, #5550, #5614, #5651, #5849, #5851, #5992, #6013 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5525 `MATERIAL <- (LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #5689, #5690, #5692, #5857, #5874, #5875, #5913 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5534 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5606, #5639, #5640, #5641, #5645, #5648, #5654, #5655, #5657, #5658, #5661, #5666, #5667, #5678, #5688, #5711, #5716, #5717, #5728, #5793, #5801, #5802, #5833, #5853, #5854, #5855, #5856, #5879, #5881, #5883, #5900, #5911, #5912, #5914, #5928, #5940, #5962, #5968, #6003, #6006, #6020, #6021 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5691, #5715, #5823, #5876, #5994, #5995, #5996 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5973 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5822 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5902, #5924 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #6033 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6172, #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6556, #6582, #6684, #6691, #6799 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6575, #6599, #6600, #6659, #6690, #6702 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6585, #6668, #6737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6588, #6589, #6593, #6616, #6701, #6776, #6786 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6638 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6592, #6706 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6750, #6754, #6762 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6602, #6619, #6664 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6606, #6620 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6609 `REL-L <- (ERECTED<=8, LOCATION<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6698 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, SPAN<=5) [RHS<=2]` | #6673, #6739, #6771, #6806 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715, #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6818, #6927, #7067 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6866, #6867 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6846, #6950, #6953, #7095, #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7505, #7506, #7542, #7567, #7568, #7606 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7418 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=9, TYPE<=4) [RHS<=0]` | #7371, #7460, #7594 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7428 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=2, MATERIAL<=4, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #7429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2397 | `PURPOSE <- (SPAN<=9) [RHS<=8]` | 91 |
| 2400 | `PURPOSE <- (LOCATION<=9) [RHS<=8]` | 52 |

Copertura: Cov(A→B) = 47.19%, Cov(B→A) = 100.00%; il minimo è 47.19%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 8225 regole riduce il termine quadratico di circa **1.2 volte** ((8961/8225)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 8082 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_3/soglia_9/rfd_potate_bridges_14_3_soglia_9.csv`
