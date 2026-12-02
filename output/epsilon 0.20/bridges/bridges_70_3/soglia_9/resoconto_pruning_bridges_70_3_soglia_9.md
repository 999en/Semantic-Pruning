# Potatura semantica delle RFD — bridges_70_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_70_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6667 |
| RFD rimosse | 2294 |
| Riduzione | 25.6% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6667 |
| Cluster con più di una RFD | 467 |
| Cluster da una sola RFD | 6200 |
| RFD con donor set vuoto (non fuse) | 5967 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.81x |

## Lettura del risultato

La riduzione è 25.6% (2294 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 467 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6054 | `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=9) [RHS<=6]` | 3 | 17 | 0.2857 | 0.1429 | sbilanciata (somma distanze 0.2857 contro 0.1429) |
| 6089 | `SPAN <- (ID<=3, LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | 4 | 14 | 0.1429 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6216 | `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | 3 | 14 | 0.1429 | 0.0000 | **rappresentante** |

La regola #6089 ha 4 attributi LHS contro 3 di #6216, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=1. Cluster di 25 regole; rappresentante scelta: #7095 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, SPAN<=9, TYPE<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6861 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | 5 | 6 | 4.2333 | 0.1667 | sbilanciata (somma distanze 4.2333 contro 0.3667) |
| 6956 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | 5 | 9 | 4.5250 | 0.2000 | sbilanciata (somma distanze 4.5250 contro 0.3667) |
| 7095 | `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, SPAN<=9, TYPE<=4) [RHS<=1]` | 5 | 5 | 0.3667 | 0.0000 | **rappresentante** |
| 7096 | `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=4, SPAN<=9, TYPE<=4) [RHS<=1]` | 5 | 5 | 0.3667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #7095 ha la somma di distanze minima (0.3667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6956 (4.5250). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1187 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #1195 `LOCATION <- (ERECTED<=7, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=9]` | #1188, #1189, #1191, #1193, #1194 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #1201 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=8]` | #1253 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1205, #1216, #1217, #1218, #1220, #1221, #1231, #1243, #1248, #1257, #1258 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1232 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1206 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #1214, #1215, #1228, #1238, #1255, #1256, #1259 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #1235 `LOCATION <- (LANES<=0.9, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1383 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1266, #1275, #1276, #1277, #1279, #1280, #1303, #1323, #1328, #1329, #1365, #1369, #1370, #1372, #1373, #1379, #1413, #1419, #1420, #1442, #1448, #1457, #1469 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1271, #1281, #1344, #1354, #1390, #1418, #1423, #1430, #1441 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1272 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #1274, #1305, #1410, #1427, #1459 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1330 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=40, RIVER<=9) [RHS<=7]` | #1278, #1331, #1452, #1468, #1471 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1287 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1318, #1321, #1363, #1456, #1467 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1294 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #1350, #1361, #1438 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1326 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=7]` | #1306 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1309 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #1371, #1460 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1341 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=7]` | #1356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1384 `LOCATION <- (ID<=2, LANES<=0.9, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=7]` | #1374, #1393, #1432, #1446 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1492, #1497, #1500, #1513, #1557, #1588, #1589, #1591, #1609, #1617, #1631, #1633, #1634, #1651, #1653, #1666, #1667, #1696, #1706, #1709, #1746, #1752, #1761 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 6 | #1578 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=6]` | #1496, #1522, #1525 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #1730 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #1506, #1523, #1524, #1562, #1563, #1565, #1567, #1568, #1579, #1580, #1581, #1584, #1598, #1599, #1613, #1649, #1654, #1663, #1664, #1665, #1686, #1728, #1729, #1739, #1740, #1741, #1745, #1757 | condizione ridondante × 28 |
| RHS=LOCATION, soglia 6 | #1685 `LOCATION <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #1507, #1726 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #1551 `LOCATION <- (LANES<=0.9, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1559 `LOCATION <- (ID<=2, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1640 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1560 `LOCATION <- (LANES<=0.9, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1573 `LOCATION <- (ID<=2, LANES<=0.9, LENGTH<=90, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=9) [RHS<=6]` | #1587, #1621, #1658, #1771 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1782 `LOCATION <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=5]` | #1823 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1783 `LOCATION <- (LANES<=0.9, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1873 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1851 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #1785, #1787, #1788, #1801, #1814, #1817, #1819, #1836, #1843, #1844, #1846, #1849, #1861, #1869, #1872, #1881, #1884, #1887, #1893, #1905, #1906, #1907, #1913, #1914, #1917, #1918, #1919 | condizione ridondante × 27 |
| RHS=LOCATION, soglia 5 | #1829 `LOCATION <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=5]` | #1805, #1820, #1833, #1837, #1853, #1886, #1901, #1908 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #1830 `LOCATION <- (LANES<=0.9, LENGTH<=20, REL-L<=1, RIVER<=9) [RHS<=5]` | #1816 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1874 `LOCATION <- (LANES<=0.9, LENGTH<=40, MATERIAL<=2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=5]` | #1856 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1862 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=0.9, RIVER<=1) [RHS<=5]` | #1896 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1942 `LOCATION <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=4]` | #2017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #2015 `LOCATION <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #1999 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #2070 `LOCATION <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #2044, #2069, #2086, #2130, #2142, #2156, #2161 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #2071 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=3]` | #2063, #2087, #2115, #2123 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2065 `LOCATION <- (ERECTED<=9, LENGTH<=0, RIVER<=9) [RHS<=3]` | #2138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2082 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=3]` | #2119, #2134 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2126 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #2147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #2240 `LOCATION <- (ID<=1, LENGTH<=0, REL-L<=0, RIVER<=9) [RHS<=2]` | #2185, #2197, #2220, #2228, #2242, #2243, #2250, #2254, #2261, #2271, #2276, #2295 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2394 `PURPOSE <- (TYPE<=9) [RHS<=8]` | #2397, #2398, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #2403 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #2440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2404, #2492, #2520, #2524 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2424, #2427, #2428, #2479, #2480, #2487, #2500, #2501, #2502, #2505 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2470, #2522 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2441 `PURPOSE <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=7]` | #2455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2442 `PURPOSE <- (ERECTED<=3, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=7]` | #2456, #2476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2450, #2451, #2453, #2454, #2475, #2477, #2539, #2545, #2549 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2472 `PURPOSE <- (ERECTED<=9, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=7]` | #2498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2486 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2547 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, REL-L<=9) [RHS<=7]` | #2548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 80 | #3171 `LENGTH <- (ERECTED<=0, LANES<=0.9, LOCATION<=2, PURPOSE<=6) [RHS<=80]` | #3150, #3152, #3159, #3166, #3175, #3177, #3178, #3179, #3180, #3189 | condizione ridondante × 10 |
| RHS=LENGTH, soglia 80 | #3158 `LENGTH <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4) [RHS<=80]` | #3151, #3154, #3155, #3156, #3160, #3162, #3163, #3164, #3165, #3167, #3168, #3169, #3172, #3181, #3185, #3187, #3190, #3191 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LENGTH, soglia 80 | #3170 `LENGTH <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=4, REL-L<=0) [RHS<=80]` | #3174, #3183, #3186, #3188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LENGTH, soglia 20 | #3265 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=20]` | #3211, #3212, #3220, #3221, #3232, #3233, #3237, #3240, #3242, #3244, #3246, #3247, #3248, #3250, #3252, #3253, #3255, #3256, #3257, #3262, #3263, #3266, #3267, #3268, #3269, #3270, #3271, #3274, #3277, #3280, #3281, #3282, #3287, #3288, #3298 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #3218 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=20]` | #3213, #3214, #3219, #3224, #3226, #3228, #3231, #3234, #3235, #3236, #3238, #3239, #3241, #3243, #3245, #3251, #3259, #3261, #3275, #3276, #3279, #3283, #3285, #3286, #3290, #3291, #3297 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=LENGTH, soglia 0 | #3325 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #3299, #3335, #3342, #3343, #3350, #3387, #3390, #3391, #3404, #3414, #3419 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642, #3666, #3678, #3752 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4123, #4152, #4177, #4210, #4224, #4240, #4260, #4280, #4283, #4327, #4378, #4398, #4399, #4415, #4609, #4635, #4636, #4637, #4638, #4641, #4642, #4644, #4650, #4651, #4652, #4696 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4131, #4134, #4143, #4150, #4151, #4154, #4167, #4168, #4188, #4247, #4285, #4286, #4290, #4300, #4301, #4309, #4310, #4311, #4330, #4339, #4340, #4341, #4360, #4384, #4392, #4402, #4426, #4447, #4521, #4522, #4534, #4537, #4538, #4565, #4615, #4616, #4618, #4626, #4708 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4195 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #4141, #4318, #4324, #4374, #4382, #4464, #4475, #4550, #4662, #4676, #4704, #4710 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4440 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=0]` | #4144, #4196, #4645, #4706 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4147 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4163, #4559, #4603 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4156, #4165, #4182, #4203, #4239, #4329, #4396, #4421, #4589, #4655, #4682 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4157, #4395, #4592, #4656 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4161 `CLEAR-G <- (LENGTH<=40, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #4211 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4171, #4209 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4199 `CLEAR-G <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #4179, #4180, #4227, #4403, #4405, #4549 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4189 `CLEAR-G <- (LANES<=0.9, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #4202, #4617 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4207 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4212 `CLEAR-G <- (ERECTED<=9, LENGTH<=30, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #4478, #4705, #4707 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4569 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #4226, #4532, #4535, #4536, #4614 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4263 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4680 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4265, #4604 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4336 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #4298, #4358, #4539, #4658 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4299 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4525, #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4507, #4508 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4533 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, T-OR-D<=9, TYPE<=3) [RHS<=0]` | #4321 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4531 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4326 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4331 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4383 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=2, RIVER<=9, SPAN<=5) [RHS<=0]` | #4491 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4480, #4510, #4654 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4501 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #4677 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4725 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=0]` | #4789, #4893 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4911 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4726, #4756, #5113 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5095 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=9, TYPE<=5) [RHS<=0]` | #4728, #4750, #4977, #5030, #5085, #5105, #5130 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4764 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #4729, #4851, #4882, #4930, #5024, #5068, #5180 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4730 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #5088, #5103, #5123 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #4783, #4852, #4853, #5035, #5182, #5187, #5188 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4814 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #4733, #4763, #4818, #4837, #4838, #4883, #4889, #4905, #4932, #4947, #4991, #5005, #5028, #5042, #5043, #5089, #5159, #5168, #5170 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4902 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #4738, #4765, #4973, #5010, #5111, #5148, #5161 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4740, #4903, #5162 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4743, #4839, #4840, #4992, #5014, #5015 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5181 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=2, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4742, #4897, #4962, #5114 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4804, #4805, #4810, #4849, #4886, #4894, #5196 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4757 `T-OR-D <- (ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4816 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #4760 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4762, #4768, #4833, #4943, #4949, #5001, #5053, #5081, #5175, #5194 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4766 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #4976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4773 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4779 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, SPAN<=5, TYPE<=5) [RHS<=0]` | #4958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4780, #4901, #4959, #5066 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4791 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=0]` | #4796, #4843, #4896, #4942, #5022 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4792 `T-OR-D <- (ERECTED<=7, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4871, #4908, #5012, #5044, #5112 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4793, #4961, #5078, #5079, #5080, #5191 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4862 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4797, #4885 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4952 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #4798, #4863, #4912 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4803 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #5032 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4913 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #4809, #4914, #4999, #5000, #5165, #5166 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4819 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4842, #5146 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5125 `T-OR-D <- (ERECTED<=3, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4822, #4823, #4985, #4986, #4987, #4988, #5070, #5126, #5127, #5128, #5140, #5177 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4825 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #5048 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4826 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=40) [RHS<=0]` | #5157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4835 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=7, PURPOSE<=6, REL-L<=9, TYPE<=4) [RHS<=0]` | #4974 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4891 `T-OR-D <- (ERECTED<=9, LENGTH<=90, REL-L<=0, RIVER<=9) [RHS<=0]` | #4841, #4864, #4865, #4900, #4923, #4982, #4994, #5040, #5091, #5135 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4844 `T-OR-D <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4931, #4936, #5108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4845 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #5002, #5003, #5065, #5134, #5171 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4850 `T-OR-D <- (LENGTH<=40, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4866 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4855 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=9, TYPE<=4) [RHS<=0]` | #4980, #5141 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4945, #5041 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5185 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, TYPE<=5) [RHS<=0]` | #4872, #5110, #5163, #5184 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #4873 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #4898, #5139 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #4956, #4957, #5156 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4983 `T-OR-D <- (LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=0]` | #4938, #4984, #5073, #5104, #5176, #5186 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4960 `T-OR-D <- (ERECTED<=0, ID<=1, RIVER<=9, TYPE<=4) [RHS<=0]` | #5132 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4964 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=40, LOCATION<=9) [RHS<=0]` | #5009, #5011, #5020, #5074, #5189, #5190 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4970 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #5008, #5060 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 5 | #5200 `MATERIAL <- (ERECTED<=6, LOCATION<=9) [RHS<=5]` | #5210 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5220 `MATERIAL <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5219, #5226, #5243, #5246, #5248, #5265, #5268, #5271, #5276, #5279, #5292, #5319, #5349, #5384, #5412 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5300, #5340, #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5227, #5233, #5245, #5259, #5289, #5291, #5309, #5328, #5416, #5421, #5437, #5449 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5339 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5229, #5238, #5266, #5273, #5287, #5296, #5396, #5402, #5409, #5440 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #5231 `MATERIAL <- (ERECTED<=9, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #5317, #5359, #5377, #5378, #5474 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5323 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=7, REL-L<=0) [RHS<=3]` | #5232, #5244, #5275, #5283, #5463 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5348 `MATERIAL <- (ERECTED<=9, ID<=1, LENGTH<=30) [RHS<=3]` | #5234, #5304, #5368, #5375, #5398, #5406, #5468 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #5250 `MATERIAL <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5235, #5260, #5294, #5364, #5399, #5403 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5336 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5236, #5253, #5278, #5290, #5305, #5320, #5345, #5354, #5371, #5382, #5391, #5408, #5417, #5427, #5453 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5329 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5237, #5442, #5459 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5334 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=3]` | #5239 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5467 `MATERIAL <- (ID<=1, LENGTH<=70, LOCATION<=7, SPAN<=5) [RHS<=3]` | #5241, #5264, #5277, #5281, #5313, #5358, #5376, #5397, #5407 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5242 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5247 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, RIVER<=9, SPAN<=5) [RHS<=3]` | #5286, #5388, #5389 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5310 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=9) [RHS<=3]` | #5251, #5262, #5302, #5303, #5311, #5316, #5355, #5379, #5443 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5255 `MATERIAL <- (LENGTH<=90, LOCATION<=0, PURPOSE<=7, TYPE<=6) [RHS<=3]` | #5332 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5295 `MATERIAL <- (ERECTED<=9, LENGTH<=70, REL-L<=0, RIVER<=9) [RHS<=3]` | #5263, #5370, #5448 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5274 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8, PURPOSE<=6) [RHS<=3]` | #5335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5301 `MATERIAL <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, LOCATION<=1) [RHS<=3]` | #5280, #5381 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5429, #5441 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5297, #5315, #5330, #5394, #5418 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5299, #5356, #5373, #5393, #5411, #5423, #5425, #5426, #5430, #5431, #5432, #5444 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5318, #5324, #5383, #5400, #5413 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5460 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #5308 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5322 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=30) [RHS<=3]` | #5365, #5366, #5433, #5469 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5341 `MATERIAL <- (LENGTH<=20, LOCATION<=2, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=3]` | #5438, #5439 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5419 `MATERIAL <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5343, #5346, #5369, #5372, #5386, #5401, #5422, #5447, #5454 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #5344 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5385, #5395, #5410, #5465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5455 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, T-OR-D<=9) [RHS<=3]` | #5347, #5456, #5473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5361 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #5362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5363 `MATERIAL <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, RIVER<=9, TYPE<=7) [RHS<=3]` | #5390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5367 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=9) [RHS<=3]` | #5428, #5452 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5458 `MATERIAL <- (LENGTH<=90, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #5374, #5380 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5477 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #5387 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5471 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #5420 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5721 `MATERIAL <- (ERECTED<=3, LENGTH<=10, LOCATION<=9) [RHS<=0]` | #5478, #5507, #5519, #5531, #5538, #5540, #5572, #5575, #5610, #5611, #5637, #5674, #5676, #5683, #5686, #5714, #5739, #5750, #5755, #5771, #5808, #5809, #5810, #5813, #5816, #5826, #5845, #5869, #5872, #5893, #5970, #5975, #5987, #5989, #6001, #6007 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5482 `MATERIAL <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #5508, #5521, #5555, #5576, #5612, #5623, #5677, #5693, #5698, #5706, #5731, #5820, #5870, #5931, #5933, #5948, #5991 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5486 `MATERIAL <- (LENGTH<=90, LOCATION<=0, TYPE<=4) [RHS<=0]` | #5526, #5590, #5628, #5766 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5487 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #5500, #5512, #5514, #5516, #5517, #5522, #5550, #5565, #5566, #5567, #5587, #5588, #5594, #5599, #5600, #5601, #5602, #5603, #5604, #5618, #5630, #5662, #5667, #5671, #5711, #5717, #5775, #5786, #5787, #5799, #5847, #5899, #5911, #5929, #5954, #5961, #5976, #6023, #6030 | condizione ridondante × 39 |
| RHS=MATERIAL, soglia 0 | #5949 `MATERIAL <- (ID<=1, LENGTH<=80, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5489, #5524, #5544, #5591, #5681, #5743, #5828, #5896 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5491, #5622, #5660, #5678, #5712, #5779, #5794, #5827, #5887, #5942, #5978 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5546 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #5494, #5501, #5551, #5554, #5606, #5626, #5655, #5658, #5738, #5780, #5796, #5853, #5877, #5940, #5960, #5962, #5963, #5968, #6024 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5497 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=9) [RHS<=0]` | #5513, #5515, #5520, #5598, #5675, #5702, #5720, #5789, #5815, #5818, #5910, #6000, #6004, #6034 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5498 `MATERIAL <- (ERECTED<=1, LENGTH<=90, RIVER<=9) [RHS<=0]` | #5695, #5791 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5505 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #5506, #5541, #5569, #5596, #5696, #5944, #5955 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5518 `MATERIAL <- (ERECTED<=6, LENGTH<=90, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5649, #5682, #5709, #5737, #5840, #5992 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5718 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5523, #5532, #5539, #5571, #5574, #5673, #5685, #5704, #5744, #5754, #5767, #5772, #5844, #5980, #6016 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 0 | #5548 `MATERIAL <- (ERECTED<=2, LOCATION<=4, REL-L<=0, SPAN<=3) [RHS<=0]` | #5525, #5552, #5650, #5692, #5825, #6035 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5527 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5529, #5535, #5559, #5564, #5613, #5659, #5666, #5669, #5700, #5716, #5785, #5798, #5832, #6014 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5558 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #5534, #5707, #5830 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5839 `MATERIAL <- (ERECTED<=6, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=0]` | #5536, #5614, #5710, #5925 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5561 `MATERIAL <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5542 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5547 `MATERIAL <- (ERECTED<=1, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5549 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=7, TYPE<=7) [RHS<=0]` | #5563, #5652, #5679, #5730, #5753, #5761, #5776, #5861, #5921, #5997 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5553 `MATERIAL <- (ERECTED<=5, LENGTH<=30, PURPOSE<=7, TYPE<=7) [RHS<=0]` | #5568, #5651, #5708, #5849, #5998 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5556 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #5644, #5804 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5680, #5740, #5885, #5994 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5627 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5562, #5765, #5967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5971 `MATERIAL <- (ERECTED<=3, LENGTH<=90, REL-L<=0) [RHS<=0]` | #5578, #5580, #5586, #5855, #5864, #5865, #5880, #5883, #5884, #5905, #5912, #6009, #6031 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #5585 `MATERIAL <- (ERECTED<=7, ID<=1, LENGTH<=30, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #5635, #5897 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595, #5607 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5727 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #5608, #5639, #5640, #5668, #5670, #5728, #5806, #5833, #5879, #5881, #5882, #5917, #5936, #5937, #6036 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5725 `MATERIAL <- (ERECTED<=2, LENGTH<=80, LOCATION<=9) [RHS<=0]` | #5616, #5631, #5656, #5661, #5733, #5759, #5795, #5802, #5862, #5915, #5984 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #5894 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #5617, #5645, #5648, #5657, #5701, #5732, #5758, #5793, #5801, #5857, #5874, #6003, #6005, #6020, #6021 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5888, #5890 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5621 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5663 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5736 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5641, #5983 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5822 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5643 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #5956 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5653 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, REL-L<=9, SPAN<=5) [RHS<=0]` | #5694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6039 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #5654, #5684, #5803, #5866, #5952 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5688 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5824, #5900, #5953 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5995 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5689 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5831 `MATERIAL <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=5) [RHS<=0]` | #5690, #5691, #5867, #5868, #5876, #5919, #5979, #5996 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #5699 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, PURPOSE<=6) [RHS<=0]` | #5713, #5751, #5871, #5999, #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5715 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #5873, #5913, #6002 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5719 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #5752, #5814, #5817, #5958 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5788 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=7) [RHS<=0]` | #5790, #5972 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5792 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #5800, #5851, #5854, #5856, #5909, #5959, #5965, #6006 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5973, #5981 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5823 `MATERIAL <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=0]` | #5886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5838 `MATERIAL <- (ERECTED<=6, LENGTH<=20, REL-L<=9, SPAN<=5) [RHS<=0]` | #5850, #5920, #6012 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6029 `MATERIAL <- (ERECTED<=9, LENGTH<=80, REL-L<=0, TYPE<=5) [RHS<=0]` | #5863, #5907 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5875 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=0]` | #5914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5889 `MATERIAL <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #5891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5898 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=9, SPAN<=5, TYPE<=7) [RHS<=0]` | #5957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #6015, #6033 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6037 `MATERIAL <- (LANES<=0.9, LENGTH<=40, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5923, #5928, #5938, #5977, #6010 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5924, #5993 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6068 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, TYPE<=4) [RHS<=6]` | #6040, #6053, #6069, #6090, #6092, #6105, #6122, #6125, #6126, #6143, #6144, #6153, #6167, #6168, #6176, #6177, #6183 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6061 `SPAN <- (LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=6]` | #6041, #6044, #6062 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6043 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6067 `SPAN <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=6]` | #6046, #6047, #6048, #6055, #6084, #6108, #6110, #6131, #6139, #6140, #6141, #6146, #6147, #6161, #6171, #6178 | condizione ridondante × 16 |
| RHS=SPAN, soglia 6 | #6049 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=6]` | #6057, #6179, #6182, #6187, #6203, #6213 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6054, #6089 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6156 `SPAN <- (ERECTED<=0, LOCATION<=9, TYPE<=5) [RHS<=6]` | #6056, #6091, #6096, #6097, #6104, #6124, #6142, #6170, #6175, #6207 | condizione ridondante × 10 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6077 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=6]` | #6059, #6078, #6165 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6064 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=5, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6065, #6073, #6085, #6111, #6116, #6128, #6166, #6184, #6193, #6194, #6195, #6196 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #6072 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=7, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6117, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6219 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6083 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6079 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6081 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6150, #6155, #6163 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6223 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, REL-L<=9, TYPE<=5) [RHS<=6]` | #6086, #6098, #6127, #6208, #6209 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6088, #6120 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6162 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6094 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=7, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #6134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6123 `SPAN <- (ERECTED<=6, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=6]` | #6101, #6109, #6154 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6113 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=4, T-OR-D<=9) [RHS<=6]` | #6106, #6107, #6114, #6180, #6181, #6188, #6202, #6204 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6130 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, PURPOSE<=6, REL-L<=9, RIVER<=9, TYPE<=4) [RHS<=6]` | #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6149 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=6]` | #6132, #6189, #6220 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6185 `SPAN <- (LENGTH<=90, LOCATION<=2, RIVER<=9) [RHS<=6]` | #6214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6192 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6206 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6283 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=8) [RHS<=0]` | #6235, #6238, #6244, #6249, #6262, #6267, #6275, #6279, #6314, #6325, #6340, #6365, #6387, #6420, #6423, #6442, #6445, #6462, #6472, #6475, #6520, #6524, #6545 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6497 `SPAN <- (ERECTED<=0, LOCATION<=3, TYPE<=4) [RHS<=0]` | #6236, #6239, #6246, #6252, #6263, #6268, #6273, #6278, #6280, #6289, #6313, #6317, #6333, #6345, #6364, #6373, #6388, #6406, #6422, #6433, #6447, #6463, #6466, #6471, #6476, #6488, #6492, #6495, #6499, #6518, #6525, #6526, #6546, #6547 | condizione ridondante × 34 |
| RHS=SPAN, soglia 0 | #6242 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=0]` | #6349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6243 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=9, TYPE<=6) [RHS<=0]` | #6469, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6392 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #6250, #6251, #6261, #6496, #6531, #6533 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6331 `SPAN <- (ID<=1, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #6256, #6359, #6429, #6487, #6500, #6528 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6259 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #6274, #6282, #6348, #6408, #6481 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #6410 `SPAN <- (CLEAR-G<=9, ID<=1, LENGTH<=0, LOCATION<=9) [RHS<=0]` | #6269, #6402, #6504, #6509 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6286 `SPAN <- (ID<=1, LOCATION<=0, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #6347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6383 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #6305, #6540, #6541, #6542 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6332 `SPAN <- (ERECTED<=0, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #6315, #6353, #6391, #6398, #6421, #6439, #6441, #6444, #6446, #6464, #6478, #6502, #6519, #6543, #6551 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6514 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #6321, #6371, #6440, #6482, #6503 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #6329 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #6326, #6339, #6342, #6363, #6372, #6384, #6400, #6407, #6424, #6443, #6448, #6458, #6465, #6470, #6473, #6483, #6516, #6517, #6544 | condizione ridondante × 19 |
| RHS=SPAN, soglia 0 | #6362 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #6477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6413 `SPAN <- (ERECTED<=9, LENGTH<=0, TYPE<=5) [RHS<=0]` | #6456, #6480 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6751, #6787 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6558 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=9, SPAN<=5) [RHS<=2]` | #6810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6660 `REL-L <- (ID<=1, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6559, #6738 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6560 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=7) [RHS<=2]` | #6657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6613 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6564 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=9) [RHS<=2]` | #6661, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6565 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6624, #6739 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6569, #6666, #6670, #6676, #6679, #6689, #6742 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6571 `REL-L <- (ERECTED<=9, LENGTH<=0, RIVER<=9) [RHS<=2]` | #6677, #6708, #6784, #6809 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6572 `REL-L <- (ERECTED<=5, LENGTH<=90, RIVER<=9) [RHS<=2]` | #6671, #6678, #6680, #6746 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6573 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6598, #6637 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6748 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6579, #6734 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6710 `REL-L <- (ERECTED<=3, LENGTH<=60, TYPE<=7) [RHS<=2]` | #6581, #6696, #6725, #6726, #6796 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6584 `REL-L <- (CLEAR-G<=9, ID<=2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6586 `REL-L <- (LENGTH<=10, MATERIAL<=4, SPAN<=5, TYPE<=7) [RHS<=2]` | #6622 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6786 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=9) [RHS<=2]` | #6589, #6776 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6590 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6593, #6701 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6762 `REL-L <- (ERECTED<=9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6595, #6754 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6798 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=9) [RHS<=2]` | #6597, #6727 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6599 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6600 `REL-L <- (LENGTH<=30, PURPOSE<=7, RIVER<=9, T-OR-D<=9, TYPE<=6) [RHS<=2]` | #6644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6688 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6602, #6619, #6664 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6694 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6603, #6604, #6614, #6646, #6709, #6741, #6756, #6757 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6605 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6627 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6606 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6607 `REL-L <- (ERECTED<=2, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6608 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6632 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6610 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6758 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=9, T-OR-D<=9) [RHS<=2]` | #6616, #6795 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #6778 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #6618 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6623 `REL-L <- (LENGTH<=30, LOCATION<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6697 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6765 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6626, #6685, #6761 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6633, #6635 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6768 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6636, #6759 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6642 `REL-L <- (ERECTED<=9, LENGTH<=70, RIVER<=9, SPAN<=5) [RHS<=2]` | #6791, #6792 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6648 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6649 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=2]` | #6781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6651 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6659, #6760 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6668, #6737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6669 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=2]` | #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6672 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6686 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6673 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6718, #6785, #6790 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6692 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6693 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #6713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6700 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=9, TYPE<=7) [RHS<=2]` | #6811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6707 `REL-L <- (ERECTED<=7, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6733 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6773 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6729 `REL-L <- (LANES<=0.9, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6740 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=9) [RHS<=2]` | #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6744 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6807 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6806 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6771 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6813 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #6814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6823 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #6815, #6816, #6825, #6833, #6840, #6851, #6855, #6878, #6879, #6881, #6900, #6901, #6925, #6929, #6947, #6948, #6980, #6982, #7020, #7027, #7041, #7042, #7064, #7118, #7122, #7123, #7137, #7138 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6930 `REL-L <- (LENGTH<=0, RIVER<=9, TYPE<=4) [RHS<=1]` | #6818, #6831, #6841, #6880, #6902, #6999, #7028, #7125 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6842, #6866, #6867, #7047, #7091 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #6829 `REL-L <- (ID<=1, LANES<=0.9, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #6820, #6822, #6827, #6834, #6852, #6884, #6885, #6887, #6890, #6891, #6892, #6893, #6894, #6895, #6896, #6898, #6935, #6939, #6967, #7016, #7029, #7035, #7043, #7075 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #6950 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LOCATION<=4, SPAN<=9, TYPE<=4) [RHS<=1]` | #6821, #7128 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6824 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=1]` | #7127 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6826 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #6848, #7124, #7131 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #7098 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #6835, #6836, #6985, #6988, #7101 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7099 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=7, SPAN<=5, TYPE<=5) [RHS<=1]` | #6837 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7095 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, SPAN<=9, TYPE<=4) [RHS<=1]` | #6843, #6844, #6845, #6861, #6917, #6919, #6931, #6933, #6944, #6951, #6952, #6953, #6956, #6971, #6973, #6984, #6997, #7001, #7002, #7007, #7065, #7096, #7102, #7104 | condizione ridondante × 16; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6846 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6911, #6972, #7006, #7069, #7103 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6849 `REL-L <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6863 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, PURPOSE<=5, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6857, #6858, #6864, #6937, #7044 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6872, #6954 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6860 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6941, #6955 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7058 `REL-L <- (ERECTED<=0, LOCATION<=4, SPAN<=5, T-OR-D<=9) [RHS<=1]` | #6865, #6964, #7093, #7094 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6968 `REL-L <- (ERECTED<=3, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6869, #6870, #6910, #7017, #7053, #7054, #7056, #7070, #7086, #7116 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #6873 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, RIVER<=1, TYPE<=4) [RHS<=1]` | #7022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7030 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #6875, #6876, #6989, #6990, #7031, #7107, #7108 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6877 `REL-L <- (ERECTED<=0, LANES<=0.9, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7050 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=2, SPAN<=5) [RHS<=1]` | #6888, #6889, #6970, #7008, #7135 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6994 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #6897, #6899, #6924, #7021, #7033, #7036, #7038, #7039, #7071, #7073, #7074, #7092 | condizione ridondante × 12 |
| RHS=REL-L, soglia 1 | #6904 `REL-L <- (LENGTH<=0, LOCATION<=2, SPAN<=5, TYPE<=7) [RHS<=1]` | #6905 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7097 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #6918, #6932, #6934, #6987, #7004, #7105 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6920 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #6998, #7129 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6927 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6938 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=9, PURPOSE<=5, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7023 `REL-L <- (ERECTED<=9, ID<=1, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6942, #7025 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6983 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=9, TYPE<=5) [RHS<=1]` | #6957, #6991, #7032, #7040 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7019 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #6963 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6974 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #7055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6977 `REL-L <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=1]` | #6978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7100 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #6986 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7003 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #7005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7079 `REL-L <- (ERECTED<=9, LENGTH<=70, LOCATION<=9, RIVER<=9, TYPE<=5) [RHS<=1]` | #7061, #7062 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7076 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=5, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7088 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #7089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7117 `REL-L <- (LENGTH<=20, LOCATION<=9, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7090 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7136 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #7109 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7151 `REL-L <- (LENGTH<=90, LOCATION<=0, TYPE<=4) [RHS<=0]` | #7141, #7142, #7200, #7235, #7325, #7338, #7450, #7467, #7573 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7214 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7143, #7144, #7146, #7160, #7161, #7164, #7166, #7167, #7168, #7169, #7177, #7193, #7203, #7204, #7205, #7212, #7216, #7217, #7222, #7225, #7228, #7230, #7231, #7232, #7240, #7246, #7247, #7248, #7250, #7251, #7253, #7254, #7255, #7256, #7262, #7268, #7294, #7298, #7316, #7318, #7344, #7345, #7367, #7370, #7387, #7390, #7438, #7456, #7482, #7485, #7488, #7494, #7511, #7512, #7513, #7514, #7515, #7516, #7562, #7563, #7578, #7580, #7581, #7584, #7627, #7647, #7648, #7649, #7670 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=REL-L, soglia 0 | #7148 `REL-L <- (ID<=2, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #7209, #7305, #7447, #7498, #7652 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7152 `REL-L <- (LENGTH<=20, LOCATION<=1, TYPE<=4) [RHS<=0]` | #7153, #7233, #7234, #7297, #7337, #7372, #7451, #7559, #7608, #7611, #7635, #7678 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7155 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #7159, #7188, #7189, #7207, #7208, #7348, #7349, #7396, #7428, #7429, #7470, #7471, #7522, #7523, #7631 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7472 `REL-L <- (ERECTED<=0, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #7157, #7236, #7346, #7347, #7364, #7394, #7442, #7449, #7461, #7499, #7530, #7613, #7651 | condizione ridondante × 13 |
| RHS=REL-L, soglia 0 | #7190 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #7158, #7194, #7457, #7458, #7541, #7612, #7664 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7163 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7500, #7633, #7657 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7178 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7179, #7434 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7483 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7187, #7201, #7224, #7229, #7244, #7245, #7261, #7263, #7306, #7307, #7330, #7331, #7335, #7420, #7421, #7422, #7436, #7524, #7558, #7614, #7615, #7622, #7637 | condizione ridondante × 23 |
| RHS=REL-L, soglia 0 | #7274 `REL-L <- (LENGTH<=90, LOCATION<=0, SPAN<=5, TYPE<=7) [RHS<=0]` | #7210, #7407, #7505 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #7296 `REL-L <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #7213, #7271, #7288, #7311, #7314, #7446, #7539, #7540, #7566, #7569, #7572, #7574, #7575, #7576, #7583, #7590, #7607, #7609, #7610, #7669, #7676, #7677 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7418 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=9, TYPE<=4) [RHS<=0]` | #7221, #7460 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7568 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #7226, #7312 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7567 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #7227, #7313, #7435 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #7332 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=0]` | #7265, #7486, #7495, #7617 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7393 `REL-L <- (ERECTED<=1, LENGTH<=90, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #7269, #7388, #7424, #7525, #7618, #7661 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #7354 `REL-L <- (ERECTED<=9, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #7275, #7276, #7282, #7283, #7284, #7328, #7342, #7355, #7462, #7521, #7640, #7663, #7671 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7356 `REL-L <- (ERECTED<=7, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #7308, #7327, #7341, #7484, #7487, #7518 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #7361 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7363, #7376, #7379, #7381, #7545, #7546 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #7586 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #7377 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7519, #7639 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7542 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=60, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #7543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7666 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7544, #7667 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7588 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #7550 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7605 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7688 `TYPE <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=8]` | #7696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7689 `TYPE <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=8]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7700 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=90, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #7813, #7891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7900 `TYPE <- (CLEAR-G<=9, LENGTH<=90, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #7702, #7875, #7876 | sbilanciata × 3 |
| RHS=TYPE, soglia 7 | #7794 `TYPE <- (CLEAR-G<=9, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #7703 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7836 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #7706, #7754 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7708, #7744, #7753, #7780, #7848, #7852, #7880 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7907 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #7711, #7713, #7719, #7730, #7731, #7740, #7743, #7764, #7783, #7835, #7902 | condizione ridondante × 11 |
| RHS=TYPE, soglia 7 | #7717 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #7724, #7798, #7908 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7721 `TYPE <- (ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7789, #7790 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7742 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #7725, #7847 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7728, #7825 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7797 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7735, #7795, #7812, #7845 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7810 `TYPE <- (LENGTH<=90, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #7736, #7756, #7763, #7768, #7820, #7824, #7873, #7882, #7896 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7748 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #7761, #7903 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7749, #7769, #7771, #7782, #7840 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #7750 `TYPE <- (CLEAR-G<=9, LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=7]` | #7751, #7778 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7803 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=7]` | #7752, #7765, #7849, #7850, #7851, #7878, #7886, #7887 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7808 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #7758, #7839 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7766 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7759, #7762, #7800, #7809, #7868 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7775 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7861 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7776, #7786, #7828, #7829, #7863, #7866, #7899 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7777 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7830, #7838, #7862 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7779 `TYPE <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #7833 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7792 `TYPE <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, RIVER<=9) [RHS<=7]` | #7819, #7881 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7801 `TYPE <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=9) [RHS<=7]` | #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7837 `TYPE <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #7842, #7867 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7906 `TYPE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #7843 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7858 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #7889 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7859 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7901 `TYPE <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6) [RHS<=7]` | #7871 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7884 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7885 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7910 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, MATERIAL<=4, RIVER<=9) [RHS<=6]` | #8043, #8184 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7923 `TYPE <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #8179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7924 `TYPE <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #7999, #8098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7928 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #7930, #7949, #7953, #7963, #7991, #8013, #8199 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8172 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #7933, #7934, #7942, #7981, #7986, #8023, #8045, #8076, #8081, #8097, #8110, #8162 | condizione ridondante × 12 |
| RHS=TYPE, soglia 6 | #8007 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #7935, #7968, #7996, #8009, #8071, #8146, #8155, #8166, #8175, #8186 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #8037 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=1, RIVER<=1) [RHS<=6]` | #7936, #7941, #7943, #8024, #8070, #8174, #8205 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #8116 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #7969, #7971, #7979, #8219 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #8177 `TYPE <- (ERECTED<=2, LENGTH<=60, REL-L<=1) [RHS<=6]` | #7993, #8006, #8025, #8032, #8061, #8064, #8074, #8084, #8087, #8088, #8089, #8106, #8130, #8178, #8182, #8191 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8005 `TYPE <- (ERECTED<=7, LENGTH<=70, REL-L<=1, RIVER<=1) [RHS<=6]` | #8031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8072 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, RIVER<=9) [RHS<=6]` | #8095, #8183, #8200 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8082 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=90) [RHS<=6]` | #8109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8117 `TYPE <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8167 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #8128, #8202 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #8129 `TYPE <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #8158, #8169 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8267 `TYPE <- (LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #8224, #8232, #8238, #8246, #8264, #8275, #8282, #8327, #8328 | condizione ridondante × 9 |
| RHS=TYPE, soglia 5 | #8230 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #8229, #8233, #8234, #8247, #8252, #8253, #8254, #8255, #8290, #8291, #8303, #8304, #8305, #8306, #8317, #8324 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 5 | #8262 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8256, #8263, #8332 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #8335 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=80, PURPOSE<=7, REL-L<=0, RIVER<=1) [RHS<=4]` | #8337, #8343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 4 | #8341 `TYPE <- (LANES<=0.9, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #8342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8344 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=70, MATERIAL<=4, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8436, #8560 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8881 `TYPE <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=0]` | #8345, #8346, #8358, #8360, #8366, #8393, #8394, #8395, #8452, #8453, #8454, #8474, #8486, #8509, #8528, #8556, #8557, #8603, #8604, #8613, #8614, #8642, #8649, #8666, #8668, #8669, #8674, #8686, #8706, #8709, #8712, #8713, #8743, #8774, #8840, #8850, #8852, #8853, #8856, #8862, #8885, #8903, #8923, #8924, #8937 | condizione ridondante × 45 |
| RHS=TYPE, soglia 0 | #8871 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #8347, #8503, #8634, #8707, #8746, #8788, #8789, #8916, #8951 | condizione ridondante × 9 |
| RHS=TYPE, soglia 0 | #8368 `TYPE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #8367, #8422, #8478, #8508, #8532, #8537, #8571, #8589, #8590, #8786, #8787, #8826, #8906, #8950 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8596 `TYPE <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #8374, #8375, #8597, #8857, #8863, #8933, #8934 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8412 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #8435, #8480, #8636 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #8501 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8413, #8458, #8625, #8696, #8697, #8722, #8723, #8872, #8873 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8583 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #8487, #8533, #8534, #8839 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #8524 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #8563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5199 | `MATERIAL <- (LANES<=0.9) [RHS<=5]` | 320 |
| 5206 | `MATERIAL <- (SPAN<=9) [RHS<=5]` | 444 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 53.23%; il minimo è 53.23%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6667 regole riduce il termine quadratico di circa **1.8 volte** ((8961/6667)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5967 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_3/soglia_9/rfd_potate_bridges_70_3_soglia_9.csv`
