# Potatura semantica delle RFD — bridges_70_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_70_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6630 |
| RFD rimosse | 2331 |
| Riduzione | 26.0% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6630 |
| Cluster con più di una RFD | 429 |
| Cluster da una sola RFD | 6201 |
| RFD con donor set vuoto (non fuse) | 6019 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.83x |

## Lettura del risultato

La riduzione è 26.0% (2331 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 429 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 5 regole; rappresentante scelta: #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2440 | `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=7]` | 4 | 10 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 2545 | `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | 3 | 8 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.2000) |
| 2546 | `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | 3 | 10 | 0.2000 | 0.0000 | **rappresentante** |

La regola #2440 ha 4 attributi LHS contro 3 di #2546, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 5 regole; rappresentante scelta: #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2545 | `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | 3 | 8 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.2000) |
| 2546 | `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | 3 | 10 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #2546 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #2545 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1188 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.9, MATERIAL<=4, REL-L<=9, RIVER<=1) [RHS<=9]` | #1193, #1194 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1204, #1205, #1213, #1216, #1217, #1218, #1219, #1220, #1227, #1231, #1233, #1234, #1242, #1243, #1245, #1247, #1248, #1251, #1254, #1257, #1258 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 8 | #1206 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #1215, #1238, #1256, #1259 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1228, #1255 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1239 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, ID<=1, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1229, #1240 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | #1269, #1307, #1315, #1385, #1425 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1276 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=7]` | #1270, #1286, #1413, #1469 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1383 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1275, #1277, #1280, #1323, #1372, #1448, #1451 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1342 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #1281 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1287 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1318, #1363, #1467 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1290 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=9, TYPE<=4) [RHS<=7]` | #1292, #1302, #1312, #1313, #1319, #1320, #1327, #1329, #1338, #1345, #1364, #1367, #1370, #1376, #1378, #1381, #1382, #1398, #1403, #1405, #1412, #1424, #1433, #1450, #1473 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 7 | #1309 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #1301, #1304, #1371, #1445, #1452, #1458 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #1305 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=0, RIVER<=9, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1423, #1427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1326 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=7]` | #1306 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1321 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1456 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1428 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=7]` | #1393 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1434 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #1444, #1465 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1491, #1493, #1497, #1513, #1516, #1609, #1638, #1737 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #1554 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=3, T-OR-D<=9, TYPE<=3) [RHS<=6]` | #1499, #1501, #1508, #1533, #1535, #1542, #1550, #1558, #1571, #1590, #1591, #1602, #1620, #1625, #1626, #1630, #1631, #1632, #1652, #1656, #1667, #1676, #1677, #1681, #1687, #1689, #1693, #1697, #1701, #1702, #1707, #1708, #1709, #1717, #1724, #1752, #1753, #1762, #1764 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 6 | #1684 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=6]` | #1510, #1515, #1546, #1547, #1549, #1615, #1694, #1733 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1511 `LOCATION <- (CLEAR-G<=9, ERECTED<=8, LANES<=0.9, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=6]` | #1607, #1670, #1671, #1749 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1553 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #1543, #1545, #1570, #1711 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1608 `LOCATION <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=6]` | #1544, #1688, #1747 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1664 `LOCATION <- (ERECTED<=7, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=6]` | #1548 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1569 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1619 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=6]` | #1572 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1658 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=6]` | #1587 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1617 `LOCATION <- (ID<=2, LENGTH<=20, REL-L<=1, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1748 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1641 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, ID<=1, MATERIAL<=4, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #1636, #1642 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1725 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.9, MATERIAL<=4, REL-L<=9, RIVER<=1, TYPE<=7) [RHS<=6]` | #1743, #1744, #1775 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #1851 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #1781, #1787, #1788, #1794, #1814, #1905, #1906, #1907, #1910 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #1828 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #1789, #1791, #1816, #1818 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 5 | #1804 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #1862, #1900 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1894 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=5]` | #1848, #1895 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1902 `LOCATION <- (LENGTH<=20, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=5]` | #1903, #1909, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1936 `LOCATION <- (CLEAR-G<=9, ERECTED<=8, LANES<=0.9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #1964, #2008, #2031 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #1957 `LOCATION <- (ERECTED<=7, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #2021 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #2005 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #2012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2071 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=3]` | #2054, #2060, #2063, #2079, #2115, #2120, #2143 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 3 | #2072 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=3, TYPE<=6) [RHS<=3]` | #2085, #2117, #2128, #2135, #2141, #2162 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 2 | #2247 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #2287 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2404 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=9, SPAN<=9) [RHS<=7]` | #2517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2406 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #2436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2417 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #2407, #2474 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2409 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #2419, #2452, #2510 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2442, #2465, #2496 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2412 `PURPOSE <- (ERECTED<=3, LENGTH<=90, SPAN<=5) [RHS<=7]` | #2414, #2451, #2511, #2518 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #2552 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #2413, #2439, #2519, #2553 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2418 `PURPOSE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #2421, #2431, #2432 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2428, #2462 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2426 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2470, #2522 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2551 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #2433, #2529 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2437 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=90) [RHS<=7]` | #2515 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2440, #2495, #2534, #2545 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2516 `PURPOSE <- (ID<=1, LENGTH<=40, TYPE<=5) [RHS<=7]` | #2443, #2531 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2484 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #2445 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2447 `PURPOSE <- (LENGTH<=40, LOCATION<=2, MATERIAL<=2) [RHS<=7]` | #2485 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2449 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #2453, #2539 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2456 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=9, SPAN<=9) [RHS<=7]` | #2497, #2525 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2459, #2487, #2505 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2467 `PURPOSE <- (CLEAR-G<=9, ERECTED<=2, RIVER<=9) [RHS<=7]` | #2460, #2520, #2524 | sbilanciata × 3 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2533 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2480, #2502 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2475, #2477 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2486 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2503, #2504, #2532 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 6 | #2560 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, REL-L<=0, RIVER<=9) [RHS<=6]` | #2559, #2570, #2571, #2574, #2585 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #2599 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=4]` | #2594, #2597, #2598, #2600, #2601, #2604, #2605, #2606, #2614, #2616, #2620, #2621 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2804 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #2626, #2805, #2806, #2818, #2819, #2846, #2847, #3069, #3084, #3119 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2719, #2817, #2895, #2957 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2931 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #2636, #2651, #2684, #2686, #2691, #2729, #2757, #2762, #2786, #2789, #2880, #2881, #2916, #2932, #2945, #2947, #2948, #2955, #2956, #2992, #2993, #3038, #3051, #3059, #3067, #3085, #3115, #3117, #3137, #3138 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3113 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #2637, #3142 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #2772 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #2638, #2734, #2927, #2928, #3062, #3063, #3075, #3107, #3111, #3144 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3135 `PURPOSE <- (ERECTED<=0, LENGTH<=90) [RHS<=0]` | #2645, #2664, #2833, #3074 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2823 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #2673 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2728 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=9) [RHS<=0]` | #2767, #2944 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2773 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2733 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2742 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2746, #2764, #2912, #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3102 `PURPOSE <- (ID<=1, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #2748, #2749, #2972, #3009, #3019, #3037 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #2820 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=9, TYPE<=7) [RHS<=0]` | #2951, #3108 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2832 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #3141 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #3025 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #3079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #3198 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #3192, #3194, #3195, #3196, #3197, #3199, #3200, #3201, #3202, #3203, #3204, #3205, #3206, #3207, #3208 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #3301 `LENGTH <- (ID<=1, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #3308, #3312, #3314, #3334, #3346, #3351, #3353, #3361, #3362, #3366, #3367, #3399, #3402, #3415, #3429 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #3849 `LANES <- (ERECTED<=2, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #3430, #3461, #3491, #3543, #3640, #3688, #3691, #3694, #3696, #3702, #3764, #3786, #3798, #3818, #3820, #3822, #3824, #3826, #3856, #3863, #3879, #3882, #3908, #3922, #3996 | condizione ridondante × 25 |
| RHS=LANES, soglia 0 | #3432 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=9, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3719, #3890, #3892, #3962 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3450 `LANES <- (ERECTED<=5, LENGTH<=30, SPAN<=5) [RHS<=0]` | #3435, #3451, #3473, #3493, #3512, #3551, #3552, #3553, #3594, #3601, #3604, #3607, #3609, #3621, #3650, #3653, #3654, #3669, #3690, #3693, #3695, #3699, #3705, #3707, #3732, #3733, #3734, #3735, #3737, #3745, #3749, #3751, #3767, #3797, #3817, #3819, #3821, #3823, #3825, #3851, #3852, #3859, #3864, #3866, #3895, #3909, #3911, #3924, #3935, #3936, #3942, #3944, #3964, #3965, #3966, #3981, #4016, #4031, #4032, #4053, #4054, #4055, #4056, #4057, #4065, #4066, #4067, #4068, #4117, #4118, #4119, #4120 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3475 `LANES <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #3440, #3447, #3459, #3460, #3492, #3503, #3507, #3508, #3509, #3510, #3511, #3514, #3526, #3529, #3530, #3560, #3562, #3571, #3572, #3573, #3574, #3575, #3583, #3584, #3587, #3602, #3611, #3625, #3626, #3627, #3639, #3644, #3652, #3670, #3672, #3673, #3680, #3681, #3682, #3684, #3687, #3713, #3747, #3768, #3778, #3785, #3794, #3796, #3811, #3816, #3839, #3846, #3848, #3860, #3919, #3968, #3973, #3974, #3980, #4011, #4013, #4021, #4023, #4034, #4061, #4063 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3448 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #3501, #3638, #3760, #3931, #4077, #4111 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #3449 `LANES <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #3463, #3464, #3476, #3495, #3582, #3692, #3787, #3795, #3898, #3900, #3938, #3940, #3951, #3953, #4010, #4050, #4083, #4112 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3454 `LANES <- (CLEAR-G<=9, ID<=1, LENGTH<=70, LOCATION<=4, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3515, #3516 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3717 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=3, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #3455, #3612, #3632, #3661, #3662, #3665, #3883, #3991, #3997, #4072 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3471, #3472, #3504, #3505, #3549, #3550, #3970, #4073, #4074 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #4115 `LANES <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #3474, #3494, #3518, #3600, #3615, #3668, #3703, #3730, #3746, #3750, #3792, #3897, #3899, #3901, #3910, #3939, #3950, #3952, #3954, #3992, #4024, #4030, #4040, #4059, #4071, #4105, #4106, #4113, #4114 | condizione ridondante × 29 |
| RHS=LANES, soglia 0 | #3487 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=1, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #3519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3499 `LANES <- (ERECTED<=3, LENGTH<=90, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #3533, #3586, #3595, #3603, #3606, #3608, #3610, #3622, #3629, #3636, #3651, #3689, #3704, #3706, #3784, #3800, #3854, #3862, #3865, #3880, #3907, #3913, #3934, #4025, #4109 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #3500 `LANES <- (ERECTED<=7, LENGTH<=30, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #3502, #3534, #3535, #3616, #3630, #3631, #3637, #3731, #3766, #3858, #3990, #4026, #4110 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3771 `LANES <- (ERECTED<=3, ID<=1, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #3513, #3547, #3561, #3671, #3683, #3714, #3847, #3984 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3657 `LANES <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3544, #3545, #3956 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3556 `LANES <- (ERECTED<=9, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #3570, #3827 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3613 `LANES <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=1, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3645 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3633 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3994 `LANES <- (ERECTED<=9, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #3656, #3782, #3814, #4092 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3686 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #3790, #3861, #4064 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3871 `LANES <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3720, #3723, #3774, #3893, #3948 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4116 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #3808, #3812, #3837, #3841, #3896, #3920, #3943, #3972, #4004, #4012, #4020, #4022, #4058, #4062 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #4060 `LANES <- (ERECTED<=9, LENGTH<=20, SPAN<=5, TYPE<=5) [RHS<=0]` | #3813, #3855, #3923, #4003 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3843 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #3889, #3967 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3925 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=70, MATERIAL<=2, RIVER<=9) [RHS<=0]` | #4088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4202, #4210, #4273, #4328, #4544, #4620, #4643, #4651 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4325, #4510 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4410 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=0]` | #4125, #4127, #4158, #4226, #4230, #4363, #4411, #4422, #4424, #4425, #4431, #4432, #4433, #4434, #4450, #4452, #4453, #4569, #4584, #4585, #4590, #4591, #4614, #4691 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4155, #4277, #4397, #4404, #4405, #4430, #4492, #4512, #4513, #4548, #4549, #4619, #4690 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4156, #4165, #4182, #4203, #4239, #4329, #4396, #4421, #4589, #4655, #4682 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4157, #4238, #4364, #4395, #4420, #4574, #4592, #4656, #4657 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4162 `CLEAR-G <- (LENGTH<=20, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4417, #4491, #4558 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4163, #4170, #4323, #4609, #4658, #4677 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4171, #4299, #4326, #4362, #4383, #4466, #4480, #4511, #4531, #4532, #4535, #4536, #4654 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4174 `CLEAR-G <- (LENGTH<=50, LOCATION<=9, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4209, #4543, #4577 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4177, #4240, #4378, #4398, #4399 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4439 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4235, #4465, #4478, #4707 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4247 `CLEAR-G <- (ID<=1, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4276, #4576, #4708 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4264 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4320 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4418 `CLEAR-G <- (LENGTH<=40, LOCATION<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4419, #4490, #4557, #4659 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4501 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #4679 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4660 `CLEAR-G <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4653 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4726 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4727 `T-OR-D <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4760, #4816 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4728, #4742, #4743, #4756, #4839, #4840, #4897, #4899, #4992, #5014, #5015, #5113, #5114 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #4730 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4864, #4865, #4891, #4900, #4923, #4994, #5103, #5135 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #4843, #5187 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #5164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4918 `T-OR-D <- (ERECTED<=2, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4733, #4734, #4919, #4920, #5043 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5193 `T-OR-D <- (ERECTED<=9, LENGTH<=10) [RHS<=0]` | #4735, #4766, #4866, #4966, #4976, #5056, #5153 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4736 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5026, #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4737, #4739, #4740, #4773, #4903, #5009, #5011, #5020, #5088, #5162, #5178 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4902, #4973, #5010, #5111, #5148, #5161 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4969 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #4746, #4763, #4781, #4904, #4971, #4989, #5105 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4825 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #4749, #4758, #4759, #4814, #4817, #4836, #4877, #4885, #4906, #4990, #4996, #5007, #5096, #5102, #5136, #5150, #5151, #5152 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4750 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=4, PURPOSE<=6, SPAN<=9, TYPE<=5) [RHS<=0]` | #4797, #4834 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4751 `T-OR-D <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1, SPAN<=9) [RHS<=0]` | #4752, #4753, #4769, #4857, #4859, #4932, #4946, #5005 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4757 `T-OR-D <- (ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #4898, #4974, #5051 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #5197 `T-OR-D <- (ERECTED<=2, LANES<=0.9, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #4761, #4887, #4889 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4853 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4767, #4783, #4806, #4892, #5064, #5077, #5082, #5083, #5166, #5182 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4894 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #4768, #4789, #4895, #5112 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4800 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #4770, #4832, #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5117 `T-OR-D <- (ERECTED<=3, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #4771, #4802, #4856 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4778 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LOCATION<=2, REL-L<=9) [RHS<=0]` | #4788, #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4780, #4901, #4959, #5066 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4855 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=9, TYPE<=4) [RHS<=0]` | #4782, #4815, #4820, #4970, #5030, #5106, #5145 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4939 `T-OR-D <- (CLEAR-G<=9, ERECTED<=0, LANES<=0.9, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4785, #5062 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4786 `T-OR-D <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LOCATION<=2, SPAN<=5) [RHS<=0]` | #5090 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4795 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4787, #4921, #5061 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4796 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #4896, #4933, #4982, #5075, #5091 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4803 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4805, #4861, #5004, #5032 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5124 `T-OR-D <- (ERECTED<=9, LENGTH<=30, REL-L<=1) [RHS<=0]` | #4808 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4967 `T-OR-D <- (ERECTED<=3, LENGTH<=90, TYPE<=5) [RHS<=0]` | #4822, #4823, #4985, #4986, #4987, #4988, #5070, #5125, #5126, #5127, #5128, #5140, #5177 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4835, #4945, #5041 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5143 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4837, #4883, #4905, #4991, #5076, #5122, #5131 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #5095 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=9, TYPE<=5) [RHS<=0]` | #4838 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5078 `T-OR-D <- (ERECTED<=9, LENGTH<=90, RIVER<=9, TYPE<=5) [RHS<=0]` | #4848, #4961, #5191 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4860 `T-OR-D <- (ERECTED<=4, ID<=2, LOCATION<=3, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4947, #5042, #5159 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4875 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #4862, #4884, #4954, #4960, #4997, #5038, #5107, #5115, #5132, #5138, #5169 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5163 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #4872 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4881 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #5067 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5068 `T-OR-D <- (LANES<=0.9, LENGTH<=90, REL-L<=1, TYPE<=4) [RHS<=0]` | #4882, #5069 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5100 `T-OR-D <- (ERECTED<=0, LOCATION<=3, TYPE<=5) [RHS<=0]` | #4928, #4953, #5049, #5137 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4929 `T-OR-D <- (ERECTED<=4, LOCATION<=1, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #4998, #5085, #5130, #5142, #5170 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4935 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=10) [RHS<=0]` | #5109 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5008 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #5060, #5121, #5168 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5024 `T-OR-D <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, TYPE<=4) [RHS<=0]` | #5110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5185 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, TYPE<=5) [RHS<=0]` | #5025 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5093 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #5031, #5094 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5036 `T-OR-D <- (ERECTED<=3, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5040 `T-OR-D <- (ID<=1, LENGTH<=40, REL-L<=1, RIVER<=9) [RHS<=0]` | #5123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5092 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #5149 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5200 `MATERIAL <- (ERECTED<=6, LOCATION<=9) [RHS<=5]` | #5210 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5219 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=9, SPAN<=5) [RHS<=3]` | #5246, #5313, #5344, #5394, #5395, #5397, #5398, #5410, #5465, #5467, #5468, #5469 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5256, #5270, #5272, #5340 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5230, #5240, #5339 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5266, #5274, #5296, #5402, #5409, #5429, #5440, #5441 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5310 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=9) [RHS<=3]` | #5231, #5251, #5302, #5303, #5311, #5316, #5329, #5355, #5379, #5459 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5416 `MATERIAL <- (ERECTED<=4, LENGTH<=90, REL-L<=0) [RHS<=3]` | #5232, #5242, #5244, #5249, #5260, #5275, #5284, #5294, #5295, #5314, #5318, #5331, #5352, #5372, #5434, #5463 | condizione ridondante × 16 |
| RHS=MATERIAL, soglia 3 | #5236 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=6) [RHS<=3]` | #5257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5387 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5237, #5253, #5453 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5334 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=3]` | #5239, #5287 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247, #5335, #5396 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5458 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5448 `MATERIAL <- (CLEAR-G<=9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #5263, #5370 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5268 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #5271, #5432 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5360 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5283, #5306, #5323, #5324, #5367, #5383, #5400, #5452 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5362 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #5286, #5308, #5388, #5389, #5390, #5435, #5460 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5297, #5348, #5418 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5326, #5356, #5357, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5322 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=30) [RHS<=3]` | #5407 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5330 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=70, RIVER<=9, SPAN<=5) [RHS<=3]` | #5412 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5341 `MATERIAL <- (LENGTH<=20, LOCATION<=2, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=3]` | #5438, #5439 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5417 `MATERIAL <- (ERECTED<=6, LENGTH<=50, REL-L<=0) [RHS<=3]` | #5342, #5364, #5399, #5401, #5454 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5343 `MATERIAL <- (LENGTH<=90, LOCATION<=1, REL-L<=0, TYPE<=6) [RHS<=3]` | #5351 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5393 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, REL-L<=0, SPAN<=5) [RHS<=3]` | #5345, #5346, #5373, #5411, #5425, #5426, #5427, #5430, #5431, #5444 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5462 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=7) [RHS<=3]` | #5361, #5363 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5378 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, RIVER<=9) [RHS<=3]` | #5443 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5849, #5911, #5985 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5498, #5651, #5654, #5680, #5695, #5839, #5871, #5894, #5947, #5983 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5528 `MATERIAL <- (ID<=1, LENGTH<=30, SPAN<=5, TYPE<=3) [RHS<=0]` | #5495, #5499, #5511, #5531, #5537, #5571, #5612, #5632, #5637, #5673, #5694, #5704, #5714, #5753, #5774, #5826, #5921, #5939, #6025 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #6039 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #5497, #5513, #5515, #5518, #5520, #5568, #5596, #5699, #5702, #5719, #5720, #5724, #5725, #5751, #5752, #5814, #5815, #5817, #5818, #5910, #5992, #6004, #6013 | condizione ridondante × 23 |
| RHS=MATERIAL, soglia 0 | #5551 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5500, #5501, #5529, #5586, #5614, #5688, #5824, #5851, #6029, #6030 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5506 `MATERIAL <- (ERECTED<=0, LOCATION<=9, REL-L<=0) [RHS<=0]` | #5502, #5547 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6008 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #5521, #5623, #5783, #5946, #5991 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5526 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, TYPE<=5) [RHS<=0]` | #5527, #5782, #5807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5541, #5542, #5558, #5559, #5561, #5595, #5747, #5819 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5554, #5655, #5793, #5796, #5798, #5799, #5853, #5940, #5995, #6006 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #5560 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5616 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5617, #5656, #5657, #5658, #5659, #5660, #5661, #5823, #5914, #5923, #5994, #5996, #6003, #6020, #6023 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5890, #5902, #5924, #5993 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5622 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=1, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5646, #5647, #5662, #5762, #5763, #5887 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5631 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #5626, #5758, #5779, #5907, #5963 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5696 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=0]` | #5650, #5684, #5728, #5754, #5756, #5781, #5854, #5925, #5971, #5987 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5653 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, REL-L<=9, SPAN<=5) [RHS<=0]` | #5685, #5705, #5749, #5760, #5767, #5768, #5778, #5898, #5957, #6016 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5663, #5888 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5678 `MATERIAL <- (LANES<=0.9, LENGTH<=90, REL-L<=9, SPAN<=5, TYPE<=3) [RHS<=0]` | #5827, #5856, #5899 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5731 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5740 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, REL-L<=1, TYPE<=7) [RHS<=0]` | #5900, #6033 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5746 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5973 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5889 `MATERIAL <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #5891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6094, #6134, #6174, #6190 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #6127 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6043, #6081, #6109, #6129, #6131, #6153, #6154, #6157, #6184 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6099 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #6045, #6063, #6102 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6049, #6060, #6088, #6089, #6116, #6117, #6118, #6120, #6163, #6181, #6193, #6194, #6195, #6196, #6202, #6212, #6216, #6217, #6221, #6222 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6103, #6197 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6100 `SPAN <- (LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=6]` | #6198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6130 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, PURPOSE<=6, REL-L<=9, RIVER<=9, TYPE<=4) [RHS<=6]` | #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155, #6156 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6185 `SPAN <- (LENGTH<=90, LOCATION<=2, RIVER<=9) [RHS<=6]` | #6214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6383 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #6242, #6243, #6286, #6305, #6347, #6469, #6474, #6540, #6541, #6542 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6548 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #6253, #6254, #6344, #6350, #6374, #6376, #6377, #6378, #6395, #6428, #6461, #6479 | condizione ridondante × 12 |
| RHS=REL-L, soglia 2 | #6621 `REL-L <- (LENGTH<=90, LOCATION<=0) [RHS<=2]` | #6552 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6553 `REL-L <- (CLEAR-G<=9, LENGTH<=10, RIVER<=9) [RHS<=2]` | #6745 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6744, #6751, #6769 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582, #6602, #6653, #6664 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6732 `REL-L <- (ID<=1, LANES<=0.9, MATERIAL<=4, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6557, #6574 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6558 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=9, SPAN<=5) [RHS<=2]` | #6810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6559 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6583, #6608, #6779 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6560 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=7) [RHS<=2]` | #6571, #6589, #6657, #6669 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6569, #6594, #6666, #6710, #6711, #6756 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6563 `REL-L <- (LENGTH<=40, LOCATION<=9, TYPE<=4) [RHS<=2]` | #6562, #6613, #6673, #6686, #6759, #6794, #6812 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6564 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=9) [RHS<=2]` | #6588, #6614, #6661 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6565 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6624, #6626, #6685, #6690, #6739, #6761, #6765 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699, #6774 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6567 `REL-L <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=9) [RHS<=2]` | #6808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6572, #6581, #6604, #6609, #6642, #6676, #6678, #6679, #6680, #6682, #6725, #6726, #6780, #6791, #6792 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 2 | #6573 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6598, #6636, #6637, #6768 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6580 `REL-L <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=7, TYPE<=5) [RHS<=2]` | #6577, #6629, #6649 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6579, #6667, #6781 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6584, #6693, #6705, #6713 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6585 `REL-L <- (ERECTED<=9, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6605 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6586, #6603, #6627, #6689, #6797 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6587 `REL-L <- (LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #6622, #6663, #6783 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6590 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6729, #6747 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6591 `REL-L <- (ERECTED<=9, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #6592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6593 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=2]` | #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6668, #6737, #6754 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6596 `REL-L <- (LANES<=0.9, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6672, #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6597, #6798 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6688 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #6599, #6612, #6643, #6644, #6700, #6734, #6811 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6600 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6684 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6607, #6611, #6691, #6802 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6610, #6662 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6758 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6616, #6776, #6786, #6795 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6618 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=2]` | #6620, #6772 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6623 `REL-L <- (LENGTH<=30, LOCATION<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6670, #6671, #6718, #6742 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #6677 `REL-L <- (ERECTED<=9, LENGTH<=0, LOCATION<=9) [RHS<=2]` | #6630, #6735, #6804 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6633 `REL-L <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6634, #6635, #6749, #6807 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6638 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6640 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9) [RHS<=2]` | #6665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6645 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6760 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=6, RIVER<=9) [RHS<=2]` | #6646 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647, #6771, #6806 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6652 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6675 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6658 `REL-L <- (LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=2]` | #6788 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6660 `REL-L <- (ID<=1, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6738 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6674 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9) [RHS<=2]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6721, #6790 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6692 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6694 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6707, #6708, #6709, #6733, #6784 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6697, #6715, #6773 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6719 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=9) [RHS<=2]` | #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6724, #6762, #6782 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6740, #6743, #6757, #6800 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6748 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6789 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6778 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #6813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6814 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #6796 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6940 `REL-L <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=10) [RHS<=1]` | #6815, #6816, #6822, #6823, #6825, #6826, #6835, #6840, #6845, #6848, #6849, #6852, #6855, #6863, #6878, #6881, #6884, #6887, #6898, #6924, #6929, #6933, #6950, #6967, #6980, #6993, #7038, #7039, #7044, #7097, #7131, #7132 | condizione ridondante × 27; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6994 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #6817, #6851, #6859, #6860, #6879, #6890, #6891, #6892, #6893, #6894, #6895, #6906, #6907, #6908, #6923, #6948, #6955, #6966, #6975, #7026, #7043, #7073, #7133 | condizione ridondante × 23 |
| RHS=REL-L, soglia 1 | #6818 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6819 `REL-L <- (CLEAR-G<=9, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #6842, #6867, #7091 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6820, #6821, #6833, #6857, #6858, #6864, #6897, #6917, #6918, #6932, #6938, #6944, #6956, #6973, #6987, #6998, #7001, #7002, #7003, #7037, #7061, #7065, #7076, #7101, #7104, #7105, #7128 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #6824 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=1]` | #6827, #6841, #6846, #6850, #6880, #6883, #6885, #6904, #6905, #6930, #6936, #6945, #6992, #7019, #7028, #7085, #7103 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6828 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=5, MATERIAL<=2, T-OR-D<=9) [RHS<=1]` | #6856, #6888, #6889, #6970, #7135 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6829 `REL-L <- (ID<=1, LANES<=0.9, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #6935, #7016, #7021, #7029, #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #6853 `REL-L <- (ERECTED<=0, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6830, #6832, #6865, #6877, #6916, #6949, #6957, #7010, #7032, #7130 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6839 `REL-L <- (LENGTH<=10, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6834, #6836, #6837, #6844, #6861, #6896, #6899, #6941, #6952, #6984, #7022, #7098 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6838 `REL-L <- (ERECTED<=0, LANES<=0.9, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #6914, #6921, #6981, #7024 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7111 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #6847, #6854, #6862, #6959, #6964, #7009, #7011, #7058, #7080, #7081, #7087, #7088, #7089, #7093, #7106, #7115, #7134 | condizione ridondante × 17 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6866, #7057 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6968 `REL-L <- (ERECTED<=3, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6869, #6870, #6910, #6911, #7056, #7069, #7070, #7086 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #6901 `REL-L <- (LANES<=0.9, LENGTH<=40, LOCATION<=3, RIVER<=1, TYPE<=4) [RHS<=1]` | #6872, #6873, #6947, #6954, #7041, #7042, #7064 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6875 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=7, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6876, #6989, #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6982 `REL-L <- (LANES<=0.9, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=1]` | #6900, #6925, #7020, #7027, #7090, #7117, #7118, #7122, #7123, #7124, #7137, #7138 | sbilanciata × 5; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6903 `REL-L <- (LENGTH<=10, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6931, #6934, #6942, #6953, #6979, #6988, #7023, #7096 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #6912 `REL-L <- (ERECTED<=0, ID<=1, SPAN<=5, TYPE<=5) [RHS<=1]` | #7047 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6995 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #6913, #7018, #7048, #7072 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7099 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=7, SPAN<=5, TYPE<=5) [RHS<=1]` | #6919, #6920, #6937, #6939, #6951, #6971, #6985, #6997, #7004, #7005, #7007, #7025, #7045, #7062, #7102, #7129 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7063 `REL-L <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #6946, #6963, #7046, #7060 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=REL-L, soglia 1 | #6958 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=2) [RHS<=1]` | #6974, #6976, #6996, #7033, #7071, #7079, #7082, #7083, #7084, #7094, #7119, #7120, #7121, #7140 | condizione ridondante × 14 |
| RHS=REL-L, soglia 1 | #6960 `REL-L <- (LENGTH<=90, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6978 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7139 `REL-L <- (ERECTED<=2, LENGTH<=0) [RHS<=1]` | #6965, #7013, #7014, #7015, #7112 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6983 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=9, TYPE<=5) [RHS<=1]` | #7052, #7100 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6999 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #7078, #7127 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7030 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #7031, #7107, #7108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7040 `REL-L <- (CLEAR-G<=9, ERECTED<=0, RIVER<=1, TYPE<=4) [RHS<=1]` | #7077, #7113, #7114 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7066 `REL-L <- (CLEAR-G<=9, ERECTED<=2, ID<=1, LENGTH<=60, SPAN<=5) [RHS<=1]` | #7109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7136 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #7095 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7353 `REL-L <- (ERECTED<=2, LENGTH<=80, LOCATION<=2) [RHS<=0]` | #7146, #7166, #7167, #7168, #7169, #7214, #7216, #7218, #7219, #7220, #7225, #7236, #7241, #7242, #7243, #7246, #7247, #7248, #7251, #7252, #7253, #7254, #7255, #7256, #7258, #7259, #7269, #7289, #7292, #7293, #7303, #7304, #7326, #7340, #7347, #7364, #7366, #7367, #7384, #7388, #7394, #7402, #7403, #7404, #7406, #7454, #7475, #7476, #7477, #7478, #7479, #7480, #7481, #7488, #7489, #7495, #7505, #7506, #7507, #7508, #7511, #7512, #7513, #7514, #7515, #7516, #7527, #7528, #7532, #7552, #7553, #7554, #7555, #7563, #7565, #7580, #7581, #7585, #7591, #7592, #7602, #7623, #7624, #7629, #7630, #7638, #7651 | condizione ridondante × 87 |
| RHS=REL-L, soglia 0 | #7356 `REL-L <- (ERECTED<=7, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #7149, #7150, #7160, #7161, #7162, #7164, #7171, #7174, #7177, #7179, #7196, #7205, #7230, #7264, #7275, #7276, #7279, #7282, #7283, #7284, #7299, #7327, #7362, #7408, #7409, #7426, #7437, #7462, #7519, #7631, #7639 | condizione ridondante × 31 |
| RHS=REL-L, soglia 0 | #7190 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #7155, #7158, #7159, #7188, #7189, #7207, #7208, #7396, #7470, #7471, #7612 | condizione ridondante × 11 |
| RHS=REL-L, soglia 0 | #7351 `REL-L <- (ERECTED<=1, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #7165, #7184, #7185, #7210, #7211, #7223, #7233, #7249, #7286, #7302, #7329, #7338, #7342, #7343, #7346, #7355, #7358, #7369, #7414, #7439, #7443, #7449, #7455, #7472, #7500, #7502, #7504, #7520, #7521, #7533, #7559, #7571, #7597, #7599, #7604, #7640, #7641, #7643, #7645, #7658 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #7172 `REL-L <- (ERECTED<=2, LENGTH<=20, RIVER<=9) [RHS<=0]` | #7170, #7175, #7178, #7197, #7212, #7231, #7260, #7270, #7272, #7278, #7280, #7281, #7285, #7317, #7352, #7410, #7412, #7413, #7427, #7445, #7509, #7549, #7620, #7621, #7656 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7310 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, RIVER<=9, TYPE<=5) [RHS<=0]` | #7173, #7180, #7195, #7221, #7321, #7322, #7374, #7419, #7441, #7510, #7595, #7626 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #7424 `REL-L <- (ERECTED<=0, LANES<=0.9, LOCATION<=9, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #7183, #7202 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7354 `REL-L <- (ERECTED<=9, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #7186, #7203, #7215, #7232, #7265, #7287, #7323, #7429, #7431, #7432, #7486, #7548, #7628 | condizione ridondante × 13 |
| RHS=REL-L, soglia 0 | #7261 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=6, TYPE<=4) [RHS<=0]` | #7187, #7263, #7524, #7614, #7615 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7217 `REL-L <- (ERECTED<=9, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7193, #7204, #7222, #7228, #7250, #7262, #7294, #7316, #7341, #7428, #7438, #7518, #7583, #7617, #7634 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7483 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7201, #7224, #7420, #7421, #7436 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #7271 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=0]` | #7213, #7288, #7311, #7314, #7446, #7539, #7566, #7569, #7574, #7576, #7590, #7609, #7669 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #7296 `REL-L <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #7226, #7227, #7312, #7313, #7540, #7567, #7568, #7572, #7575, #7607, #7610, #7676, #7677 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7229 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7244, #7245, #7306, #7307, #7330, #7331, #7335, #7422, #7558, #7622, #7637 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #7365 `REL-L <- (ERECTED<=2, LENGTH<=0, PURPOSE<=6) [RHS<=0]` | #7273, #7277, #7309, #7333, #7411, #7430, #7474, #7526, #7632 | condizione ridondante × 9 |
| RHS=REL-L, soglia 0 | #7308 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #7433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7440 `REL-L <- (ERECTED<=1, LENGTH<=30, TYPE<=6) [RHS<=0]` | #7328, #7337, #7360, #7378, #7417, #7466, #7473, #7501, #7503, #7531, #7541, #7564, #7596, #7598, #7642, #7644, #7657 | condizione ridondante × 17 |
| RHS=REL-L, soglia 0 | #7459 `REL-L <- (LANES<=0.9, LENGTH<=10, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #7339, #7380, #7468, #7497, #7517, #7535, #7538, #7547, #7556, #7557 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=REL-L, soglia 0 | #7361 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7393 `REL-L <- (ERECTED<=1, LENGTH<=90, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #7368, #7448, #7461, #7499, #7530, #7551, #7570, #7600, #7613, #7654, #7655, #7679 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7379 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7376, #7381, #7545, #7546 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7586 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #7377 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7405 `REL-L <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7383, #7496, #7536, #7673 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7415 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, SPAN<=5) [RHS<=0]` | #7542 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7456, #7469, #7534, #7636 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7423 `REL-L <- (CLEAR-G<=9, ERECTED<=0, LANES<=0.9, LOCATION<=9, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7577 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7482 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #7485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7484 `REL-L <- (ID<=1, LENGTH<=30, LOCATION<=2, TYPE<=7) [RHS<=0]` | #7487, #7562, #7584, #7627 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7605 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7543 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7666 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7544, #7667 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7732 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #7700, #7748, #7871 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7702, #7775, #7794, #7838, #7861, #7862, #7876, #7890 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #7708 `TYPE <- (ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=7]` | #7813, #7904 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7709 `TYPE <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=7]` | #7760, #7797, #7864 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7711 `TYPE <- (ERECTED<=2, LENGTH<=90, SPAN<=5) [RHS<=7]` | #7740, #7884, #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7712, #7714, #7734, #7768, #7773, #7789, #7790, #7792, #7842, #7893 | condizione ridondante × 10 |
| RHS=TYPE, soglia 7 | #7717 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #7721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7724 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, RIVER<=9) [RHS<=7]` | #7835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7889 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7739 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=7) [RHS<=7]` | #7736, #7874 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7798, #7870 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7907 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #7752, #7803, #7849, #7865, #7902 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #7857 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #7753, #7819 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7800 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9, PURPOSE<=6) [RHS<=7]` | #7759, #7896 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7786, #7863, #7875 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7777 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7898 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7783 `TYPE <- (ERECTED<=5, LENGTH<=90, PURPOSE<=7, REL-L<=9) [RHS<=7]` | #7888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7845 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #7795, #7802, #7812, #7820, #7834, #7869, #7892 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #7883 `TYPE <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #7804 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7814 `TYPE <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, REL-L<=9) [RHS<=7]` | #7818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7897 `TYPE <- (ERECTED<=9, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #7877 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7984 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #7911, #7916, #7917, #7939, #8073, #8202, #8206 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8015 `TYPE <- (CLEAR-G<=9, ERECTED<=6, LENGTH<=90, LOCATION<=2) [RHS<=6]` | #7915, #7932, #7964, #7966, #7974, #8059, #8128, #8144, #8192 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7918 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=6]` | #7982, #8077, #8104, #8193, #8201 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #7921, #7927, #8152 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #7923, #8017, #8036, #8056, #8151, #8156, #8157 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8079 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=3) [RHS<=6]` | #7940, #8008 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8010 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.9) [RHS<=6]` | #7942 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8007 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #7951, #7994, #8011, #8012, #8071, #8096, #8126, #8127, #8155, #8204, #8213 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7967 `TYPE <- (ERECTED<=9, LENGTH<=60, LOCATION<=9, SPAN<=5, T-OR-D<=9) [RHS<=6]` | #7973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8116 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #7969, #7971 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8029 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #7977, #8055, #8093, #8129, #8183, #8187 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7979 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=9) [RHS<=6]` | #8219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7998 `TYPE <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=90, SPAN<=5, T-OR-D<=9) [RHS<=6]` | #8101, #8103, #8147 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8034 `TYPE <- (ERECTED<=9, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #8016, #8057, #8120 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8042 `TYPE <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=6]` | #8065, #8086 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8058 `TYPE <- (ERECTED<=9, LENGTH<=60, LOCATION<=7, T-OR-D<=9) [RHS<=6]` | #8121 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8061 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=6]` | #8142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8062 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #8174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8066 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #8100 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8082 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=90) [RHS<=6]` | #8109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8217 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=4, SPAN<=5) [RHS<=6]` | #8161 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8312 `TYPE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, T-OR-D<=9) [RHS<=5]` | #8222, #8320 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8269 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #8231, #8276, #8285, #8308, #8321, #8323 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #8237 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=80, LOCATION<=2, PURPOSE<=7) [RHS<=5]` | #8261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8278 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=5]` | #8325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8329 `TYPE <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=70, T-OR-D<=9) [RHS<=5]` | #8286, #8330 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8398 `TYPE <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #8356, #8419, #8877 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #8411 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=60, LOCATION<=2, PURPOSE<=7) [RHS<=0]` | #8561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8479 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #8536, #8915 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #8954 `TYPE <- (ERECTED<=2, LENGTH<=0) [RHS<=0]` | #8581, #8644, #8714, #8724, #8729, #8816, #8891, #8939 | condizione ridondante × 8 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 438 |
| 2399 | `PURPOSE <- (CLEAR-G<=9) [RHS<=8]` | 837 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 48.39%; il minimo è 48.39%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6630 regole riduce il termine quadratico di circa **1.8 volte** ((8961/6630)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6019 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_1/soglia_9/rfd_potate_bridges_70_1_soglia_9.csv`
