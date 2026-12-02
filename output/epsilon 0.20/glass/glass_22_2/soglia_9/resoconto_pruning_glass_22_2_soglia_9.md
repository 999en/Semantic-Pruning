# Potatura semantica delle RFD — glass_22_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_22_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 8311 |
| RFD rimosse | 3337 |
| Riduzione | 28.6% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 8311 |
| Cluster con più di una RFD | 885 |
| Cluster da una sola RFD | 7426 |
| RFD con donor set vuoto (non fuse) | 6846 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.96x |

## Lettura del risultato

La riduzione è 28.6% (3337 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 885 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 2 regole; rappresentante scelta: #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10076 | `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | 3 | 164 | 0.0000 | 0.0000 | **rappresentante** |
| 10142 | `Ba <- (K<=0.9, Na<=0.7, Si<=0.5, Type<=5) [RHS<=2]` | 4 | 162 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #10142 ha 4 attributi LHS contro 3 di #10076, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 18 regole; rappresentante scelta: #8381 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8338 | `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | 5 | 4 | 0.8000 | 0.0000 | sbilanciata (somma distanze 0.8000 contro 0.2000) |
| 8381 | `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=1]` | 5 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 8386 | `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=1]` | 5 | 4 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 8976 | `Ca <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | 5 | 5 | 3.4000 | 0.2000 | sbilanciata (somma distanze 3.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #8381 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #8976 (3.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #60 `Na <- (Al<=0.5, Ca<=0, ID<=2, Si<=0.1) [RHS<=0.9]` | #11, #12, #13, #14, #24, #35, #36, #40, #46, #47, #48, #52, #53, #55, #57 | condizione ridondante × 15 |
| RHS=Na, soglia 0.9 | #15 `Na <- (ID<=7, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #16, #17, #21, #38, #61, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #30 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #18 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #44 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #22 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #41, #49 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #51 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #33 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #42 `Na <- (Al<=0.5, ID<=4, K<=0.3, Si<=0.1) [RHS<=0.9]` | #45 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #88 `Na <- (Al<=0.5, ID<=4, Mg<=0, Si<=0.1) [RHS<=0.8]` | #64 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #67, #69, #79, #91, #95 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #86 `Na <- (ID<=2, K<=0.2, Mg<=0, Si<=0.1) [RHS<=0.8]` | #73, #80, #100, #101, #105 | condizione ridondante × 5 |
| RHS=Na, soglia 0.8 | #75 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #85, #96, #103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #112 `Na <- (Al<=0, Ba<=0, Ca<=0, Si<=0.1, Type<=0) [RHS<=0.7]` | #107, #114, #122, #131, #134 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #125 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #110, #118 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #126 `Na <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #116, #120 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #166 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #135, #153, #159, #171 | condizione ridondante × 4 |
| RHS=Na, soglia 0.6 | #138 `Na <- (Al<=0.3, ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #156 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #140, #151, #157, #162 | condizione ridondante × 4 |
| RHS=Na, soglia 0.6 | #141 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=0.9, Si<=0.1) [RHS<=0.6]` | #142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #143 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #145, #146, #150, #152, #155, #160, #161, #164, #170, #175, #176 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 0.6 | #168 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #174 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #181 `Na <- (Al<=0.1, ID<=5, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #178, #179, #184, #189, #190, #192, #193, #199, #202 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Na, soglia 0.5 | #198 `Na <- (Al<=0, ID<=7, K<=0, Si<=0.1) [RHS<=0.5]` | #180, #182, #185, #186, #187, #191, #195, #204, #205, #206, #207 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.3 | #231 `Na <- (Al<=0, ID<=1, Si<=0.1) [RHS<=0.3]` | #217, #218, #219, #221, #222, #224, #227 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #388 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #275, #276, #277, #302, #310, #315, #373, #382, #383, #391, #475 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #435 `Mg <- (Al<=0.1, Ca<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #283, #285 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #452 `Mg <- (Ca<=1, ID<=1, Na<=0.7) [RHS<=0.9]` | #301, #454 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #312 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #313 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.8, Si<=0.4) [RHS<=0.9]` | #386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #381, #477 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #493 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #516, #541, #542, #549, #588, #592, #594, #609, #615, #642, #671, #672 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #651 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682, #720, #746, #758, #780 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #727, #754, #761, #788 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #750 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #712, #721, #799 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #915, #928, #1021 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1078 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1051, #1070, #1079 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1153 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1436 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1350, #1383, #1464, #1526, #1610, #1612, #1620, #1640, #1657 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1378, #1465, #1479, #1527, #1637 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1379, #1467, #1468, #1481, #1529, #1638 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1478 `Al <- (Ca<=1, ID<=9, K<=0.7, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1584, #1586 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1356 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=0.9]` | #1477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1446 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #1358, #1359, #1437, #1463, #1530, #1532, #1533, #1534, #1563, #1617, #1639, #1641, #1643, #1644, #1645 | condizione ridondante × 15 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1361, #1497, #1548, #1575, #1598, #1663 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1364 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #1656 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1365, #1367, #1376, #1569, #1571 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1470 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426, #1486, #1487, #1528, #1536, #1541, #1542 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1369, #1393, #1399, #1400, #1424, #1493, #1547, #1607 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1401, #1503, #1608 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1371 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #1594, #1664 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1372 `Al <- (ID<=9, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #1659 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382, #1432, #1561, #1621 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1384 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1511, #1540 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1395 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1425, #1453, #1674 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1430, #1455, #1491, #1589, #1609, #1635 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1591, #1649, #1665, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1406 `Al <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1409, #1412, #1414, #1441, #1442, #1444, #1509, #1552, #1623, #1624, #1628 | a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1408, #1443, #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1411, #1652 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1433 `Al <- (Ca<=1, ID<=9, K<=0, Si<=0.3) [RHS<=0.9]` | #1422, #1459, #1605 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1439 `Al <- (Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1489, #1553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1572, #1574, #1577, #1651 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1466 `Al <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1616 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1469 `Al <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1471 `Al <- (ID<=7, K<=0.9, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1476, #1544 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1474, #1614 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1475 `Al <- (ID<=7, K<=0.9, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1480, #1543 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1482 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1615 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1483 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1484 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #1485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1501 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1603 `Al <- (Ca<=1, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1505 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1521 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1671 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1512, #1611, #1613, #1677, #1678 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1554 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1520, #1525, #1585, #1587 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1531 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1539, #1562, #1564, #1565 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1557 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #1538 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1692 `Al <- (Ca<=2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #1680, #1681, #1682, #1698, #1703, #1711, #1729, #1737, #1738, #1760, #1772, #1777, #1783, #1787, #1789, #1893, #1902, #1903 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1685 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #1797, #1798, #1815 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1695 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #1687, #1844 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1688 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #1689, #1696, #1699, #1846, #1899 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1693 `Al <- (Ca<=0, ID<=9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1707, #1708 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1700, #1770, #1801, #1810, #1855, #1913, #1926 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1702 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #1763, #1870 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1704, #1814, #1820, #1852, #1888, #1905, #1915, #1927 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1722, #1735, #1790 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1712, #1723, #1724, #1733, #1734, #1736, #1762, #1791, #1792 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1715 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1891, #1908, #1912 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1726 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #1765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1732 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #1887, #1907 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1811, #1848 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1773 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #1788, #1796, #1904 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1774, #1804, #1827, #1830, #1836, #1840, #1841, #1864, #1868, #1881 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1845, #1854, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1909 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #1857 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1895 `Al <- (ID<=7, K<=0.9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1858, #1896, #1897, #1911 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1886, #1898, #1906 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1959 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #1934, #1935, #1937, #1990, #2006, #2027, #2040, #2043, #2088, #2090, #2127, #2162, #2184, #2217 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #1943 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #1958, #2001, #2123, #2151, #2183, #2204 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2023 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #1945, #2012, #2016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1954 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #2014, #2122, #2223 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2064, #2069, #2093, #2133, #2134, #2145, #2146, #2208, #2209, #2216, #2218 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #2075 `Al <- (Ca<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #1961, #1966, #1968, #2077, #2078, #2171 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1972 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1963, #1982, #2038, #2159, #2189, #2196 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #1964, #2101, #2114, #2135, #2147, #2168, #2191, #2192, #2210 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #1969 `Al <- (Ca<=2, ID<=4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2163, #2197 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1973 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2164, #2203 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2028 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #1980, #2034, #2036, #2185 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1989 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #2149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1992 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #1994, #2022 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2041 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2052, #2058, #2097, #2156, #2227 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2017, #2103, #2107, #2200, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2095 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #2019, #2021, #2098, #2154, #2170, #2225 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2024, #2109, #2195, #2211 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2100, #2155, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2092, #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2108, #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2083, #2085, #2157, #2158, #2224, #2229 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2086 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2245 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #2483, #2495, #2505, #2506, #2508, #2514 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2254 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #2259, #2286 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2256, #2258, #2288, #2370 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2310, #2312, #2314, #2399, #2420, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2402 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2267, #2268, #2404, #2456, #2481, #2482 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489, #2494 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2273 `Al <- (Ca<=0, ID<=5, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2275, #2276, #2278, #2322, #2441, #2454 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2280 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2467, #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2315, #2316, #2328 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2297, #2475, #2502, #2519, #2520, #2538 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2392 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #2305, #2393, #2433 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2390 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #2307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2308 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #2311, #2313, #2318, #2329, #2330, #2355 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.6 | #2332 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #2345, #2349, #2498 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2486 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2346, #2491, #2496 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2347 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.6]` | #2442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2348 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2359 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #2351, #2397, #2398, #2432, #2439, #2444, #2445, #2447, #2531 | condizione ridondante × 9 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2389 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2354 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #2391 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2356 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #2443 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2361 `Al <- (Ba<=0, Ca<=1, ID<=6, Mg<=0.9, Na<=0) [RHS<=0.6]` | #2465, #2509 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2409, #2512 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2577, #2609, #2717 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2740 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2586 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #2739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2587 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #2732, #2744 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2590 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #2722, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2600 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #2718, #2757, #2762 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2607 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #2623, #2629, #2654, #2687, #2689, #2727, #2729 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2632 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #2646, #2650, #2653, #2655, #2662, #2701, #2751, #2769 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2705 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Mg<=0.1, Si<=0.4) [RHS<=0.5]` | #2781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2922 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #2923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3124, #3294 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3141 `Si <- (Al<=0.8, Ca<=1, ID<=8, K<=0.2, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #3145, #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3170 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3174, #3204, #3206, #3211, #3212, #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3490, #3549, #3607 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3483 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548, #3550, #3553, #3555, #3556, #3597 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #3931 `K <- (Ba<=0, ID<=9, Mg<=0.7, Si<=0.9) [RHS<=0.9]` | #3932, #4026 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #4020 `K <- (Al<=0.5, Ca<=1, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3936, #4029 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3937, #3940, #3985, #4001 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3938, #3948, #3949 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3941 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=0.9]` | #3951, #3953, #3954, #3974, #3989, #3990, #3991 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #3963 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #3942 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3960 `K <- (Al<=0.9, Ca<=1, Mg<=0.9, Si<=0.5) [RHS<=0.9]` | #3946 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3950 `K <- (Al<=0.9, Ba<=1, Ca<=1, Na<=0.9, Si<=0.9) [RHS<=0.9]` | #3958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3957 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #4022 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4002 `K <- (Al<=0.3, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.9]` | #3959, #4008, #4013, #4014 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3965 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #3987 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3979 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=0.9]` | #3983, #3998, #4023 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #3982 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #4028 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3999 `K <- (Ca<=1, Na<=0.8, Si<=0.9, Type<=4) [RHS<=0.9]` | #4018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4000 `K <- (Ca<=1, Na<=0.9, Si<=0.5, Type<=4) [RHS<=0.9]` | #4017, #4019 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #4003 `K <- (Al<=0.9, Ca<=1, Si<=0.5, Type<=1) [RHS<=0.9]` | #4007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4004 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #4011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4005 `K <- (Al<=0.9, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #4010, #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4032, #4049, #4064, #4094, #4282 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4047 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.8]` | #4037 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4232 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.3, Type<=3) [RHS<=0.8]` | #4038 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4041, #4043, #4070, #4071, #4072, #4089, #4090, #4091, #4204, #4270 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4208, #4237 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4247 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.9) [RHS<=0.8]` | #4048, #4053, #4105 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4229 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #4051, #4059, #4197 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4058 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #4052 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4055 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.1, Type<=4) [RHS<=0.8]` | #4107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4068 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.9, Type<=1) [RHS<=0.8]` | #4069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4075 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #4271, #4272 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4168, #4238, #4249 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4135 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #4084 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4086 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #4088, #4218, #4220 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4111 `K <- (Ca<=1, ID<=7, Si<=0.9) [RHS<=0.8]` | #4087 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4092 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #4093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4130 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4099 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4112 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.5, Type<=3) [RHS<=0.8]` | #4119, #4154, #4158, #4188 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4129, #4284 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4137 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #4151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4167 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4206 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4193, #4198, #4251 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4199 `K <- (Al<=0.9, Ba<=0, Na<=0.1, Si<=0.9, Type<=3) [RHS<=0.8]` | #4200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4266 `K <- (Al<=0.9, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #4219, #4267 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4273 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #4233 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4235 `K <- (Ca<=1, Na<=0.5, Si<=0.9, Type<=4) [RHS<=0.8]` | #4254, #4255 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4260 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4274 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4261 `K <- (Ba<=2, Ca<=1, Si<=0.3) [RHS<=0.8]` | #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4285 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #4391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4286 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #4572, #4621 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4296, #4297, #4302, #4305, #4316, #4317, #4318, #4319, #4333, #4334, #4354, #4356, #4376, #4380, #4381, #4383, #4384, #4385, #4410, #4441, #4442, #4443, #4450, #4454, #4533, #4534, #4539, #4602, #4607, #4706, #4711, #4712 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=K, soglia 0.7 | #4439 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4299 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4304, #4307, #4408, #4451, #4463, #4489, #4532, #4537, #4538, #4590, #4597, #4601, #4604, #4605, #4624, #4629 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4608 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #4320, #4649, #4667, #4680, #4681, #4694, #4695, #4703 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4321 `K <- (Al<=0.6, Ba<=0, Si<=0.1, Type<=2) [RHS<=0.7]` | #4593 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4326 `K <- (Al<=0.9, Ba<=0, ID<=4, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4733 `K <- (Al<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4330, #4405, #4435, #4678, #4688 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4337 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.7]` | #4388, #4389, #4517 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4638 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #4341, #4639, #4687 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4344 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4349, #4350, #4397, #4404, #4407, #4433, #4474, #4564, #4566, #4569, #4646, #4660, #4663, #4692 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4598, #4726 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4395 `K <- (Al<=0.2, Ca<=1, Na<=0.9, Si<=0.6) [RHS<=0.7]` | #4432, #4479, #4494, #4699 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4406 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4437 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4421, #4559, #4606, #4656 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4652 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #4430 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4550 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9, Type<=0) [RHS<=0.7]` | #4431, #4622, #4623, #4625, #4633, #4650 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4679 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.4) [RHS<=0.7]` | #4434 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4448 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #4487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4449 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #4453, #4462, #4488 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4484 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #4475 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4495 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4496 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.7]` | #4497, #4600 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4592 `K <- (Al<=0.4, Ba<=0, Na<=0.8, Si<=0.2, Type<=3) [RHS<=0.7]` | #4595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4691 `K <- (Al<=0.4, Ba<=0, Ca<=2, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4626 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4640 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4647 `K <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=0.7]` | #4693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4658 `K <- (Ba<=0, Ca<=2, ID<=5, Si<=0.9, Type<=0) [RHS<=0.7]` | #4659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4702 `K <- (Ba<=2, Ca<=1, Si<=0.1) [RHS<=0.7]` | #4704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4775 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4744, #4747, #4748, #4750, #4751, #4752, #4793, #4807, #4869, #4914, #4917, #4918, #4919, #4921, #5011, #5104, #5270, #5369 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #4745, #4746, #4749, #4753, #4776, #4777, #4779, #4781, #4811, #4825, #4871, #4882, #4913, #4963, #4964, #5016, #5139, #5140, #5197, #5265, #5266, #5267, #5268, #5271, #5276, #5340, #5390, #5417, #5499 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #5030, #5353 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #4789, #4959, #5008, #5009, #5028, #5062, #5255, #5262 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4810 `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | #4902, #4904, #5070, #5072, #5256, #5258, #5310, #5312, #5314, #5320, #5321, #5323, #5424 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #4950 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4823, #5005 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4830 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4835, #4838, #4924, #4927, #4929, #4931, #5294, #5295 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4831 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #4832, #4833, #4925, #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4861, #5193 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4901 `K <- (Ba<=0, Ca<=4, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #5059, #5254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #4906, #5066 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5403 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #4939 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4954 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5453 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #4961, #5332, #5351 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5031 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #5006, #5058 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5010 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5068 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #5060 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5291 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #5293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5557 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #5561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6469 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #6460 `Ca <- (Al<=0.6) [RHS<=9]` | #6461 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #6466 `Ca <- (Mg<=0.9, Si<=0.9) [RHS<=9]` | #6468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6471 `Ca <- (Na<=0.6) [RHS<=8]` | #6474, #6477, #6479 | condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6485 `Ca <- (ID<=9, K<=0.4, Na<=0.8) [RHS<=7]` | #6486, #6487 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6540 `Ca <- (Na<=0.9, Si<=0.9, Type<=2) [RHS<=7]` | #6488, #6515, #6516, #6530 | sbilanciata × 4 |
| RHS=Ca, soglia 7 | #6492 `Ca <- (Mg<=0.9, Na<=0.6) [RHS<=7]` | #6490 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6497 `Ca <- (Ba<=0, K<=0.9, Si<=0.9) [RHS<=7]` | #6496, #6498 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6529, #6531, #6538 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #6535 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6527 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #6510 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6517 `Ca <- (Al<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6523, #6528, #6541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #6524 `Ca <- (K<=0.2, Na<=0.7) [RHS<=7]` | #6539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601, #6631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6572 `Ca <- (Al<=0.2, Si<=0.9, Type<=1) [RHS<=6]` | #6549, #6593 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6550, #6604 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6551 `Ca <- (Al<=0.9, K<=0.3, Si<=0.1) [RHS<=6]` | #6552, #6556 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6558 `Ca <- (ID<=9, K<=0.5, Si<=0.6) [RHS<=6]` | #6559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6613 `Ca <- (K<=0.9, Na<=0.9, Si<=0.8) [RHS<=6]` | #6560, #6600, #6614, #6632 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6565 `Ca <- (Al<=0.2, Ba<=0, Si<=0.9) [RHS<=6]` | #6609, #6623 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6567, #6634 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6573 `Ca <- (ID<=3, K<=0.5) [RHS<=6]` | #6574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6576, #6590, #6592, #6598, #6608 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6585 `Ca <- (Ba<=0, Na<=0.6, Si<=0.9) [RHS<=6]` | #6594, #6595, #6596, #6618 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #6633 `Ca <- (Na<=0.6, Si<=0.9, Type<=1) [RHS<=6]` | #6599, #6607, #6615 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6629 `Ca <- (Al<=0.1, Na<=0.4) [RHS<=6]` | #6603 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6624 `Ca <- (Al<=0.7, K<=0.3, Si<=0.9, Type<=4) [RHS<=6]` | #6610, #6611, #6628 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6612 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.9) [RHS<=6]` | #6627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6622 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #6626 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6637 `Ca <- (Al<=0.9, ID<=4, Na<=0.4) [RHS<=5]` | #6737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6642 `Ca <- (ID<=3, Si<=0.3) [RHS<=5]` | #6638, #6643 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6796 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #6639, #6740 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6738 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #6641, #6823 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6644, #6650, #6673, #6717, #6720, #6753, #6763, #6789, #6830 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #6645 `Ca <- (Al<=0.3, Na<=0.1, Si<=0.9) [RHS<=5]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6649 `Ca <- (Al<=0, Na<=0.9, Si<=0.9) [RHS<=5]` | #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667, #6745 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6664, #6671, #6750, #6826, #6827, #6828 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6665 `Ca <- (Mg<=0.9, Si<=0.5, Type<=2) [RHS<=5]` | #6731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6786 `Ca <- (K<=0.9, Na<=0.6, Si<=0.2) [RHS<=5]` | #6666, #6674, #6684, #6718, #6754, #6758, #6764, #6768, #6777, #6831 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 5 | #6668 `Ca <- (ID<=9, K<=0.5, Si<=0.2) [RHS<=5]` | #6723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6669 `Ca <- (ID<=9, K<=0.4, Si<=0.3) [RHS<=5]` | #6724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6705 `Ca <- (ID<=9, K<=0.1) [RHS<=5]` | #6670 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6752, #6762 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6677 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #6681, #6683 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751, #6761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6755, #6765 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6756, #6766 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6682 `Ca <- (Al<=0.5, K<=0.9, Na<=0.9, Si<=0.3) [RHS<=5]` | #6757, #6767 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6685, #6742, #6771 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688, #6693 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6689 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #6690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6703 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759, #6825 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6760, #6783, #6785, #6801, #6802 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6714 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #6779, #6787, #6832 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6747 `Ca <- (ID<=9, K<=0.4, Na<=0.7, Si<=0.9) [RHS<=5]` | #6715 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6721, #6833 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6726 `Ca <- (Al<=0.3, ID<=8, Si<=0.9) [RHS<=5]` | #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6778 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=5]` | #6781 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6780 `Ca <- (Mg<=0.4, Na<=0.4, Si<=0.9) [RHS<=5]` | #6784 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6803 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #6810 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6813, #6816 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6806 `Ca <- (Al<=0.6, ID<=4, K<=0.4) [RHS<=5]` | #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6811, #6814 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6821 `Ca <- (ID<=9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6840 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #6905, #6968, #7017 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6939 `Ca <- (K<=0.8, Mg<=0.7, Si<=0.9, Type<=4) [RHS<=4]` | #6846, #6858, #6859 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6976, #6977 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #6961 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=4]` | #6848, #6857, #6860, #6885, #6886, #6915, #6919, #6933, #6938, #6952, #6963, #6985, #6987, #7009 | sbilanciata × 8; condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6887 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #6852, #6861, #6878, #6903, #6906, #6941, #6965, #6970 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6863 `Ca <- (Al<=0.2, K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6877 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7013 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #6866, #7012 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911, #6914 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912, #6992 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6945 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #6876 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6883 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6889 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.9) [RHS<=4]` | #6930, #6981 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6892 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=4]` | #6890, #6980 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6891 `Ca <- (K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6954, #6979, #6990 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6953 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=4]` | #6896, #6899, #6955, #6991 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6898, #6962 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6900 `Ca <- (Al<=0.2, ID<=9, Si<=0.2) [RHS<=4]` | #6982 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6949 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.4, Type<=1) [RHS<=4]` | #6907 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6918 `Ca <- (Al<=0.9, ID<=9, Mg<=0.9, Na<=0.9) [RHS<=4]` | #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6964 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #6922 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6924 `Ca <- (ID<=9, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6942 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #7010 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7024, #7075, #7279, #7285 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7025 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7178, #7228, #7231, #7322, #7388, #7439, #7468 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7026, #7029, #7069, #7072, #7315 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7027 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #7316 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7272 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #7030, #7031, #7064 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7032, #7142, #7386 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7033 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #7050, #7055, #7193, #7396 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7035 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #7054, #7461 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7077, #7081, #7083, #7127, #7169, #7360, #7365, #7371, #7476 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7274, #7324, #7376, #7417, #7424, #7425 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7271, #7275 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7045, #7046 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7368 `Ca <- (Al<=0.7, K<=0.8, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7078, #7163, #7176, #7252, #7412 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7049, #7126, #7229, #7230, #7256, #7302, #7318, #7321, #7333, #7334, #7413, #7415, #7433, #7435, #7437, #7477 | condizione ridondante × 7; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7383 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #7051, #7052, #7059, #7129, #7159, #7270, #7405, #7407 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7125, #7128, #7292, #7382, #7429 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7058, #7267, #7404, #7406 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7154, #7265, #7395 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7158, #7269 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7326, #7362, #7375 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7090, #7235, #7273 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7067, #7165, #7170, #7280, #7281, #7283 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7464 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=3]` | #7068, #7167, #7171, #7174, #7175, #7177, #7180, #7278 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #7079 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7328, #7367, #7462, #7467, #7470 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7080, #7183, #7300 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7082 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7084 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #7085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7087 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #7343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7122 `Ca <- (ID<=9, Na<=0.9, Si<=0.2, Type<=0) [RHS<=3]` | #7092, #7287, #7294, #7428, #7452 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7093, #7168, #7325, #7329, #7330, #7420, #7479 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7408 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7094, #7095, #7194, #7253, #7255, #7264, #7297, #7409, #7475 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7097, #7145, #7215 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7212 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7384 `Ca <- (Ba<=0, K<=0.4, Mg<=0.9, Si<=0.1) [RHS<=3]` | #7100, #7101, #7182, #7184, #7185, #7364, #7392 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7216, #7217 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7104 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #7379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7107 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #7210, #7211 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7218 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7222, #7224, #7225 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223, #7350 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7238, #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7118 `Ca <- (Al<=0.9, ID<=3, K<=0.2, Na<=0.9) [RHS<=3]` | #7120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7288 `Ca <- (ID<=9, K<=0.2, Na<=0.8, Si<=0.9) [RHS<=3]` | #7119, #7289, #7290, #7291 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7124 `Ca <- (ID<=9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #7123, #7293, #7430 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7135 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #7137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7138 `Ca <- (Al<=0.1, K<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7203, #7204, #7348, #7450 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7363 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #7144, #7151, #7201, #7221 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7147 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7150 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #7220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7189 `Ca <- (Al<=0.1, ID<=9, Si<=0.2) [RHS<=3]` | #7155, #7266, #7402 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7156 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #7401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7157 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Si<=0.5) [RHS<=3]` | #7268, #7400, #7403 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7336, #7380, #7423, #7471 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7166, #7242, #7247, #7305, #7309, #7310, #7312, #7313, #7314, #7414, #7432 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7254 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=3]` | #7173, #7186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7179 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #7245, #7282 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7188, #7397 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7361, #7370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7205, #7206 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7219 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7233 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=3]` | #7227, #7299, #7416, #7440, #7444, #7474 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7236 `Ca <- (Al<=0.9, ID<=7, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7241, #7243, #7296, #7436 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7442 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.6) [RHS<=3]` | #7246, #7304, #7306, #7307, #7320 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7248 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #7249, #7250, #7251, #7317, #7319, #7323 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7257 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=3]` | #7480, #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7258 `Ca <- (ID<=2, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7457 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #7295 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7298 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.6, Type<=2) [RHS<=3]` | #7473 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7478 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7366 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7389, #7443 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7398 `Ca <- (Al<=0.1, ID<=9, K<=0.3, Si<=0.7) [RHS<=3]` | #7399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7458 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #7453 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7454 `Ca <- (Al<=0.5, ID<=8, Na<=0.3, Si<=0.5) [RHS<=3]` | #7455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7494 `Ca <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=2]` | #7510, #7599, #7646, #7879, #7886, #8036, #8037, #8233 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7498 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #7504, #7576, #7789, #7848, #7893, #7941, #7953, #7962 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7499, #7785, #7828, #7862, #8050, #8054, #8056, #8120, #8124, #8270 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7914 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7500, #7851, #8007, #8193 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7857 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7503, #7783, #7830, #7861, #8195 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7506, #7733, #7784, #7825, #7865, #8058, #8135, #8201 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #7890 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #7507, #7511, #7600, #8180, #8302 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8175 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #7508, #7523, #7534, #7535, #7593, #7647, #7648, #7650, #7659, #7661, #7663, #7841, #7846, #7873, #7993, #8096, #8146, #8171, #8224, #8225, #8230, #8257 | condizione ridondante × 15; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7509, #7832, #7839, #7997, #8091, #8092, #8093, #8095, #8147, #8181 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7668 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7669, #7753, #8040, #8060, #8176, #8182, #8241 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8247 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Si<=0.7) [RHS<=2]` | #7513 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8061 `Ca <- (ID<=9, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #7514, #7516, #8248 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #7524, #7660, #7931, #7932, #8229, #8256, #8301, #8321 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7525, #7529, #7662, #7743, #7818, #8231, #8250, #8307 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7531, #7532, #7618 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7538, #7877, #7888, #8185, #8296, #8300 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7815 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #7540, #7626, #7635, #8001, #8041, #8042, #8043, #8047, #8311 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7545 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #8020, #8316, #8317 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7557 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7974 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #7558, #7671, #7894 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7814 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7560, #7563, #7703, #7982, #8076, #8216, #8285 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7976 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #7570, #7603, #7807, #8314 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7564, #7683, #7719, #8073, #8150 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7566 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7700, #7716 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #7568, #7749, #7750, #7751, #7762, #8119, #8133 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #8215 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7572, #7583, #7724, #7770, #8258 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7573 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.7, Type<=5) [RHS<=2]` | #7947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7574 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #7728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8202 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #7575, #7791 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7705 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.7, Si<=0.9, Type<=0) [RHS<=2]` | #7580, #7582, #7701, #7752, #7760, #7761, #7767, #8149, #8162 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7737, #7902, #7958 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7587, #7606, #7672, #7736, #7764, #7948, #8153 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7685 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7588, #7604, #7766 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7968 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7589, #7610, #7612, #7614, #7615, #7684, #7686, #7734, #7740, #7765, #7942, #7967, #7970, #8165, #8170 | sbilanciata × 9; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #8172 `Ca <- (ID<=6, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7590, #7756, #8067 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8227 `Ca <- (Al<=0.2, ID<=9, Mg<=0.9, Si<=0.3) [RHS<=2]` | #7591, #8232, #8234 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7645 `Ca <- (Al<=0.5, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7592, #7838, #8177, #8255, #8298 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7594, #7998, #8068, #8184 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #7596, #7597, #7601, #7754, #7755, #7820, #7908, #8069, #8070, #8071 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #7605 `Ca <- (Ba<=1, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=2]` | #7602, #7694, #8154, #8166 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7959 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7608, #7609, #7679, #7680, #7681, #7682, #7690, #7763, #7960, #7961, #8167 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7611, #7675, #7739, #7742 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7613, #7692, #7741, #7768, #7966, #7969 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8104 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #7643, #7836, #7881, #7891, #7927, #7986, #8088, #8106, #8116, #8235, #8254 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7654, #7840, #7934, #7987, #7992, #8031, #8145, #8148 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7652 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7999 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7655 `Ca <- (ID<=4, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #7664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7880 `Ca <- (Al<=0.7, ID<=2, Na<=0.9, Si<=0.2) [RHS<=2]` | #7656, #7995, #8174 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7657, #8004 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8101 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #7666, #8066, #8105, #8240, #8243, #8245 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7808 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7674 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8313 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #7677, #7688, #7689, #7735, #7759, #8027, #8074, #8083, #8084, #8158, #8308 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7826 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7691, #7782, #7786, #7859, #7863, #8112, #8121, #8123, #8130, #8267 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7695 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #7769 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7702 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=3) [RHS<=2]` | #7718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #7710, #8315 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7860 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.1) [RHS<=2]` | #7707 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #7975, #8282 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7720 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.8, Type<=4) [RHS<=2]` | #8151, #8164 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8222 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7722, #7723, #7771, #7923, #7924, #8220, #8260, #8318, #8319 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7899 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #7725 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8139 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7895 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #7730, #8274 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7744, #7746, #7748, #7817, #7985 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773, #7781, #8111, #8114, #8129, #8136 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #7774, #8113, #8117, #8127, #8128, #8137 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8107 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #7775, #7776, #7778, #7790, #7805, #7866, #7943, #7945, #7950, #7951, #7972, #7973, #7981, #8028, #8052, #8053, #8082, #8110, #8125, #8132, #8155, #8204, #8205, #8207, #8263, #8265, #8309 | condizione ridondante × 23; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7852 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7777, #7779, #8264 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #7788, #7965, #8278 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7796 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #8009, #8010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7809, #8160 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8108, #8134, #8203, #8206, #8262, #8266, #8271 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7829 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7850, #8210, #8269 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7854 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #8057, #8131, #8192 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7856, #7864, #8055, #8118, #8122, #8126, #8208, #8209 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7989 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7872, #7996, #8089, #8094, #8305, #8306 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944, #7952, #7954, #8157, #8163 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7926 `Ca <- (ID<=9, K<=0.9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7929, #7990, #7991, #8090 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7930 `Ca <- (ID<=3, K<=0.6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7994 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964, #8276, #8279 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7984 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8024 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.9, Si<=0.7, Type<=3) [RHS<=2]` | #8025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8075 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #8029, #8087 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8062 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #8253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8064 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #8251 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8214 `Ca <- (Al<=0.8, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=2]` | #8078 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #8239, #8252 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8284 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.3) [RHS<=2]` | #8291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8325 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8473, #8491, #8492, #8714, #8956, #9111, #9116, #9220, #9410, #9428, #9466, #9468 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #8328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8437 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8330, #8335, #8351, #8354, #8452, #8509, #8518, #8618, #9025, #9030, #9103, #9297 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9072 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #8331, #8355, #8453, #8507, #8978 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8332, #8344, #8346, #8348, #8352, #8356, #8358, #8360, #8361, #8362, #8407, #8440, #8454, #8458, #8598, #8600, #8604, #8983, #9028, #9037, #9041, #9042, #9043 | condizione ridondante × 23 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #8336, #8337, #8347, #8377, #8383, #8384, #8390, #8404, #8414, #8455, #8597, #8657, #8663, #8667, #8685, #8687, #8688, #8692, #8693, #8980, #8997, #9002, #9031, #9096, #9097, #9102, #9104, #9105, #9106, #9175, #9177, #9178, #9179, #9228, #9261, #9263, #9264, #9266, #9295, #9322, #9323, #9333, #9334, #9357, #9358 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #8607 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8334, #8357, #8375, #8499, #8512, #8678, #9063, #9065 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8381 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8338, #8386, #8394, #8399, #8405, #8417, #8419, #8422, #8456, #8459, #8601, #8603, #8689, #8704, #8976, #9088, #9368 | condizione ridondante × 12; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8341 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #8376, #8460, #8703, #8706, #8992 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8349 `Ca <- (Al<=0.6, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #8350, #8393, #8416, #8651, #8868, #8869, #8870, #8892, #8970, #8971, #8972, #8975, #9024, #9084, #9085, #9167, #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9237 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #8363, #9374, #9380 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9384 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #8364, #9045, #9396 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8374 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8418, #8420, #8670, #8672, #8705, #9168, #9254 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8619 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #8380, #8387, #8403, #8412, #8415, #8594, #8599, #8629, #8660, #8664, #8668, #8891, #8991, #9001, #9022, #9044, #9372 | condizione ridondante × 17 |
| RHS=Ca, soglia 1 | #8617 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8382, #8429, #8431, #8433, #8494, #8511, #8522, #8523, #8524, #8525, #8621, #8680, #9007, #9023, #9029, #9061, #9062, #9073, #9095, #9107, #9170, #9172, #9180, #9231, #9240, #9243, #9265, #9373, #9382, #9394, #9397, #9398 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #8396, #8401, #8406, #8409, #8410, #8413, #8421, #8641, #8649, #8652, #8655, #8656, #8658, #8661, #8665, #8698, #8981, #8988, #8994, #8996, #9000, #9008, #9014, #9026, #9032, #9036 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #8977 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8395, #8400, #8443, #8593, #8645, #8647, #8648, #8653, #8986, #9332 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8984 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8398, #8643, #9339 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8573 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #8424 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8425 `Ca <- (Al<=0.3, Ba<=0, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #8428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8631 `Ca <- (Al<=0.1, Ba<=1, K<=0, Na<=0.1, Si<=0.6) [RHS<=1]` | #8426 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9018 `Ca <- (Ba<=1, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8439, #8595, #8605, #8624, #8701, #9019, #9038, #9039, #9371 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8993 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8441, #8442, #8444, #8447, #8596, #8602, #8623, #8625, #8635, #8979, #9003, #9004, #9338, #9370 | condizione ridondante × 8; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8445 `Ca <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8449, #8633, #8634, #8636, #8637, #8640, #9091, #9335, #9336, #9359, #9360 | sbilanciata × 7; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8626 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8446, #8627, #8639, #8644, #8662, #8666, #8669, #8671, #8673, #8674, #8690, #8711, #9090, #9233, #9234, #9361, #9364 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #8810, #8834 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8479, #8719, #8721, #8723, #8727, #8729, #8806, #8807 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8481 `Ca <- (Al<=0, Ba<=1, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8867, #9124, #9130, #9153 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #8482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8483 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #9208 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9120 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #8485, #8532, #8533, #8732, #8733, #8754, #8755, #8760, #8766, #8771, #8811, #8812, #8824, #8829, #8846, #8895, #9114, #9152, #9216, #9246 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8486 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8544, #8749 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8735 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8488, #8736, #8739, #8894, #8896 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #8796, #9219, #9247, #9316, #9467 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8495 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=0.9, Si<=0.7) [RHS<=1]` | #8710, #9009 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9390 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #8500, #8502, #8510, #9010 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8501 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8513, #8520, #8521 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8782 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #8526, #8527, #8530, #8722, #8804, #8814, #8815, #8820, #8828, #8830, #8853 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9123 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8528, #8538, #8821, #8839, #8841, #8855, #9302 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8537, #8826, #8856, #8863 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8750 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #8531, #8731, #8831, #9213, #9214 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8542 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.4, Si<=0.9, Type<=1) [RHS<=1]` | #8534, #8535 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8557 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=1]` | #8536, #8543, #8808, #8835, #9205 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8724 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #8539, #8852, #8858 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8545 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.8, Type<=1) [RHS<=1]` | #8540, #8541 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8548 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8787, #8799 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8549, #8908, #8909, #9244, #9309, #9310, #9460 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8553 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8797, #8887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9288 `Ca <- (K<=0, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=1]` | #8556, #9083, #9206, #9463 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8572, #8579, #8580, #8586, #8590, #9183, #9185, #9189, #9194 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8574 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #8717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8575, #8584 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8576 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #8585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8934 `Ca <- (K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8577, #9482 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8628 `Ca <- (ID<=5, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8630, #8676, #8677, #8694, #8702, #9298 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8700 `Ca <- (Al<=0.8, ID<=4, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8990, #8999, #9021, #9040 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #9207, #9209 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8715, #8720, #8740, #8893, #8967, #9462 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8965 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #8734, #8813, #9164, #9474 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #8741, #8753, #8817, #8822 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8746, #8779, #8897, #9125, #9133, #9134, #9143, #9159, #9306, #9317, #9470, #9471, #9473 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8772, #8840 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8751 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8756, #8761, #8765, #8776, #8845, #9126, #9146, #9147, #9156, #9282 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9142, #9304 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9426 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #8785 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8805 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=1]` | #9204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8823 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8832, #8850, #8851 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9139 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #8837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8844 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9431 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8847, #9440 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8854 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #8865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8862 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #9218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8864 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8890, #8923, #8927, #8929 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8910, #8931, #9475, #9476 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8878 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8928 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8902, #8921, #8922, #8924 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8926 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8903 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #8898, #9303 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8900 `Ca <- (Al<=0.2, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8904, #9300 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8905 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8906 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8914, #8915 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8940 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #9281, #9285 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9118 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #8941, #9249, #9286, #9421 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8974 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #9020, #9064, #9166, #9452 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9052 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #9378, #9386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9484 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9131 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=1]` | #9132, #9307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #9141, #9416 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #9163, #9315 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9211 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Si<=0.8, Type<=3) [RHS<=1]` | #9212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9230 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9232 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #9391, #9392 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9242 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #9393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9253 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #9278, #9321, #9327, #9365, #9369, #9456 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9283 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9301 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #9312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9403 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9347, #9348, #9404, #9405 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9408 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #9349 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9419 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #9351 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9913, #9988 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9952 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #9703, #9704, #9705, #9720, #9721, #9750, #9751, #9753, #9756, #9760, #9764, #9765, #9767, #9805, #9856, #9999 | condizione ridondante × 16 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9707, #9870, #9874, #9882, #9898, #9923, #9926, #9937, #9940 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #9708 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=0]` | #9709, #9711, #9712, #9742, #9857, #9858, #9869, #9872 | a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 0 | #9956 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #9773 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #10006 `Ba <- (RI<=0.9) [RHS<=3]` | #10001, #10003, #10005, #10007, #10009 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030, #10040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10156 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #10012, #10080, #10111, #10187, #10218 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10241 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #10013, #10026 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10032, #10069, #10181 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10177 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #10022, #10124, #10195, #10197, #10203, #10223 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10207 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #10023 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10031, #10041, #10063, #10103, #10120, #10182, #10198, #10222, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10028 `Ba <- (Al<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #10110, #10208 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10212 `Ba <- (Al<=0.9, Ca<=3, Mg<=0.9, Na<=0.5) [RHS<=2]` | #10033, #10211 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10034 `Ba <- (Ca<=3, Mg<=0.7, Na<=0.9, Si<=0.9) [RHS<=2]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10091, #10107, #10140 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10049 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #10036, #10084, #10094, #10159, #10190, #10214 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10037 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #10112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10038 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #10129 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10125 `Ba <- (Al<=0.2, K<=0.7, Na<=0.9, Si<=0.9) [RHS<=2]` | #10042, #10082, #10088, #10100, #10171 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043, #10044 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10045 `Ba <- (Al<=0.4, K<=0.7, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #10046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10244 `Ba <- (K<=0.1, Si<=0.9) [RHS<=2]` | #10048, #10059, #10158, #10173, #10201, #10246 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10050, #10097, #10102, #10136, #10137, #10138, #10139, #10152, #10167, #10189, #10192, #10193, #10217, #10249 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051, #10219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10113 `Ba <- (Ca<=3, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10067, #10068, #10132, #10141, #10149, #10151, #10220 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10053 `Ba <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=2]` | #10116, #10143 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086, #10126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10056, #10071, #10089 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10057 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #10085, #10133 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10209 `Ba <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=2]` | #10058, #10172, #10186, #10227 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10168 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.9) [RHS<=2]` | #10061, #10062, #10095, #10104, #10119, #10146, #10147, #10165, #10175, #10196, #10213, #10226, #10248 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10247 `Ba <- (ID<=9, Na<=0.9, Si<=0.9) [RHS<=2]` | #10064, #10066, #10160 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10072 `Ba <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.6) [RHS<=2]` | #10101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10221 `Ba <- (K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10073, #10079, #10081, #10083, #10185, #10236 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10142 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10078 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #10237, #10238 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10210, #10228 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10099, #10121, #10216 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10180 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #10105, #10106, #10184 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10204 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #10123, #10170 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10131 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #10128, #10130 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10144, #10157 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10206 `Ba <- (Al<=0.4, K<=0.1, Na<=0.9) [RHS<=2]` | #10199, #10200 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10253 `Ba <- (Al<=0.1, ID<=3, Na<=0.9) [RHS<=1]` | #10325, #10460, #10520 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10255 `Ba <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1]` | #10486, #10496, #10578, #10681, #10682 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10256, #10270, #10280, #10518, #10562, #10567, #10607 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #10257 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.9, Type<=4) [RHS<=1]` | #10273, #10292 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10264, #10383, #10390, #10413, #10414, #10548, #10573, #10639, #10671 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10268 `Ba <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10315, #10316, #10487, #10500, #10502, #10550, #10658 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10271, #10286, #10320, #10346, #10350, #10352, #10353, #10396, #10397, #10399, #10402, #10403, #10416, #10417, #10418, #10420, #10429, #10431, #10433, #10434, #10497, #10515, #10526, #10535, #10536, #10538, #10539, #10540, #10541, #10584, #10599, #10608, #10613 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10272, #10369, #10371 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10275 `Ba <- (Al<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10345, #10442, #10512, #10532, #10564, #10581 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10277, #10625 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10528 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10597, #10630, #10632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10663 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #10282, #10294, #10473, #10612, #10659 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10440 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.9, Si<=0.4) [RHS<=1]` | #10284, #10391 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10291, #10321, #10330, #10425, #10447, #10507, #10605, #10688 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10393 `Ba <- (Ca<=1, K<=0.4, Mg<=0.7, Si<=0.9) [RHS<=1]` | #10288, #10444 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10289, #10290, #10372, #10375, #10382, #10450, #10519, #10685, #10687 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10293, #10354, #10503, #10611 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10506 `Ba <- (Al<=0.9, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10296, #10305, #10329, #10334, #10511, #10618, #10660, #10661 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10509 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10297, #10304, #10306, #10472 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10514 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #10299, #10347, #10348, #10351, #10395, #10398, #10419, #10421, #10422, #10423, #10424, #10430, #10435, #10436, #10498, #10499, #10517, #10537, #10542, #10570, #10572, #10583, #10586, #10587, #10588, #10600, #10601, #10610, #10615, #10643, #10666, #10667, #10668, #10669 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10322, #10361, #10365, #10412, #10621, #10652, #10653 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #10303 `Ba <- (Ca<=2, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10373, #10686, #10689 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10311, #10362, #10462, #10555, #10640, #10649 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10312 `Ba <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10314, #10326, #10366, #10457, #10458, #10459, #10461, #10464, #10683 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10317 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #10529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10642 `Ba <- (Ca<=1, ID<=7, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10323, #10428, #10546 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10579 `Ba <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=1]` | #10324, #10453, #10456, #10563, #10602, #10603, #10656 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10332 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #10333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10335 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #10349, #10370, #10437, #10513, #10534, #10566, #10585, #10592, #10627, #10628, #10645, #10648 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10631 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10342 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #10344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10343 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #10426 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10623 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=1]` | #10355 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10360 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10359 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10363, #10367, #10463, #10465, #10466, #10470, #10522, #10523 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10471, #10557 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10387, #10633 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493, #10554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10527 `Ba <- (Ca<=2, Mg<=0.9, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10561, #10606, #10622 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10400, #10401, #10404, #10427, #10543 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10591, #10677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10409, #10449 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10451 `Ba <- (Al<=0.1, ID<=9, K<=0.2) [RHS<=1]` | #10411, #10521 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10604, #10657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10476, #10654 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10468, #10559, #10655 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10469 `Ba <- (Al<=0.8, ID<=7, Na<=0.6, Si<=0.3) [RHS<=1]` | #10501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10474 `Ba <- (Al<=0.7, Ca<=1, ID<=9, Si<=0.5) [RHS<=1]` | #10475, #10480 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10552 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10624 `Ba <- (Al<=0, Ca<=4, K<=0.3, Type<=0) [RHS<=1]` | #10626, #10644 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10641 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #10651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10694, #10708, #10812, #10859, #10918 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10863 `Ba <- (Al<=0.3, ID<=2, K<=0.9, Si<=0.1) [RHS<=0]` | #10695, #10764, #10765, #10766, #10767, #10770, #10848, #10913, #10928 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10754 `Ba <- (Al<=0.3, ID<=6, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10696, #10755, #10769, #10800, #10801, #10847, #10903 | sbilanciata × 7 |
| RHS=Ba, soglia 0 | #10704 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #10712, #10716, #10720, #10727, #10762, #10774, #10775, #10776, #10778, #10781, #10782, #10787, #10789, #10796, #10816, #10840, #10842, #10861, #10866, #10871, #10873, #10916, #10930 | condizione ridondante × 23 |
| RHS=Ba, soglia 0 | #10739 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Type<=0) [RHS<=0]` | #10707, #10773, #10809, #10817, #10821, #10924, #10931 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10713 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #10777, #10872, #10879 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10730 `Ba <- (Al<=0.1, ID<=9, K<=0, Na<=0.9) [RHS<=0]` | #10819, #10836 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10744 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #10852 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10752 `Ba <- (Al<=0.2, ID<=8, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10753, #10768, #10798, #10799, #10846 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #10756 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.8, Si<=0.8) [RHS<=0]` | #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10914 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #10757, #10802 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10761 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10818, #10929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10926 `Ba <- (Al<=0.1, Ca<=1, ID<=9, Si<=0.1) [RHS<=0]` | #10849 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10897 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #10862, #10890, #10895, #10933 | condizione ridondante × 4 |
| RHS=Fe, soglia 1 | #10937 `Fe <- (Ca<=9) [RHS<=1]` | #10936, #10938, #10939, #10940, #10941, #10943 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11054 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10960 `Fe <- (Mg<=0.9, Si<=0.1, Type<=2) [RHS<=0]` | #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #11136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #10963, #10988, #10994, #10995, #11003, #11004, #11005, #11006, #11062, #11063, #11071, #11100, #11102, #11110, #11131, #11132, #11165 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10964 `Fe <- (ID<=1, Na<=0.4) [RHS<=0]` | #11069, #11090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #10972, #10980, #10992, #11010, #11121, #11150 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #10979, #11049 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11057 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #10986, #11070, #11073, #11079, #11138, #11151 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #10991, #11009, #11074, #11120, #11134, #11137, #11139 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #11093 `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | #10993, #11065, #11130, #11164 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11025 `Fe <- (K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #11026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #11122 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11064 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #11066, #11129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11076, #11123, #11124, #11125, #11126, #11155, #11157 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11089 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #11101, #11154 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11109 `Fe <- (ID<=5, K<=0.9, Na<=0.3) [RHS<=0]` | #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11118 `Fe <- (Mg<=0.1, Si<=0.9) [RHS<=0]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11149 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #11168 `Type <- (Mg<=0.9) [RHS<=6]` | #11170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11174 `Type <- (RI<=0.9) [RHS<=6]` | #11169, #11171, #11173, #11175, #11176 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #11183 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #11177, #11179, #11185, #11188, #11191 | condizione ridondante × 5 |
| RHS=Type, soglia 5 | #11189 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #11178, #11180, #11187, #11192 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 4 | #11203 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #11196, #11199, #11205, #11208 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #11201 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #11206, #11209, #11212 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #11223 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #11220, #11221, #11229, #11234, #11238, #11247, #11255, #11257, #11258, #11260, #11261, #11262, #11271, #11281, #11283, #11288, #11289, #11290, #11292 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #11245 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #11274 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11387 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #11294, #11295, #11302, #11313, #11326, #11388, #11401 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11365 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #11296, #11297, #11307, #11310, #11315, #11327, #11331, #11335, #11357, #11369, #11389, #11407 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11330, #11349, #11354, #11372, #11375, #11377, #11395, #11397 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11309, #11350, #11376, #11396 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11301, #11312, #11321, #11325, #11339, #11348, #11386, #11398, #11399, #11408 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11336, #11347, #11390 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11320 `Type <- (ID<=2, Si<=0.9) [RHS<=1]` | #11311, #11324, #11356, #11364, #11379, #11385 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #11316 `Type <- (ID<=9, K<=0.9, Na<=0) [RHS<=1]` | #11328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11317 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #11334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11338, #11344, #11346, #11362, #11370, #11373, #11383, #11384, #11392, #11394, #11400, #11404 | condizione ridondante × 10; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11342, #11358, #11366, #11378 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371, #11374 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11345, #11393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11381, #11382, #11410 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11352 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #11402 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11507, #11535, #11550, #11553, #11558, #11562, #11567, #11591, #11607, #11617, #11633, #11639 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11414 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #11536, #11551, #11634 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11419, #11538, #11554, #11557, #11563, #11635, #11638, #11641 | a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Type, soglia 0 | #11417 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #11555, #11636, #11642 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11631 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #11420, #11422, #11500 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11444 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #11421, #11473, #11474, #11532, #11546, #11548, #11602, #11603, #11604 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11423, #11435, #11451, #11522 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11426 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11434, #11450, #11525, #11527 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11512 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #11428, #11436, #11442, #11443, #11452, #11453, #11457, #11510, #11523, #11530, #11537, #11549, #11605, #11624, #11627, #11628 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11429 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11437, #11454, #11528 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11447 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.9) [RHS<=0]` | #11508, #11621, #11623 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11613 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #11448, #11490 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11449 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=0.9) [RHS<=0]` | #11509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11618 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #11489 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11521 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11566, #11626 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11569 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10004 | `Ba <- (Si<=0.9) [RHS<=3]` | 467 |
| 10007 | `Ba <- (Fe<=9) [RHS<=3]` | 630 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 74.36%; il minimo è 74.36%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 8311 regole riduce il termine quadratico di circa **2.0 volte** ((11648/8311)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6846 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_2/soglia_9/rfd_potate_glass_22_2_soglia_9.csv`
