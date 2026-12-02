# Potatura semantica delle RFD — bridges_28_1, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_28_1.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4822 |
| RFD rimosse | 559 |
| Riduzione | 10.4% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4822 |
| Cluster con più di una RFD | 96 |
| Cluster da una sola RFD | 4726 |
| RFD con donor set vuoto (non fuse) | 4663 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.25x |

## Lettura del risultato

La riduzione è 10.4% (559 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 96 cluster fusi la copertura reciproca minima è 0.7273, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 12 regole; rappresentante scelta: #1751 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1751 | `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | 4 | 5 | 0.4000 | 0.0000 | **rappresentante** |
| 1799 | `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=5, REL-L<=1, T-OR-D<=6) [RHS<=0]` | 6 | 5 | 0.4000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 1814 | `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, LOCATION<=4) [RHS<=0]` | 4 | 5 | 0.4000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #1799 ha 6 attributi LHS contro 4 di #1751, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 29 regole; rappresentante scelta: #1561 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1465 | `PURPOSE <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | 4 | 3 | 6.0000 | 0.2500 | sbilanciata (somma distanze 6.0000 contro 1.2500) |
| 1561 | `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | 4 | 4 | 1.2500 | 0.0000 | **rappresentante** |
| 1562 | `PURPOSE <- (LANES<=0.6, LENGTH<=0, LOCATION<=6, MATERIAL<=4) [RHS<=0]` | 4 | 3 | 6.0000 | 0.2500 | sbilanciata (somma distanze 6.0000 contro 1.2500) |
| 1585 | `PURPOSE <- (LANES<=0.6, LENGTH<=0, REL-L<=0, RIVER<=6) [RHS<=0]` | 4 | 3 | 6.0000 | 0.2500 | sbilanciata (somma distanze 6.0000 contro 1.2500) |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #1561 ha la somma di distanze minima (1.2500). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #1465 (6.0000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #749, #758, #764, #770, #771, #772, #773, #774, #781, #782, #783, #784, #785, #788, #789, #790, #792, #798, #799, #804, #805, #808, #809, #810, #819, #820, #821, #829, #830, #831, #832, #833, #838, #842, #843, #845, #846, #848, #860, #861, #862, #863, #864, #865, #872, #874, #877, #878, #881, #882, #883, #884, #885, #891, #892, #893, #896, #897, #899, #900, #914, #917, #918, #924, #925, #926 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #876 `LOCATION <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #759, #854, #855 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #824 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=6]` | #762, #777, #797, #916 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #868 `LOCATION <- (LENGTH<=60, REL-L<=0, SPAN<=5, T-OR-D<=6, TYPE<=3) [RHS<=6]` | #763, #778, #780, #827, #871, #905 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #776 `LOCATION <- (ID<=2, LENGTH<=60, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #796, #852, #875, #915 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #787 `LOCATION <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=6]` | #886 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1082 `LOCATION <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #938, #968, #1016, #1083 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1026 `LOCATION <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #945, #947, #961, #967, #970, #977, #999, #1029, #1035, #1057, #1074, #1075, #1076 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 4 | #1106 `LOCATION <- (ID<=1, LANES<=0.6, LENGTH<=60, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1086, #1096, #1097, #1107, #1108, #1109, #1117, #1119, #1130 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #1393 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1384 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #1396 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, TYPE<=6) [RHS<=6]` | #1407 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #1424 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #1415, #1421 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #1425 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=5) [RHS<=4]` | #1420, #1441 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #1426 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #1434 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1505 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #1444, #1448, #1464, #1489, #1506, #1524, #1525, #1531, #1541, #1542, #1559, #1568, #1571, #1574, #1588, #1589, #1591, #1596, #1597, #1605, #1615, #1616, #1631, #1632, #1650, #1659, #1661, #1670, #1674, #1675, #1679, #1693, #1701, #1721, #1732, #1747, #1748, #1753, #1778, #1786, #1792, #1797, #1798, #1821, #1824, #1825, #1831 | condizione ridondante × 47 |
| RHS=PURPOSE, soglia 0 | #1462 `PURPOSE <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1446, #1447, #1457, #1507, #1508, #1509, #1526, #1535, #1536, #1538, #1539, #1545, #1570, #1584, #1594, #1599, #1609, #1611, #1612, #1614, #1617, #1618, #1619, #1620, #1622, #1626, #1627, #1648, #1649, #1694, #1722, #1729, #1766, #1771, #1789, #1807, #1808, #1812, #1827 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1673 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=4) [RHS<=0]` | #1449, #1451, #1499, #1504, #1572, #1578, #1579, #1592, #1636, #1662, #1703, #1704, #1774, #1775, #1819, #1820, #1840 | condizione ridondante × 17 |
| RHS=PURPOSE, soglia 0 | #1468 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #1450, #1469, #1529, #1530, #1547, #1548, #1552, #1553, #1683, #1691, #1696, #1763, #1769 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1672 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #1452, #1497, #1580, #1637, #1716, #1776, #1818, #1839 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #1751 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #1453, #1470, #1640, #1669, #1690, #1700, #1788, #1799, #1810, #1814, #1816 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1607, #1749 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1561 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #1465, #1532, #1540, #1550, #1555, #1562, #1563, #1581, #1582, #1583, #1585, #1602, #1606, #1658, #1723, #1750, #1762, #1767, #1768, #1772, #1773, #1779, #1780, #1784, #1785, #1813, #1837, #1838 | condizione ridondante × 20; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1496 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #1546 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1664 `PURPOSE <- (LANES<=0.6, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #1527, #1558, #1598, #1680, #1687, #1811 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #1755 `PURPOSE <- (LANES<=0.6, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #1537, #1586, #1587 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1682 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1543, #1544, #1815 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1720 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #1567, #1656, #1735 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1685 `PURPOSE <- (LANES<=0.6, LENGTH<=10, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #1569, #1621, #1646, #1663, #1714, #1715, #1743, #1745, #1836 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1826 `PURPOSE <- (ID<=1, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #1590, #1702 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1806 `PURPOSE <- (ID<=1, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #1639, #1643, #1660, #1678, #1738, #1764, #1787, #1832 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #1686 `PURPOSE <- (LANES<=0.6, LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #1744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1756 `PURPOSE <- (LANES<=0.6, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=0]` | #1765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2135 `LANES <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #2086 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2241 `LANES <- (CLEAR-G<=6, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #2164, #2253, #2283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2426, #2455, #2462, #2472, #2495, #2504, #2505, #2544, #2589, #2693, #2707, #2763, #2779, #2787, #2809, #2812 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2394, #2674, #2675 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2423 `CLEAR-G <- (ERECTED<=6, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #2424, #2448, #2515, #2578, #2649, #2652, #2756, #2806 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2430, #2454, #2461, #2494, #2588, #2590, #2706, #2708, #2764, #2780, #2786, #2788, #2810, #2813 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2694 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2523 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2549 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2709, #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3245 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3347 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3265, #3266, #3290 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3342 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #3252, #3282, #3283, #3284, #3307, #3331, #3348, #3349 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #3254 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6) [RHS<=3]` | #3291, #3340 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3285, #3287, #3306, #3327, #3329, #3336 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #3362 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #3268, #3363 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3276 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3360 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, SPAN<=5) [RHS<=3]` | #3281 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3321, #3338, #3343 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3303 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=3) [RHS<=3]` | #3304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3308 `MATERIAL <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=6) [RHS<=3]` | #3305, #3314, #3315, #3318, #3358 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #3354 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=6) [RHS<=3]` | #3319 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3440, #3497, #3522, #3562, #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3370 `MATERIAL <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #3394, #3395, #3430, #3453, #3502, #3588, #3654, #3657 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3375 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #3407, #3431, #3432, #3658, #3672 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3377 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #3436, #3571, #3665, #3666 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3381 `MATERIAL <- (LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3419, #3441, #3448, #3458, #3482, #3511, #3623 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3387 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=6, REL-L<=0, SPAN<=3) [RHS<=0]` | #3388, #3644 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3393 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3408, #3589 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3398, #3499, #3512, #3544, #3553, #3606, #3651, #3673 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #3459 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3399 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3412 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #3414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3659 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3444 `MATERIAL <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3423, #3501, #3548, #3582, #3583, #3604, #3633, #3635, #3636, #3638, #3648, #3674 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3463, #3464, #3469, #3473, #3483, #3489, #3503, #3506, #3513, #3564, #3579, #3580, #3592, #3599, #3607, #3680 | condizione ridondante × 16 |
| RHS=MATERIAL, soglia 0 | #3465 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3560, #3561 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3466 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3505 `MATERIAL <- (LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #3491, #3493, #3549 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3494 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #3492, #3498 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3639 `MATERIAL <- (LENGTH<=50, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #3640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3797 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.6, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3686, #3817 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3706 `SPAN <- (LENGTH<=60, LOCATION<=2, REL-L<=1) [RHS<=6]` | #3687, #3690, #3691, #3707, #3708, #3740, #3816, #3829, #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3791 `SPAN <- (LANES<=0.6, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=6]` | #3688, #3735, #3736, #3758, #3768, #3769, #3826, #3836 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #3846 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #3700, #3715, #3719 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3725 `SPAN <- (ERECTED<=3, LOCATION<=6, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3705, #3761, #3762 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3720, #3721, #3760 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3772 `SPAN <- (ERECTED<=4, ID<=1, LANES<=0.6, PURPOSE<=6, RIVER<=6, T-OR-D<=6, TYPE<=5) [RHS<=6]` | #3820, #3847 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3782 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=6]` | #3848 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3788 `SPAN <- (ERECTED<=0, LOCATION<=6, T-OR-D<=6) [RHS<=6]` | #3789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3793 `SPAN <- (CLEAR-G<=6, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3794 `SPAN <- (ID<=1, LENGTH<=50, T-OR-D<=6) [RHS<=6]` | #3803, #3804 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4009 `SPAN <- (CLEAR-G<=6, ERECTED<=2, ID<=1, LOCATION<=6, MATERIAL<=4, PURPOSE<=3, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=0]` | #4065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4100, #4170, #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123, #4165 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4887 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4863, #4901, #4908, #4957, #4998 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #4958 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.6) [RHS<=6]` | #4877, #4980 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4910, #4912, #4943, #4962 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5003 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #5002, #5005, #5008, #5009, #5012, #5025, #5043 | condizione ridondante × 7 |
| RHS=TYPE, soglia 5 | #5015 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #5050 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 289 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 340 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 49.10%; il minimo è 49.10%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4822 regole riduce il termine quadratico di circa **1.2 volte** ((5381/4822)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4663 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/epsilon 0.30/bridges/bridges_28_1/soglia_6/rfd_potate_bridges_28_1_soglia_6.csv`
