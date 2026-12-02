# Potatura semantica delle RFD — glass_43_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_43_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 7925 |
| RFD rimosse | 3723 |
| Riduzione | 32.0% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 7925 |
| Cluster con più di una RFD | 1069 |
| Cluster da una sola RFD | 6856 |
| RFD con donor set vuoto (non fuse) | 6214 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.16x |

## Lettura del risultato

La riduzione è 32.0% (3723 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1069 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=9. Cluster di 6 regole; rappresentante scelta: #6459 `Ca <- (Type<=2) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6459 | `Ca <- (Type<=2) [RHS<=9]` | 1 | 156 | 0.2588 | 0.0000 | **rappresentante** |
| 6460 | `Ca <- (Al<=0.6) [RHS<=9]` | 1 | 162 | 0.7491 | 0.1419 | sbilanciata (somma distanze 0.7491 contro 0.2588) |
| 6463 | `Ca <- (K<=0.9, Type<=3) [RHS<=9]` | 2 | 155 | 0.2604 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #6463 ha 2 attributi LHS contro 1 di #6459, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=0. Cluster di 12 regole; rappresentante scelta: #10696 `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10696 | `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | 5 | 6 | 0.3333 | 0.0000 | **rappresentante** |
| 10757 | `Ba <- (Al<=0.3, ID<=5, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | 5 | 5 | 1.6667 | 0.1667 | sbilanciata (somma distanze 1.6667 contro 0.3333) |
| 10802 | `Ba <- (Al<=0.3, Ca<=4, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | 5 | 5 | 1.6667 | 0.1667 | sbilanciata (somma distanze 1.6667 contro 0.3333) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #10696 ha la somma di distanze minima (0.3333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #10757 (1.6667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #30 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #15, #16, #17, #18, #21, #38, #41 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #25 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #44 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #42 `Na <- (Al<=0.5, ID<=4, K<=0.3, Si<=0.1) [RHS<=0.9]` | #45 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #61 `Na <- (Al<=0.3, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #95 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #67 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #69, #79, #91 | condizione ridondante × 3 |
| RHS=Na, soglia 0.7 | #124 `Na <- (Al<=0.1, ID<=8, Si<=0) [RHS<=0.7]` | #108, #119, #120, #123, #132, #133 | condizione ridondante × 6 |
| RHS=Na, soglia 0.6 | #156 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #137, #138, #139, #140, #151, #152, #157, #158, #162, #171, #173 | condizione ridondante × 11 |
| RHS=Na, soglia 0.5 | #183 `Na <- (Al<=0.1, ID<=9, K<=0.1, Mg<=0.1, Si<=0) [RHS<=0.5]` | #184, #185, #186, #192, #206 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 0.4 | #211 `Na <- (Al<=0.1, ID<=9, Mg<=0, Si<=0) [RHS<=0.4]` | #209 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #229 `Na <- (Al<=0.1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #220 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #291 `Mg <- (Al<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.9) [RHS<=0.9]` | #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #454 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #493 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #594, #615, #667, #672 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #614, #650, #651, #652, #671 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.8 | #542 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #516, #549, #588, #592, #609, #642, #674 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #552 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #525, #566, #587, #653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #723 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #720, #745, #746, #758, #780, #782, #783 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.7 | #722 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #731, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1365, #1367, #1464, #1483, #1526, #1538, #1620, #1640 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1479, #1527, #1637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1379, #1467, #1468, #1481, #1529, #1638 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1478, #1586, #1587 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1356, #1477, #1584 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1596 `Al <- (ID<=4, K<=0.9, Na<=0.1) [RHS<=0.9]` | #1360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1498, #1559, #1568, #1648, #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1528 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426, #1531, #1536, #1539, #1565 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1400, #1424, #1493, #1547 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1461 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #1369, #1386, #1399, #1420, #1421, #1496, #1502, #1590, #1604, #1607, #1636 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1395, #1401, #1425, #1608 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1436 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1372, #1439, #1489, #1610, #1657 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1485 `Al <- (Ba<=0, ID<=8, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374, #1469, #1535 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1471 `Al <- (ID<=7, K<=0.9, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1376, #1482, #1544 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1378 `Al <- (ID<=2, K<=0.4, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1465 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1384, #1511, #1540, #1566, #1659 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1389 `Al <- (Ca<=0, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=0.9]` | #1394, #1673 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1405, #1430, #1455, #1491, #1589, #1609, #1635 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1398 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #1404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1665 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1412, #1444, #1552, #1572, #1628 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1564 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #1427, #1562, #1622 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1453 `Al <- (Ca<=1, K<=0, Mg<=0.9, Si<=0.2) [RHS<=0.9]` | #1503, #1674 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1466 `Al <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1616 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1470 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1486, #1487, #1541, #1542 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1614 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1473 `Al <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1476 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1474, #1615 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1488 `Al <- (Ba<=0, Ca<=0, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1497 `Al <- (Na<=0, Si<=0.9, Type<=0) [RHS<=0.9]` | #1548, #1575 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1603 `Al <- (Ca<=1, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1505 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1506 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #1521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1581 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1512, #1580, #1646, #1677, #1678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1554, #1557 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1585 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1569 `Al <- (Ca<=1, ID<=9, K<=0.5, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1611, #1613, #1671 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1612, #1658 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1737 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #1682, #1760, #1789 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1688 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #1690, #1696, #1699, #1846, #1899 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1702 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #1732, #1763, #1870, #1887, #1907 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1704, #1811, #1847, #1848, #1873, #1886, #1888, #1898, #1905, #1906 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1715, #1722, #1735, #1790, #1891, #1908, #1912 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1712, #1724, #1734, #1792, #1892, #1896, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1723, #1733, #1736, #1762, #1791, #1858, #1894, #1895, #1897, #1909, #1911 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1881 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #1718, #1721, #1742, #1774, #1775, #1776, #1778, #1816, #1836, #1838, #1839, #1842, #1843, #1864, #1866, #1867, #1885, #1900 | condizione ridondante × 18 |
| RHS=Al, soglia 0.8 | #1880 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #1725, #1728, #1766, #1769 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #1726 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #1765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1853, #1916, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1764, #1845, #1854, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1770, #1810, #1926 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1794 `Al <- (Ca<=2, K<=0, Mg<=0.9, Na<=0) [RHS<=0.8]` | #1818, #1884 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1913 `Al <- (Ba<=1, ID<=9, Na<=0, Si<=0.9) [RHS<=0.8]` | #1801 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1804, #1827, #1830, #1840, #1841, #1868 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1820 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #1852, #1915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1831 `Al <- (Ca<=1, K<=0, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #1925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #1937, #2006 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1945, #2016, #2023, #2083, #2085, #2105, #2157, #2158, #2224, #2229 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #1949 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1954 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #2014, #2122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1955 `Al <- (Ba<=1, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.7]` | #2081, #2142, #2206 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2133, #2134 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1957 `Al <- (Ba<=0, ID<=2, K<=0.3, Na<=0.2) [RHS<=0.7]` | #1963, #1972, #1973, #1982, #2038, #2071, #2106, #2159, #2164, #2189, #2196, #2203, #2212 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1971, #1981, #2037, #2144, #2167, #2187, #2188 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #1964, #2052, #2053, #2058, #2097, #2100, #2135, #2147, #2155, #2156, #2168, #2191, #2192, #2227 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #1965 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2165, #2193, #2202 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #2092 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #1969, #2163, #2195 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1989 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #2149, #2223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2153 `Al <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1992, #1994, #2022 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2041 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111, #2114 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2012 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2013, #2024, #2109, #2112, #2211 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2099 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2015 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2018, #2086, #2104 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2032 `Al <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143, #2198 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2044 `Al <- (Ca<=0, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #2115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #2054, #2148, #2169, #2194 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2209 `Al <- (Ba<=0, ID<=9, Na<=0, Si<=0.8) [RHS<=0.7]` | #2064, #2216 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2108, #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2103, #2107, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #2101, #2210 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2138 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #2150, #2166, #2201 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2145 `Al <- (Ba<=0, Ca<=2, ID<=9, Na<=0, Type<=0) [RHS<=0.7]` | #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2448 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #2235, #2291, #2294, #2333, #2335, #2341 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2239, #2240, #2292 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2254, #2259, #2286, #2409, #2512 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2256, #2258, #2272, #2288, #2370, #2381, #2408, #2519 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2297, #2310, #2312, #2314, #2399, #2420, #2475, #2502, #2538, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2266 `Al <- (Ba<=0, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.6]` | #2437, #2525 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2267 `Al <- (Ca<=2, ID<=4, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2268, #2348, #2356, #2443, #2456, #2481, #2482, #2501, #2503, #2504, #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2287 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #2271, #2280, #2307, #2347, #2353, #2388, #2389, #2390, #2442, #2460, #2467, #2484, #2486, #2489, #2491, #2494, #2497, #2510, #2511 | condizione ridondante × 19 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2315, #2316, #2328, #2354, #2382, #2391, #2402, #2404, #2407, #2521 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2350, #2446, #2472, #2500, #2513, #2539 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2308 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #2329, #2355, #2526, #2528 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2474, #2541 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2493 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2346, #2440, #2496 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2631 `Al <- (Ba<=0, Mg<=0.7, Na<=0.1, Si<=0, Type<=0) [RHS<=0.5]` | #2550 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2577, #2580, #2587, #2609, #2624, #2649, #2670, #2690, #2698, #2702, #2705, #2709, #2720, #2730, #2732, #2737, #2742, #2744, #2749, #2758, #2761, #2767, #2781, #2783, #2784 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2740 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2586 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #2590, #2651, #2717, #2722, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #2623 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.1, Si<=0.9) [RHS<=0.5]` | #2629, #2654, #2770, #2775 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2768 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2674, #2743 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2748 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #2763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2868, #2882, #2906, #2911 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #3026 `Al <- (ID<=1, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #3042, #3055 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3096 `Si <- (Al<=0.1, Ca<=0, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=0.9]` | #3097, #3129, #3235, #3279, #3281, #3282, #3287, #3289, #3298 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #3099 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #3169, #3250, #3306, #3307 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3292 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3100, #3112, #3123, #3124, #3267, #3269, #3339 | condizione ridondante × 7 |
| RHS=Si, soglia 0.9 | #3101 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #3115, #3120, #3215 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3116, #3190, #3241 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3106, #3125 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3107, #3263, #3340 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3296 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #3108, #3119, #3122, #3261 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #3109 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #3111, #3113, #3117, #3259 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #3110 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #3118, #3229, #3237, #3260 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3114 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3126 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3136, #3137, #3192, #3210, #3221, #3226, #3245 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.9 | #3130 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.2, Type<=0) [RHS<=0.9]` | #3234, #3236, #3280, #3283 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3140 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3165, #3194 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3147 `Si <- (Al<=0.8, Ca<=1, ID<=9, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3180 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #3148, #3183, #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208, #3211, #3212 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3258 `Si <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3162, #3189, #3219, #3265, #3266, #3268, #3323, #3338 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #3207 `Si <- (Al<=0, ID<=8, K<=0.4, Mg<=0.5, Na<=0.6) [RHS<=0.9]` | #3171, #3223 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3178 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0, Na<=0.3) [RHS<=0.9]` | #3184, #3217 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3209, #3218 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3303 `Si <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3193, #3310, #3311 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3244 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3205, #3248, #3291 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3214 `Si <- (Al<=0.3, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3239 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #3274, #3330 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3295 `Si <- (ID<=5, Mg<=0, Na<=0) [RHS<=0.9]` | #3242 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3251 `Si <- (Al<=0.4, K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3254 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #3304 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3405 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #3351, #3365, #3373, #3409, #3413, #3478, #3498, #3512, #3534, #3535 | condizione ridondante × 10 |
| RHS=Si, soglia 0.8 | #3450 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3352, #3372 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3366, #3632 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3355, #3431 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3362, #3370, #3417, #3538 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3536 `Si <- (ID<=9, K<=0.1, Na<=0) [RHS<=0.8]` | #3364, #3374, #3602 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3371, #3375, #3607 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3390 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #3398, #3484, #3486, #3488, #3541, #3551, #3552, #3554, #3558, #3560, #3570, #3584 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3392, #3456, #3483 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3393 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3394, #3399, #3530 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3430 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #3395, #3465, #3469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3396 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3402 `Si <- (Ba<=0, ID<=3, K<=0.9, Na<=0) [RHS<=0.8]` | #3416, #3514, #3515 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #3500 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #3418, #3427, #3503, #3505, #3507, #3619, #3622, #3626, #3630 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #3422 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #3428, #3432, #3440, #3457, #3463, #3466, #3470, #3511 | a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 0.8 | #3629 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #3429, #3627 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3459 `Si <- (Al<=0, ID<=8, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #3434, #3460, #3471 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3438 `Si <- (Ba<=0, Ca<=0, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.8]` | #3519, #3604 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3439 `Si <- (Al<=0.4, Ca<=1, Fe<=0, ID<=9, K<=0.7, Na<=0) [RHS<=0.8]` | #3539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3453 `Si <- (Ba<=0, Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.8]` | #3485, #3591 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3592 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3502 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3458 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3462 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3550 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3468 `Si <- (Al<=0.1, ID<=8, K<=0.4, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #3553 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3504 `Si <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #3472, #3509, #3510 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3489 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #3563 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3492 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3495, #3506 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3618 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3501 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3621 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3559 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3638 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #3642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3705 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0) [RHS<=0.7]` | #3640 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #3673 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #3655, #3685 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3672 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #3684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3674 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #3686, #3690, #3691, #3692 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.7 | #3708 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #3682 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #3706 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3683, #3694, #3707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3698 `Si <- (Al<=0, Ca<=1, ID<=1, Na<=0.9) [RHS<=0.7]` | #3710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3718 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #3721, #3726, #3731 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3720 `Si <- (ID<=1, K<=0, Na<=0.1) [RHS<=0.6]` | #3723, #3729 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3740 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #3732, #3742 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3734 `Si <- (Ba<=0, ID<=9, K<=0.1, Na<=0) [RHS<=0.6]` | #3736, #3739, #3757, #3761, #3763 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3737 `Si <- (Al<=0.7, ID<=9, K<=0.1, Na<=0) [RHS<=0.6]` | #3745, #3747 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3754 `Si <- (Al<=0.5, ID<=4, Mg<=0, Na<=0) [RHS<=0.6]` | #3744 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #3752 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #3753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3756 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3838 `Si <- (Ba<=0, ID<=5, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.5]` | #3770, #3778, #3841 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3775 `Si <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0) [RHS<=0.5]` | #3801, #3805, #3819, #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3787 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #3788, #3794, #3796, #3797, #3798, #3809, #3810, #3811, #3812, #3815, #3817 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3804 `Si <- (Al<=0.3, ID<=1, K<=0.1, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #3792, #3816 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3828 `Si <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.5]` | #3808 | condizione ridondante × 1 |
| RHS=Si, soglia 0.4 | #3864 `Si <- (Al<=0.2, Ca<=4, ID<=2, Na<=0) [RHS<=0.4]` | #3854, #3858, #3861, #3865, #3866, #3871, #3872, #3874, #3875, #3878, #3879, #3880, #3881, #3884, #3886, #3887 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.4 | #3855 `Si <- (Al<=0.1, ID<=9, K<=0.9, Mg<=0.3, Na<=0) [RHS<=0.4]` | #3856, #3867, #3873 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.3 | #3894 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #3895, #3902, #3905, #3906, #3915, #3919, #3922, #3924 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.3 | #3921 `Si <- (Al<=0, ID<=8, Mg<=0.4, Na<=0) [RHS<=0.3]` | #3897 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3930, #3936, #3937, #3938, #3939, #3946, #3950, #3953, #3956, #3958, #3965, #3969, #3976, #3978, #3986, #3987, #3989, #3991, #3992, #3993, #3998, #3999, #4018, #4020, #4029 | condizione ridondante × 25 |
| RHS=K, soglia 0.9 | #4021 `K <- (Ca<=1, Si<=0.5, Type<=0) [RHS<=0.9]` | #3932, #3985, #4001 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3979 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=0.9]` | #3940, #3942, #3952, #3994 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3941 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=0.9]` | #3948, #3949, #3960, #3963, #3997, #4000, #4003, #4004, #4008, #4013, #4019 | sbilanciata × 10; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3962 `K <- (Ca<=0, Si<=0.9) [RHS<=0.9]` | #3944, #3945, #4015 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #3961, #3982, #4025, #4028 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3951, #3954, #3955, #3959, #3964, #3967, #3974, #3975, #3977, #3990, #4002, #4009, #4014 | condizione ridondante × 7; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3981 `K <- (Ca<=0, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3968, #3984, #3988, #3996, #4016 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3971, #3983, #4023, #4024, #4026 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #4005 `K <- (Al<=0.9, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4010 `K <- (Al<=0.9, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #4007, #4011, #4017 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4033 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #4036, #4106 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4035, #4055, #4065, #4097, #4101, #4107, #4116, #4130, #4186, #4199, #4200, #4202, #4243 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4037, #4047, #4057, #4104, #4114, #4120, #4148, #4160, #4162, #4189 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4038, #4165, #4232, #4240, #4250 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4039, #4051, #4056, #4112, #4121, #4190, #4235, #4255 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #4233 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #4040, #4108 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4140 `K <- (Al<=0.4, Ca<=1, ID<=9, Si<=0.9) [RHS<=0.8]` | #4041, #4086, #4090, #4091, #4144, #4151, #4210, #4212, #4218, #4219, #4220, #4268, #4269 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4171, #4197, #4198, #4270 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4087, #4103, #4129, #4259 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4045, #4084, #4135, #4207 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4076, #4208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4247 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.9) [RHS<=0.8]` | #4048, #4053, #4169 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4273 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #4049, #4052, #4158, #4227 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4124 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #4050, #4125, #4161 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4170 `K <- (Al<=0, Ca<=1, Na<=0.9, Type<=4) [RHS<=0.8]` | #4054 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4254 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #4059, #4099 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4061, #4082, #4095, #4157, #4167, #4176, #4178, #4179, #4192, #4206, #4251, #4260, #4274 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4062, #4113, #4147, #4155, #4180, #4185, #4224, #4226 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4100, #4102, #4142, #4244 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4138 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #4066, #4163, #4174, #4175 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4193 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=0.8]` | #4068, #4069, #4115, #4173, #4225, #4228 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4284 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #4070, #4221 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4071 `K <- (Ba<=0, Ca<=2, ID<=7, Mg<=0.9) [RHS<=0.8]` | #4089, #4266 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4248 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4098 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4079 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4080, #4083, #4172 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4081, #4272 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4088 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #4245, #4246 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4092 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #4093, #4136 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4096 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #4127, #4133 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4111 `K <- (Ca<=1, ID<=7, Si<=0.9) [RHS<=0.8]` | #4267 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4139 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4117, #4118, #4119, #4154, #4159, #4181, #4182, #4183, #4187, #4188 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4141 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4149 `K <- (Ca<=0, Si<=0.3) [RHS<=0.8]` | #4195, #4209, #4230, #4252, #4253 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4261, #4262 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4153 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.9, Na<=0.9) [RHS<=0.8]` | #4211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4156, #4275 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4238 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.8]` | #4164, #4168, #4231, #4249 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4216 `K <- (Al<=0.7, Ca<=1, ID<=3) [RHS<=0.8]` | #4204 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4265 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4257 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4285, #4333 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4286 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #4572 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4330, #4358, #4435, #4678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4290, #4291, #4298, #4413, #4520, #4598 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4292, #4414, #4519, #4553 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4293 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4416, #4515 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4314, #4504, #4586, #4697 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4506, #4507, #4652, #4659, #4712 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4297 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4502, #4658, #4682, #4698, #4711 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4404 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #4299, #4344, #4349, #4433, #4439, #4474, #4495, #4496, #4561, #4562, #4564, #4569, #4600, #4638, #4646, #4660, #4674, #4692 | condizione ridondante × 9; sbilanciata × 9 |
| RHS=K, soglia 0.7 | #4395 `K <- (Al<=0.2, Ca<=1, Na<=0.9, Si<=0.6) [RHS<=0.7]` | #4300, #4308, #4329, #4434, #4455, #4563, #4568, #4581, #4603, #4630, #4636, #4673 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4557 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4301, #4346, #4350, #4366, #4499, #4524, #4529, #4567, #4570, #4575, #4647, #4663, #4693 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4302 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #4319, #4470 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4303, #4304, #4336, #4429, #4469, #4514, #4622, #4655, #4657 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4374, #4376, #4602 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4589, #4633, #4637 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4307 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #4456 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4381 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #4316, #4318, #4549 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4317, #4577 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4321, #4370, #4371, #4475, #4526, #4528, #4606, #4631, #4665, #4666, #4676 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4323, #4335, #4348, #4360, #4373, #4375, #4396, #4400, #4402, #4403, #4498, #4547, #4554, #4555, #4556, #4583, #4584, #4585, #4588, #4609, #4700, #4701, #4705, #4719, #4720, #4732 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4401, #4608, #4667, #4668, #4680, #4681, #4694, #4695, #4703, #4735 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4325, #4421, #4559, #4656, #4702, #4704, #4714 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4538 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #4326, #4337, #4534, #4541, #4650, #4725 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4685 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #4339, #4340, #4625, #4686, #4690 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4372, #4617, #4626, #4627, #4687, #4689, #4691 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4351, #4352, #4573 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4365, #4390, #4523, #4565, #4574, #4576, #4607, #4664, #4716 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4354 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4385, #4488 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4355 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.5) [RHS<=0.7]` | #4487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4387, #4706 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4398, #4399, #4436, #4635, #4672, #4677 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4368, #4369, #4377, #4378, #4601, #4604, #4629, #4643 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4424 `K <- (Ca<=1, ID<=6, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4383, #4384, #4430, #4508, #4621 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4415, #4431, #4550, #4707 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4473, #4612 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4442 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=6, Mg<=0.9) [RHS<=0.7]` | #4391, #4443 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4397, #4407, #4438, #4566, #4571 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4406, #4437 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4410, #4452 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4411 `K <- (Al<=0.2, Ca<=3, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4412 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4501, #4521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4458, #4459, #4483, #4715 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4432, #4479, #4494, #4699 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4449 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #4517 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4453 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #4454, #4462 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4460 `K <- (Al<=0.1, Na<=0.4, Si<=0.2, Type<=1) [RHS<=0.7]` | #4594 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4476 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #4464 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4465, #4484 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4640 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4466, #4477, #4478, #4480, #4661, #4662 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4471 `K <- (Al<=0, Ba<=0, Mg<=0.9) [RHS<=0.7]` | #4611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4491 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4558 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4497, #4525, #4591, #4592, #4593, #4595, #4639, #4670, #4675 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4503 `K <- (Ba<=1, ID<=6, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #4522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4729 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #4505, #4539, #4724 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4545 `K <- (Al<=0.3, Ca<=1, ID<=9, Si<=0.4) [RHS<=0.7]` | #4509, #4590 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4513 `K <- (Ba<=1, ID<=9, Mg<=0.7, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4516, #4653, #4654 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4544 `K <- (Al<=0.4, Ca<=1, ID<=9, Si<=0.2) [RHS<=0.7]` | #4532, #4597, #4726 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4615, #4623 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4578 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5161 `K <- (Ca<=0, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4736, #4848, #4849, #4867, #4896, #4898, #5162, #5242, #5248, #5249, #5252, #5280, #5392, #5394 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #4738, #4740, #4741, #4909, #4936, #4970, #5116, #5126 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4742, #4820, #4824, #4951, #5006, #5393 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5452 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5007, #5159, #5183, #5184, #5187, #5190, #5191, #5349 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #5107 `K <- (Al<=0.5, Ca<=1, ID<=3, Si<=0.9) [RHS<=0.6]` | #4744, #5369, #5416 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #4745, #4747, #5050, #5238 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5091, #5103 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4918 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #4748, #5048, #5220, #5221, #5370, #5430 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4749 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4922, #5049 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5403 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #4750, #4751, #4752, #4753, #4965, #5052, #5053, #5054, #5090, #5168, #5225, #5226, #5228, #5230, #5292, #5341, #5384, #5426 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4838 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #4754, #4756, #4974, #4999, #5118, #5227 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #4755, #4966, #4967, #4987, #4988, #4993, #5105, #5132, #5212, #5214, #5286, #5294, #5338, #5491 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #4778 `K <- (Ba<=0, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #4757 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5477 `K <- (Ba<=0, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4758, #4765, #4766 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #4759, #4968, #5127, #5231, #5337, #5489 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4836 `K <- (Al<=0.2, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #4760, #4841, #4969, #5296 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4761, #4768, #4842, #4930, #4975, #5233 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5492 `K <- (Ba<=1, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4762, #4972, #5099, #5120, #5215, #5216 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4764 `K <- (Al<=0.8, ID<=9, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4767 `K <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #4770, #5279, #5391 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #4773, #4785, #4826, #4829, #4952, #5025, #5073, #5145, #5169, #5332 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #5148, #5397 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5495 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #4775, #4869 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4776 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4777, #4985, #5339, #5340, #5356, #5385, #5417 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #5473 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #4812 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4789, #4857, #4954, #5030, #5062, #5326, #5353 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5164 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #4791, #4816, #4817, #4818, #4821, #4948, #4956, #5003, #5200, #5247, #5315, #5316, #5357, #5461 | condizione ridondante × 14 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4863, #4885, #5019, #5250, #5267, #5304, #5305, #5306, #5342 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5396 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4794, #5022, #5173, #5237, #5251, #5272 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4825, #5499 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4799 `K <- (Ca<=1, ID<=4, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4800, #4801, #4870, #4989, #5097, #5283 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4803 `K <- (Ca<=1, ID<=6, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #4994, #5223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #5125, #5134 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4806 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4914 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #4807, #4917, #4919, #4921, #5411 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4886 `K <- (Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4865, #5268, #5360 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4823, #4950, #5005 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5170 `K <- (Al<=0.1, Ba<=0, Na<=0) [RHS<=0.6]` | #4827, #4859, #4961, #5075, #5077, #5207, #5239, #5325, #5351, #5451, #5453 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4828, #4855, #5149, #5457 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4830 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4832 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #4833, #5104, #5108, #5372, #5375 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4861, #5081, #5142, #5171, #5193, #5273, #5431 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5146 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #4853, #4866, #5083 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4854 `K <- (Ca<=1, Mg<=0, Na<=0.9, Si<=0.5) [RHS<=0.6]` | #5082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5269, #5359 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5177, #5438 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4897 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #4862, #5018, #5271, #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4871 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #5284 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #4887, #5204, #5358 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4890, #4903, #4981, #5366 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #4892, #5192, #5352, #5446 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5365 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #4893, #5367 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #4895, #5044, #5060, #5068, #5141, #5181, #5347, #5362, #5363, #5441 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254, #5264 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5029 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5071 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4908 `K <- (Al<=0.5, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4911, #4912, #5123, #5131 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #4920 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.6]` | #5051, #5086, #5217, #5229 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4924 `K <- (Ba<=0, Ca<=2, ID<=3, Na<=0.8) [RHS<=0.6]` | #5285 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4925 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #5282 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4926 `K <- (Ba<=0, Ca<=3, ID<=9, Na<=0) [RHS<=0.6]` | #5483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4931 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5084 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4933, #4935, #5021, #5172, #5236, #5270, #5395, #5432 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4953 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5008, #5009, #5255, #5262, #5331, #5458 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4963 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #5130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4971 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5055, #5119 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4973 `K <- (Al<=0.8, Ca<=3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5100, #5121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5419 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #4977, #5253 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4978 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5454 `K <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4983 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5386 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4984, #5087, #5089, #5387 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5101, #5224, #5476 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5016 `K <- (Ca<=2, ID<=1, Si<=0.2) [RHS<=0.6]` | #5000, #5276, #5390 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5129 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5001, #5482 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5010, #5037, #5039, #5040, #5046, #5061, #5064, #5185, #5348 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5014 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #5222 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5026, #5074 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #5035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5045, #5066, #5067, #5343, #5361, #5364 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5195 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #5038, #5179, #5344, #5439 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5042, #5043, #5182, #5345, #5346, #5442 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #5197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5088, #5427 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5092 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5211, #5213, #5295 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5098 `K <- (Ba<=1, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5122 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5336 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5124 `K <- (Al<=0.2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5297 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5265, #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5140 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5174 `K <- (Al<=0.9, Ba<=0, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5176 `K <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5459 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5178, #5444 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5470 `K <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.5) [RHS<=0.6]` | #5188 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5291 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #5219, #5293 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5261, #5263 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5478 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5335 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5371 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #5428, #5429 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5404 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5412 `K <- (Al<=0.2, Ca<=1, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5502 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #5503, #5509, #5510, #5591, #5592, #5606, #5608, #5624, #5628, #5689, #5724, #5741 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5561 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #5511, #5544, #5621, #5640, #5692, #5723 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5513, #5514, #5515, #5535, #5536, #5543, #5558, #5567, #5596, #5626, #5629, #5630, #5631, #5634, #5642, #5679, #5680, #5685, #5693, #5697, #5704, #5705, #5707, #5711, #5715, #5716, #5721, #5733, #5737, #5740 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=K, soglia 0.5 | #5696 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #5516, #5571, #5674 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5568 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #5699, #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5599 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=0) [RHS<=0.5]` | #5595, #5601, #5709 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5710 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5682, #5738 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5754 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #5767, #5821, #5852, #5858, #5917 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #5847 `K <- (Al<=0.1, Mg<=0, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.4]` | #5759, #5846, #5874, #5876 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5764 `K <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #5827 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5872 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5933 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5938, #5939, #5956, #5967, #5989, #6035, #6047, #6048, #6053, #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5955, #6037, #6043, #6055 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6073, #6113, #6238, #6245, #6256, #6268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6232 `K <- (Al<=0.1, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.2]` | #6141, #6180, #6203 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6460, #6463, #6467, #6468, #6469 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 9 | #6461 `Ca <- (Ba<=0, Si<=0.9) [RHS<=9]` | #6464, #6466 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #6470 `Ca <- (Al<=0.4) [RHS<=8]` | #6482, #6483 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #6472 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6474 `Ca <- (K<=0.9, Na<=0.9) [RHS<=8]` | #6479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6480 `Ca <- (K<=0.9, Si<=0.9) [RHS<=8]` | #6476, #6478 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6484 `Ca <- (Al<=0.6, ID<=9, Na<=0.7) [RHS<=7]` | #6487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6506 `Ca <- (ID<=6, Na<=0.9) [RHS<=7]` | #6486, #6501 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6488 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.9) [RHS<=7]` | #6515, #6540 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6517 `Ca <- (Al<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6496, #6497, #6498, #6516, #6518, #6530 | sbilanciata × 6 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6529, #6531, #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #6525 `Ca <- (Al<=0.2, ID<=6) [RHS<=7]` | #6520 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6528 `Ca <- (Ba<=1, Na<=0.6, Si<=0.9) [RHS<=7]` | #6541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601, #6631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6563, #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6548 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #6564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6565, #6609, #6623 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6551 `Ca <- (Al<=0.9, K<=0.3, Si<=0.1) [RHS<=6]` | #6552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6554, #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #6559 `Ca <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=6]` | #6583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6613 `Ca <- (K<=0.9, Na<=0.9, Si<=0.8) [RHS<=6]` | #6560 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6574 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #6621 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6598 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6579 `Ca <- (K<=0.3, Na<=0.2) [RHS<=6]` | #6606 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6584 `Ca <- (Ba<=1, Na<=0.6, Si<=0.5) [RHS<=6]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6585 `Ca <- (Ba<=0, Na<=0.6, Si<=0.9) [RHS<=6]` | #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6614 `Ca <- (K<=0.5, Na<=0.9, Si<=0.9) [RHS<=6]` | #6594, #6595, #6596, #6618 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6599, #6600 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6607 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=6]` | #6633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6608 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=4) [RHS<=6]` | #6617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6628 `Ca <- (Al<=0.4, K<=0.4, Si<=0.9, Type<=4) [RHS<=6]` | #6610, #6611, #6612, #6624, #6627 | sbilanciata × 5 |
| RHS=Ca, soglia 5 | #6640 `Ca <- (Al<=0.1, ID<=9, Na<=0.9) [RHS<=5]` | #6715 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6641 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #6738, #6747, #6823 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6644 `Ca <- (Al<=0.7, Na<=0.9, Si<=0.1) [RHS<=5]` | #6673, #6720, #6753, #6763, #6789, #6830 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6658, #6659, #6661, #6662, #6672, #6687, #6698, #6701, #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 5 | #6650 `Ca <- (Al<=0.8, Na<=0.6, Si<=0.1) [RHS<=5]` | #6717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6742, #6826, #6827, #6828 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6656 `Ca <- (Mg<=0, Na<=0.3) [RHS<=5]` | #6776 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6750 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6665 `Ca <- (Mg<=0.9, Si<=0.5, Type<=2) [RHS<=5]` | #6731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6666 `Ca <- (Mg<=0.9, Si<=0.2, Type<=4) [RHS<=5]` | #6777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6670 `Ca <- (ID<=9, K<=0.3, Si<=0.9) [RHS<=5]` | #6726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6674 `Ca <- (Al<=0.7, K<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6676 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #6762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6794 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #6679, #6681, #6755 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6790 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #6682, #6757 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6792 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #6683 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6684, #6758, #6786 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6685 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6791 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5) [RHS<=5]` | #6688 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6691, #6693 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6703 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6800, #6806, #6807 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6760, #6783, #6801, #6802 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #6719 `Ca <- (Ba<=0, Na<=0.1, Si<=0.7) [RHS<=5]` | #6787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6721, #6833 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6831 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #6764, #6768 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6778 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=5]` | #6784, #6825 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6779 `Ca <- (Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=5]` | #6832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6808 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6810 `Ca <- (Al<=0.1, K<=0.5, Si<=0.6, Type<=0) [RHS<=5]` | #6813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6811 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6814, #6815 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6837, #6880, #6884, #6902, #6960, #6971, #6993, #6994, #7014 | condizione ridondante × 9 |
| RHS=Ca, soglia 4 | #6839 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #6943 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6841 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #6920, #6921, #6923, #7012 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #6985 `Ca <- (Ba<=2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=4]` | #6846, #6848, #6859, #6860, #6885, #6886, #6938, #6939, #6961, #6963, #7009 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6849 `Ca <- (Al<=0.3, K<=0, Si<=0.1) [RHS<=4]` | #6864, #6973 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6852 `Ca <- (Mg<=0.9, Si<=0.1, Type<=4) [RHS<=4]` | #6878, #6906, #6959 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6853 `Ca <- (Ba<=2, Mg<=0.9, Na<=0.3, Type<=2) [RHS<=4]` | #7002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6987 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=4]` | #6857, #6919, #6933 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6858 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | #6962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6903 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #6861, #6941, #6965, #6970 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6949 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.4, Type<=1) [RHS<=4]` | #6862, #6875, #6907 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6863 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6868, #6910, #6911, #6912 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6924 `Ca <- (ID<=9, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6874, #6881, #6928 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7019 `Ca <- (Na<=0.3, Si<=0.2, Type<=2) [RHS<=4]` | #6877 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6889 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.9) [RHS<=4]` | #6930, #6937, #6981, #6982, #6996 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 4 | #6892 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=4]` | #6980 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #6895, #6896 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6977 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #6898, #7004, #7006 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6946 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.5, Type<=0) [RHS<=4]` | #6914 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7015 `Ca <- (Na<=0.9, Si<=0.1, Type<=0) [RHS<=4]` | #6948 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6951 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6979, #6990 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000, #7001 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #7008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7037 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7022 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7038 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7023, #7026 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7439 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7025, #7031, #7064, #7071, #7072, #7322 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7027 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7075, #7316, #7465 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7032, #7142 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7081 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7070, #7274, #7376, #7423, #7471 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7045 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047, #7170, #7298 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7368 `Ca <- (Al<=0.7, K<=0.8, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7078, #7412 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7302 `Ca <- (K<=0.2, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7049, #7477 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7052 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #7405 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7096, #7099, #7110, #7196, #7199, #7337, #7341, #7357, #7358, #7377, #7381, #7390, #7391, #7419, #7426, #7483 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #7065 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7090, #7235, #7236, #7237, #7273 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7066 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=3]` | #7311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7068, #7173, #7174, #7194, #7254, #7264, #7278 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7272 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #7069 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7365 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7077, #7127, #7169, #7476 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7079 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7080 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7181, #7183, #7369 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7082 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #7163 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7083 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=3]` | #7371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7085 `Ca <- (Al<=0.4, K<=0, Na<=0.9, Si<=0.5) [RHS<=3]` | #7366, #7446 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7089, #7104, #7105, #7133, #7207, #7209 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7093, #7168, #7479 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7409 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7094, #7095, #7167, #7171 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7137, #7212, #7447 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7217 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7107 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #7211 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7203, #7206, #7208, #7218, #7348, #7450 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7147, #7150, #7394 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7225 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7259 `Ca <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7116, #7288, #7289 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7155, #7238, #7266, #7398, #7399, #7402, #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 3 | #7261 `Ca <- (ID<=2, K<=0.3, Na<=0.9) [RHS<=3]` | #7118 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7123 `Ca <- (ID<=9, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7124, #7293, #7430 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #7256 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=3]` | #7126, #7321, #7413 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7138 `Ca <- (Al<=0.1, K<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7204 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7144 `Ca <- (Al<=0.3, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7151, #7201, #7221 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #7485 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #7145, #7215, #7223, #7338, #7344, #7350, #7418 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7146, #7202, #7216, #7220 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7271, #7275, #7336, #7380, #7425 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7165 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #7473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7253 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=3]` | #7175 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7252 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=3]` | #7176 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7178, #7231, #7468 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7179, #7281 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7464 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=3]` | #7180, #7186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7182, #7185, #7364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7363 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7205 `Ca <- (Al<=0.2, K<=0.2, Na<=0.8, Si<=0.9, Type<=0) [RHS<=3]` | #7210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7214, #7478 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7351 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7222, #7224 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7318 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7227 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=3]` | #7296, #7436 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7229 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #7433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7415, #7435 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7440 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7233, #7416, #7438 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7386 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7242, #7305 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7307 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=3]` | #7243, #7246, #7247, #7249, #7250, #7310, #7319 | sbilanciata × 7 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308, #7309, #7312, #7313, #7414 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7248 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #7317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7251 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.7, Type<=2) [RHS<=3]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7327 `Ca <- (Al<=0.9, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=3]` | #7279 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7283 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=0.9, Si<=0.6, Type<=5) [RHS<=3]` | #7280, #7282 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7290 `Ca <- (ID<=9, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=3]` | #7400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7297 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=3]` | #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7299 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7474, #7475 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7306 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Type<=2) [RHS<=3]` | #7323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7432 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7314 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7315 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7442 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.6) [RHS<=3]` | #7320 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7325 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #7330, #7420 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7326 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7389 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7448 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7449, #7451 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7497 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7913 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #7498 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7499 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7960 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7504 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7506 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7575, #7725, #7733, #7784, #7791, #7865, #7899, #7946, #8058, #8135, #8273 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7509 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.9, Si<=0.9) [RHS<=2]` | #7832, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7510, #7594, #7595, #7596, #7597, #7649, #7652, #7654, #7840, #7934, #7987, #7992, #7999, #8031, #8038, #8068, #8069, #8070, #8173, #8181 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #8184 `Ca <- (ID<=6, K<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #7513, #7601, #7755, #8071, #8243, #8245 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8065 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #7527, #7528, #7559, #7561, #7578, #7620, #7624, #7709, #7712, #7713, #7714, #7732, #7792, #7795, #7798, #7799, #7811, #7821, #7823, #7871, #7920, #7925, #7979, #8015, #8016, #8072, #8077, #8079, #8080, #8081, #8138, #8144, #8219, #8223, #8236, #8259, #8287, #8292, #8312 | condizione ridondante × 39 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7557, #7564 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7558, #7809 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8114 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7566 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7567 `Ca <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7749 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #7568, #7750, #7751 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7570 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7953 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7574 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #7728, #7949, #7955, #8159 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7576, #7789, #8054 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577, #7605, #7607, #7608 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7580 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7582, #7752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7583 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #7724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7606 `Ca <- (Ba<=0, K<=0.9, Mg<=0.5, Na<=0.9, Si<=0.9) [RHS<=2]` | #7586, #7736, #7948 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7604 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7588, #7739, #7742 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7967 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.7) [RHS<=2]` | #7589, #7610, #7614, #7615, #7734, #7740, #7942, #7968, #7970, #8165, #8170 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7602 `Ca <- (Ba<=1, K<=0.5, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=2]` | #7609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7611, #7675 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7613 `Ca <- (Ba<=0, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #7627, #7632, #7941 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7643, #7927, #7986, #8088, #8116 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7645, #7932, #7933, #7989, #8089, #8091, #8092, #8093 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7646 `Ca <- (Al<=0.1, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #8036, #8233, #8247 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #7650, #7993, #7996, #8094, #8096, #8146 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7997, #8095, #8147 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7671, #7974 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7672, #7764 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7808 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7674, #8311 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #7689, #7735, #7759, #8158 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7679 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7680, #7682, #7717, #7763, #7785, #8167 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7683, #7706, #7719, #8150 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7684 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7686, #7765 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7685, #7766 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7692, #7741, #7768 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7691, #7786 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7959 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7694, #7961 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7695 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #7769 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7700, #7716, #7773, #8129, #8136 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7701 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7761, #7762 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7708 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.9, Si<=0.3, Type<=3) [RHS<=2]` | #7704, #8315 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7975 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #7810 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7720 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7722 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7958 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=2]` | #7737 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8269 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7738, #8210 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8149 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #7760, #8162 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7770 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #8215, #8258 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #7787, #7963 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8117 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #7774, #8128 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7777 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #7779, #8208, #8209, #8264 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8265 `Ca <- (Al<=0.5, Ba<=1, K<=0.7, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7778, #8205 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7790, #8125 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8206, #8266 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7854, #8267 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8055, #8118, #8122, #8126 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #8050, #8120, #8124, #8270 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8220 `Ca <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #7923, #7924, #8222, #8260, #8318, #8319 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7929 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7926, #7990, #7991, #8090 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7930 `Ca <- (ID<=3, K<=0.6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7994, #8040 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7931 `Ca <- (ID<=9, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #7995, #7998 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8187 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #7937, #7938, #7940, #7956, #8188 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7943 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #7950, #7972 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7944 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.9, Si<=0.1) [RHS<=2]` | #7954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7947 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #8152 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7962 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=2]` | #8169 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7983 `Ca <- (Al<=0.9, Ba<=0, Mg<=0, Si<=0.2) [RHS<=2]` | #8086, #8261, #8320 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8024 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.9, Si<=0.7, Type<=3) [RHS<=2]` | #8025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8310 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.3, Type<=3) [RHS<=2]` | #8027 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029, #8075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8203, #8271 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8052 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #8263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8053 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0.9, Type<=1) [RHS<=2]` | #8204, #8207 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8057 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #8131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8074 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #8083, #8084, #8313 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8078 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=2]` | #8314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8134 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #8133 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8132 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #8130 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8127 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #8119, #8137 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8154 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=4) [RHS<=2]` | #8168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8156 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.9, Si<=0.2, Type<=4) [RHS<=2]` | #8160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8157 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.1, Type<=4) [RHS<=2]` | #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8278 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #8196, #8279 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8201 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=2]` | #8202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #8395, #8400, #8633, #8634, #8637, #8639, #8640, #8645, #8647, #8648, #8823, #8832, #8976, #8977, #8997, #9004, #9094, #9151, #9332, #9333, #9336 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8375 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8418, #8420, #8441, #8445, #8599, #8636, #8657, #8669, #8670, #8672, #8678, #8979, #9088, #9335, #9359, #9360, #9361 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9097 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8387, #9102, #9105, #9261 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390, #9106 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9003 `Ca <- (ID<=6, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8394, #8439, #8442, #8449, #8601, #8674, #9091, #9368 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #8484, #8827, #9203, #9404 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8936 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #8476, #8480, #8489, #8552, #8742, #8743, #8744, #8752, #8790, #8791, #8792, #8793, #8795, #8873, #8875, #8937, #8964, #8966, #9119, #9250, #9251, #9353, #9356, #9436, #9437, #9461, #9472, #9478 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8479, #8721, #8729, #8806, #8807, #9206, #9463 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #9131 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=1]` | #8483, #8862, #9132, #9155, #9208, #9307 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8485 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8735 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #8486, #8487, #8488, #8544, #8736, #8739, #8894, #8896 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #9219, #9470, #9471 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527, #8530, #8830, #8853, #9207, #9209 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8809, #8839, #8855 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9123 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8538, #8816, #8826, #8841, #9302 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8831 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #8531, #9213, #9214 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8852 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.5) [RHS<=1]` | #8535 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9346 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=1]` | #8536, #9348 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8537, #8539, #8858 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8850 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8540, #8545, #8851, #8860 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8828 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #8542, #8863 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8548, #8787, #8796, #9315, #9316, #9317, #9467 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8876, #8908, #8909, #9309, #9310 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9432 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #8550, #8759, #8765, #8779, #8789, #8799, #9135, #9140, #9141, #9142, #9145, #9146, #9159, #9163, #9164, #9304, #9314, #9438 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8715 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.7, Na<=0.9, Si<=0.2) [RHS<=1]` | #8740, #8893 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720, #8749, #8967, #9462 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8731, #8750, #8782, #8814 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #8753, #8817 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #8738, #8745, #8747, #8755, #8812, #8872, #8898, #8920, #8924, #9282, #9283 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #8741 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #8822 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8746, #8897, #9134, #9143, #9247, #9306 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8760, #9246 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9120 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #8766 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9431 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8769, #8788, #8903, #9126 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #8784, #8803, #9122, #9285 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8804 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.4) [RHS<=1]` | #8820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8805 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=1]` | #9204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8808 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #9205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9405 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8810, #8834, #9210, #9211, #9212 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8824 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #8829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8836 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8) [RHS<=1]` | #8843, #8849, #8857 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #9416 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8854 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #8865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8864 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.5, Na<=0.9, Si<=0.9) [RHS<=1]` | #9349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8900, #8902, #8923, #8927, #8929 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8877 `Ca <- (K<=0.3, Mg<=0.9, Na<=0.8, Si<=0.3, Type<=0) [RHS<=1]` | #8889, #8910, #8922, #8926, #8931 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8878, #8901, #8928, #9475, #9476 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #9406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8890 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #9300 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9477 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8905, #9481 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9095 `Ca <- (ID<=1, K<=0.8, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9172, #9265, #9278 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9125 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.1) [RHS<=1]` | #9133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #9303, #9305 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9244 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #9460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9271 `Ca <- (K<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #9280, #9479 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9421 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9351 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #10006 `Ba <- (RI<=0.9) [RHS<=3]` | #10001, #10003, #10005, #10007, #10009 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10064 `Ba <- (Ca<=2, ID<=9, Si<=0.7) [RHS<=2]` | #10010, #10066, #10160, #10164, #10191, #10247 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #10040 `Ba <- (Al<=0.2, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10011, #10030 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10156 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #10012, #10080, #10111, #10162, #10187, #10218 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #10241 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #10013, #10026 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10014 `Ba <- (Al<=0, Na<=0.9, Si<=0.7) [RHS<=2]` | #10027, #10041, #10103, #10120, #10182, #10198, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10069, #10181 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10153 `Ba <- (K<=0.9, Na<=0) [RHS<=2]` | #10016, #10240 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10168 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.9) [RHS<=2]` | #10022, #10095, #10119, #10124, #10129, #10147, #10203, #10205, #10213 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10207 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #10023, #10043, #10044 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10031 `Ba <- (Al<=0, Si<=0.9, Type<=1) [RHS<=2]` | #10063, #10222 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10033, #10036, #10074, #10084, #10094, #10190, #10211, #10212, #10214 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10072, #10073, #10079, #10090, #10167, #10192, #10193, #10221, #10236, #10249 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10091, #10107, #10140 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10226 `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]` | #10038, #10061, #10146, #10165, #10175, #10176, #10177, #10196, #10197, #10223 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10204 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #10042, #10058, #10082, #10117, #10123, #10125, #10128, #10130, #10131, #10170, #10227 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10185 `Ba <- (Al<=0.5, Ca<=2, Si<=0.9, Type<=3) [RHS<=2]` | #10045, #10046, #10081, #10083 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10047, #10144, #10157 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10048, #10059, #10158, #10173, #10201, #10244 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10049 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #10136, #10137, #10138, #10139, #10189 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10050, #10101, #10102, #10217 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051, #10105, #10106, #10180, #10184, #10219 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10113 `Ba <- (Ca<=3, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10068, #10151, #10220 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10053 `Ba <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=2]` | #10116, #10143 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10057, #10070, #10085, #10086, #10126, #10133 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10056 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #10071, #10087, #10089, #10183 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10060 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10062 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #10104, #10195, #10248 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10149 `Ba <- (K<=0.9, Si<=0.2, Type<=1) [RHS<=2]` | #10067 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10075, #10166, #10233 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10076, #10078, #10142, #10216, #10237 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10171 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=0.9) [RHS<=2]` | #10088, #10100, #10172, #10186 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10109 `Ba <- (Na<=0, Si<=0.9, Type<=4) [RHS<=2]` | #10231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10110 `Ba <- (Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #10122, #10194, #10208 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10202 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #10118, #10134 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10121 `Ba <- (Al<=0.9, K<=0.6, Si<=0.4) [RHS<=2]` | #10238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10132 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #10127, #10141 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10206 `Ba <- (Al<=0.4, K<=0.1, Na<=0.9) [RHS<=2]` | #10199, #10200 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10439 `Ba <- (Al<=0.1, ID<=1) [RHS<=1]` | #10253, #10254, #10325, #10460 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10256, #10270, #10518, #10562, #10567, #10607, #10685, #10686, #10689 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292, #10369, #10371 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10258, #10288, #10319, #10393, #10444, #10553 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10264, #10383, #10384, #10390, #10392, #10413, #10548, #10573, #10639 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10260 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #10531, #10551 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10263, #10409, #10449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10487 `Ba <- (Ca<=1, ID<=9, K<=0.7, Na<=0.4) [RHS<=1]` | #10268, #10312, #10315, #10316, #10367, #10463, #10465, #10466, #10500, #10522, #10658 | sbilanciata × 8; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10271, #10286, #10299, #10346, #10347, #10350, #10351, #10352, #10353, #10395, #10396, #10397, #10398, #10399, #10402, #10403, #10416, #10417, #10418, #10419, #10420, #10421, #10422, #10423, #10424, #10497, #10498, #10499, #10514, #10515, #10526, #10535, #10536, #10537, #10538, #10539, #10540, #10541, #10542, #10570, #10572, #10583, #10584, #10585, #10586, #10587, #10599, #10600, #10601, #10608, #10648, #10666, #10668 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 1 | #10276 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #10277, #10521 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10278 `Ba <- (Al<=0.9, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10528, #10569 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10279 `Ba <- (Al<=0.7, K<=0.1, Na<=0.9, Type<=0) [RHS<=1]` | #10280, #10289, #10290, #10630 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10663 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #10282, #10294, #10473, #10612, #10659 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10297 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10284, #10304, #10306, #10333, #10344, #10391, #10400, #10401, #10404, #10427, #10440, #10472, #10509, #10543, #10609, #10611 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10321, #10330, #10425, #10507, #10605 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10447 `Ba <- (Al<=0.9, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #10291, #10688 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10293, #10342, #10354, #10503 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10305, #10329, #10334, #10506, #10511, #10618 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10508 `Ba <- (Al<=0.9, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #10298, #10328 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10322, #10323, #10361, #10365, #10412, #10428, #10474, #10523, #10546, #10550, #10580, #10621, #10652, #10653, #10655 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10597 `Ba <- (K<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10303, #10309, #10336, #10372, #10373, #10375, #10382, #10450, #10519, #10547, #10632, #10687 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10311 `Ba <- (Al<=0.8, ID<=2, Mg<=0.9, Na<=0.6) [RHS<=1]` | #10462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10313 `Ba <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.6) [RHS<=1]` | #10468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10457 `Ba <- (Al<=0.9, Ca<=2, ID<=4, Na<=0.5) [RHS<=1]` | #10314, #10366, #10459, #10464 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10317, #10332, #10529, #10552 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10335 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #10320, #10429, #10430, #10431, #10433, #10434, #10613, #10627, #10643 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10603 `Ba <- (Ca<=1, ID<=9, K<=0.1) [RHS<=1]` | #10324, #10456, #10563, #10579, #10602, #10656 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10484 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #10331, #10454, #10524, #10568 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10337 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #10595, #10617, #10678 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10631 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10340 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #10408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10343 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #10426 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10667 `Ba <- (Ca<=0, Na<=0.9, Si<=0.1) [RHS<=1]` | #10348, #10610, #10669 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10513 `Ba <- (Al<=0.1, Ca<=0, Na<=0.9) [RHS<=1]` | #10349, #10370, #10516, #10517, #10534, #10566, #10588, #10645 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10623 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=1]` | #10355, #10357, #10634 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446, #10629 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10359, #10360 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10362, #10640 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10363 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10470, #10502 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10471, #10641, #10651 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10387, #10633 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493, #10554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10625 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10414 `Ba <- (K<=0.3, Na<=0.9, Si<=0) [RHS<=1]` | #10385, #10405, #10549, #10671, #10676 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394, #10674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10589, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10489 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #10410, #10441, #10448, #10596 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10504 `Ba <- (Al<=0.4, K<=0.9, Na<=0.6, Si<=0.2) [RHS<=1]` | #10432, #10660, #10661 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10592 `Ba <- (Al<=0.1, Ca<=0, K<=0.4, Si<=0.9) [RHS<=1]` | #10436, #10437, #10615, #10628 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10442, #10532, #10616, #10626, #10644 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10604, #10657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10453, #10475, #10559 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10461, #10683 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10650 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10469 `Ba <- (Al<=0.8, ID<=7, Na<=0.6, Si<=0.3) [RHS<=1]` | #10501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10476 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=0.9) [RHS<=1]` | #10654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10480 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #10642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10682 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #10486, #10496, #10578, #10681 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10577 `Ba <- (ID<=1, K<=0.9, Na<=0.6) [RHS<=1]` | #10520 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10649 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10624 `Ba <- (Al<=0, Ca<=4, K<=0.3, Type<=0) [RHS<=1]` | #10637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10690 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #10692, #10694, #10704, #10708, #10712, #10718, #10720, #10727, #10733, #10744, #10751, #10758, #10761, #10762, #10775, #10780, #10782, #10790, #10803, #10806, #10812, #10836, #10852, #10853, #10859, #10860, #10861, #10904, #10911, #10918 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10863 `Ba <- (Al<=0.3, ID<=2, K<=0.9, Si<=0.1) [RHS<=0]` | #10695, #10765, #10767, #10770, #10848, #10913, #10928 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10696 `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10754, #10755, #10757, #10764, #10766, #10769, #10800, #10801, #10802, #10847, #10903 | a parità di distanza, si tiene la prima nell'ordine del file × 7; sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10701 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #10714, #10717, #10745, #10783, #10791, #10797, #10824, #10828, #10841, #10867, #10884, #10885, #10887 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809, #10817, #10821 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10713 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #10716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10715 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #10881, #10888 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10730 `Ba <- (Al<=0.1, ID<=9, K<=0, Na<=0.9) [RHS<=0]` | #10862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10752, #10753, #10768, #10798, #10799, #10846, #10914, #10915 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10756 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.8, Si<=0.8) [RHS<=0]` | #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10774 `Ba <- (Al<=0.3, K<=0.9, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #10777, #10796, #10871 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10779 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10818 `Ba <- (Al<=0.1, Ca<=1, K<=0, Mg<=0.3, Si<=0.7) [RHS<=0]` | #10929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10840 `Ba <- (Al<=0.1, K<=0, Mg<=0.9, Si<=0.2) [RHS<=0]` | #10819 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10843 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #10845, #10880, #10900, #10901, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #10916 `Ba <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10849, #10926 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10879 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #10872 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10897 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #10890, #10933 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10924 `Ba <- (Al<=0, K<=0.3, Mg<=0.9, Type<=0) [RHS<=0]` | #10931 | condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #10940 `Fe <- (RI<=0.9) [RHS<=1]` | #10937, #10939, #10941, #10943 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #10945, #11038 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10946, #10989, #11039 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11033 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #10947 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11109 `Fe <- (ID<=5, K<=0.9, Na<=0.3) [RHS<=0]` | #10948, #11156 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10951 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #10952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10953 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #11012, #11122 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #10983 `Fe <- (Al<=0.3, Mg<=0.9, Si<=0.4) [RHS<=0]` | #10954, #10957, #10968, #10975, #10982, #10999, #11061 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10984 `Fe <- (Al<=0.4, Mg<=0.9, Si<=0.2) [RHS<=0]` | #10955, #10969, #10976 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10956 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #11052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10958 `Fe <- (Mg<=0.1, Na<=0.9) [RHS<=0]` | #11118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977, #11135 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10970, #11136 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11068 `Fe <- (Al<=0.2, Ca<=1, Na<=0.9) [RHS<=0]` | #10962, #10967, #10974, #11111 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10963, #10987, #11002, #11003, #11062, #11063, #11102 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11097 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #10966, #10981, #11007, #11030, #11041, #11042, #11043, #11059 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #11015, #11049 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11057 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #10986, #11070, #11073, #11079, #11138 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10988 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #11071 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11089 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #10990, #11040 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10991, #11120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #10993, #10994, #11064, #11066, #11130, #11132 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11020 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #10995, #11018, #11021, #11037, #11083, #11117, #11131 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11142 `Fe <- (Al<=0.7, ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #10996, #11127, #11128, #11141 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11004 `Fe <- (Ca<=2, ID<=9, Na<=0.9, Si<=0.5) [RHS<=0]` | #11005, #11110, #11129 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086, #11092 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #11009, #11016, #11139 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11134 `Fe <- (Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=0]` | #11011, #11044, #11114, #11137, #11144 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11084 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #11019, #11082 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11067 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11069 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #11035, #11090 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11036 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #11108 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11045 `Fe <- (Al<=0.5, ID<=9, Na<=0.9, Si<=0.7) [RHS<=0]` | #11046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11047 `Fe <- (Al<=0.9, Ca<=1, ID<=5, Na<=0.9) [RHS<=0]` | #11048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11152 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #11053, #11158 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11058 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #11098, #11153, #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #11060 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #11133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11076 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #11124, #11126 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11123, #11125 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #11093, #11094, #11164, #11165 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11099 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11104, #11113, #11115, #11116 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11155 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #11157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11160 `Fe <- (ID<=9, Na<=0.3, Si<=0.9) [RHS<=0]` | #11163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11175 `Type <- (Fe<=9) [RHS<=6]` | #11169, #11171, #11173, #11174, #11176 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #11177 `Type <- (K<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11179, #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #11189 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #11178, #11180, #11187, #11192 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #11188 `Type <- (Ca<=2, Na<=0, Si<=0.3) [RHS<=5]` | #11191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #11287 `Type <- (Al<=0, Mg<=0.2, Si<=0.1) [RHS<=2]` | #11227, #11230, #11236, #11239, #11242, #11252, #11254, #11269, #11276, #11277, #11279, #11280 | condizione ridondante × 12 |
| RHS=Type, soglia 2 | #11286 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #11253, #11275 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11294, #11326, #11387, #11401 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11302 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #11295, #11388 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11324 `Type <- (Ba<=1, ID<=2, Na<=0.9) [RHS<=1]` | #11296, #11311, #11385 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11315 `Type <- (ID<=3, K<=0.9, Na<=0.8) [RHS<=1]` | #11297, #11310, #11327, #11335, #11389, #11407 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11330, #11354, #11375, #11377, #11395, #11397 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #11299 `Type <- (Al<=0.9, ID<=9, Na<=0) [RHS<=1]` | #11316, #11328, #11391 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11300, #11376, #11396 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11325, #11386, #11408 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11304 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #11305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11365 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #11307 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11336, #11347, #11390 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11348 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11404 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #11318, #11333, #11346, #11362, #11370, #11383, #11394 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11342, #11358, #11366, #11378 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11320 `Type <- (ID<=2, Si<=0.9) [RHS<=1]` | #11356, #11364, #11379 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11321 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #11339, #11398, #11399 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11331 `Type <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=1]` | #11369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11392 `Type <- (Al<=0.9, ID<=8, Na<=0.6, Si<=0.4) [RHS<=1]` | #11338, #11344 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11381, #11382, #11410 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11384, #11400 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11507, #11535, #11550, #11553, #11558, #11562, #11567, #11591, #11607, #11617, #11633, #11639 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11551 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #11414, #11634 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11429, #11437, #11454, #11528, #11554, #11635, #11641 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11417 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #11555, #11636, #11642 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11418 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #11468, #11592 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11419 `Type <- (Al<=0.9, ID<=2, Na<=0.2) [RHS<=0]` | #11538, #11557, #11563, #11638 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11420 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #11422, #11500 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11512 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #11423, #11427, #11428, #11435, #11436, #11442, #11443, #11451, #11452, #11453, #11457, #11510, #11530, #11537, #11549, #11605, #11624, #11627 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11556 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #11425, #11430, #11466, #11519, #11529 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11527 `Type <- (Al<=0.6, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11426, #11434, #11450 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11609 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #11459, #11460, #11461, #11470, #11594, #11608, #11625 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #11467 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #11644 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11476 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #11479 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11503 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #11580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11522 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11523, #11628 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11524 `Type <- (Al<=0.3, ID<=5, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11643 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #11569, #11576 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 11172 | `Type <- (Si<=0.9) [RHS<=6]` | 1046 |
| 11175 | `Type <- (Fe<=9) [RHS<=6]` | 1421 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 74.85%; il minimo è 74.85%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 7925 regole riduce il termine quadratico di circa **2.2 volte** ((11648/7925)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6214 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_3/soglia_9/rfd_potate_glass_43_3_soglia_9.csv`
