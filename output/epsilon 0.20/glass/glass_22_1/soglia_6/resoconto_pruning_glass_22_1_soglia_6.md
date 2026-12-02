# Potatura semantica delle RFD — glass_22_1, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_22_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 5015 |
| RFD rimosse | 748 |
| Riduzione | 13.0% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 5015 |
| Cluster con più di una RFD | 188 |
| Cluster da una sola RFD | 4827 |
| RFD con donor set vuoto (non fuse) | 4633 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.32x |

## Lettura del risultato

La riduzione è 13.0% (748 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 188 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 2 regole; rappresentante scelta: #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4867 | `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | 4 | 105 | 0.0000 | 0.0000 | **rappresentante** |
| 4899 | `Ba <- (Ca<=1, K<=0.6, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | 5 | 105 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4899 ha 5 attributi LHS contro 4 di #4867, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Fe, soglia RHS=1. Cluster di 6 regole; rappresentante scelta: #5284 `Fe <- (Type<=6) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5276 | `Fe <- (Al<=0.6) [RHS<=1]` | 1 | 172 | 0.9548 | 0.1952 | sbilanciata (somma distanze 0.9548 contro 0.2382) |
| 5280 | `Fe <- (K<=0.6) [RHS<=1]` | 1 | 205 | 0.3094 | 0.0287 | sbilanciata (somma distanze 0.3094 contro 0.2382) |
| 5284 | `Fe <- (Type<=6) [RHS<=1]` | 1 | 210 | 0.2382 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #5284 ha la somma di distanze minima (0.2382). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5276 (0.9548). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #20 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #14, #15, #21, #23, #27 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.5 | #42 `Na <- (Al<=0, ID<=6, K<=0.6, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #47, #49 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #92 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #104 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #131 `Mg <- (Ca<=2, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #155 `Mg <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.5]` | #159, #175, #176 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #185 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #302 `Mg <- (Al<=0.1, ID<=4, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #276, #291, #303 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #295 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #299, #320 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #384 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #327 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #1168 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1175, #1181 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1205 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1237 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #1241 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #1253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1367 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #1366, #1371, #1372, #1373, #1374, #1375, #1376, #1378, #1379, #1381, #1386, #1388, #1389, #1405, #1407, #1408, #1410, #1411, #1423, #1424, #1426, #1427, #1430, #1433, #1441, #1442, #1443, #1445, #1446, #1448, #1449, #1456, #1458, #1468, #1469, #1470, #1471, #1472, #1474, #1475, #1476, #1479, #1484, #1485, #1488, #1496, #1497, #1498, #1500, #1502, #1508, #1509, #1511, #1512, #1527, #1528, #1530, #1531, #1532, #1534, #1535, #1536, #1537, #1538, #1539, #1540, #1542, #1543, #1544, #1546, #1547, #1548, #1549, #1551, #1552, #1553, #1554, #1560, #1567, #1568, #1571, #1575, #1576, #1577, #1578, #1579, #1580, #1581, #1582, #1583, #1584, #1587, #1590, #1592, #1593, #1595, #1599, #1600, #1607, #1609, #1611, #1612, #1613, #1614, #1615, #1616, #1617, #1618, #1619, #1620, #1621, #1622, #1623, #1624, #1625, #1626, #1628, #1630, #1631, #1632, #1633, #1636, #1639, #1640, #1642, #1643, #1644, #1646, #1648, #1650, #1651, #1652, #1653, #1654, #1655, #1656, #1657, #1658, #1667, #1668, #1669, #1670, #1671, #1672, #1673, #1674, #1675, #1676, #1677, #1684, #1693, #1694, #1695, #1696, #1697, #1698, #1699, #1707, #1711, #1729, #1745, #1747, #1758, #1759, #1761, #1763, #1769, #1770, #1771, #1772, #1774, #1778, #1779, #1780, #1781, #1782, #1783, #1789, #1792, #1793, #1794, #1795, #1796, #1797, #1798, #1805, #1807, #1811, #1812, #1814, #1819, #1824, #1828, #1829, #1832, #1836, #1841, #1848, #1851, #1854, #1855, #1856, #1857, #1858, #1859, #1860, #1861, #1862, #1863, #1864, #1865, #1866, #1868, #1871, #1872, #1873, #1874, #1876, #1881, #1884, #1885, #1889, #1890, #1891, #1893, #1894, #1900, #1901 | condizione ridondante × 222; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #1383 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #1434, #1506, #1688, #1690, #1691, #1741, #1746 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1586 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #1385, #1402 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1396, #1569, #1787 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1726, #1788 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1415 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1412, #1687, #1689 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1435 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1660 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #1457, #1685, #1714, #1731 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1888 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1720 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1481, #1801, #1802, #1831 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1491 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.6) [RHS<=0.6]` | #1499, #1666, #1825 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1493 `K <- (Al<=0.6, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #1555, #1564 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1503, #1730 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1515 `K <- (Al<=0.6, Ca<=3, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1591 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1588, #1589 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1526 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #1727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1738 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #1562, #1706, #1719, #1816, #1817 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1563 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Type<=4) [RHS<=0.6]` | #1565, #1705 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1570 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #1603, #1786 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1721 `K <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=0.6]` | #1724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1723 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #1725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1911, #1918, #1919, #1923, #1924, #1926, #1931, #1933, #1939, #1940, #1948, #1949, #1951, #1958, #1970, #1972, #1973, #1975, #1991, #1992, #1996, #1999, #2009, #2020, #2024, #2027, #2029, #2031, #2032, #2033, #2036, #2038, #2043, #2048 | condizione ridondante × 34 |
| RHS=K, soglia 0.4 | #2069 `K <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #2080, #2082, #2091, #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2220, #2221, #2244, #2283, #2284, #2290, #2293, #2294, #2299 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2323 `K <- (Ca<=1, ID<=6, Mg<=0, Na<=0.1) [RHS<=0.2]` | #2311, #2316, #2324, #2331, #2332, #2333, #2334, #2339, #2344, #2365, #2392, #2395, #2442, #2444, #2445, #2447, #2449, #2459 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 3 | #4680 `Ba <- (Type<=6) [RHS<=3]` | #4674, #4676, #4677, #4678 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4684 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4702 `Ba <- (Ca<=4, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4690, #4745 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4691, #4694, #4743 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4695 `Ba <- (Al<=0.2, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4697 `Ba <- (K<=0, Mg<=0.6) [RHS<=2]` | #4741 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4786 `Ba <- (K<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #4698, #4758, #4787 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4700 `Ba <- (ID<=4, Na<=0.4) [RHS<=2]` | #4819 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4703 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4705 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4738 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.6) [RHS<=2]` | #4707, #4710, #4764, #4766, #4769, #4772, #4773 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4709 `Ba <- (Al<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #4797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4711 `Ba <- (K<=0.4, Si<=0.6, Type<=4) [RHS<=2]` | #4806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4779 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4728, #4751 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4717 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4781, #4809 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4724 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #4733 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4726 `Ba <- (Al<=0.6, ID<=6, Si<=0.6) [RHS<=2]` | #4790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4759 `Ba <- (Al<=0.1, Ca<=1, K<=0.6) [RHS<=2]` | #4732, #4799 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4808 `Ba <- (Ca<=2, K<=0.6, Si<=0.5) [RHS<=2]` | #4737 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4740 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #4744, #4778 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4761, #4774 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4815 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #4775 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4780 `Ba <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=2]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4785 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4788 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4793 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4803 `Ba <- (Ca<=4, Na<=0, Si<=0.6) [RHS<=2]` | #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4807 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4826 `Ba <- (Al<=0.1, ID<=3, Na<=0.6) [RHS<=1]` | #5079 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #4833, #4842, #5085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4838 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #4845, #4848, #4858, #4935, #4961, #5025, #5049, #5071 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4841 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=1]` | #4869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #4930, #5022, #5067 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4859 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #4943, #4975, #5005 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4863 `Ba <- (K<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4864 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865, #4996 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4866 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4, Type<=2) [RHS<=1]` | #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4899 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4875 `Ba <- (Al<=0.6, Na<=0, Type<=0) [RHS<=1]` | #4949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #4877, #5004 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #4990 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4883 `Ba <- (ID<=6, K<=0.6, Mg<=0.3, Si<=0.2) [RHS<=1]` | #5018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4886 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #4994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4977 `Ba <- (Ca<=2, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #4888, #4979, #4981, #5019 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4889 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.6, Si<=0.1, Type<=1) [RHS<=1]` | #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4897 `Ba <- (Ca<=1, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=1]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5031 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4903 `Ba <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=1]` | #5046 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #5014, #5044 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4919 `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4921 `Ba <- (Al<=0.6, ID<=4, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4926 `Ba <- (Ca<=3, ID<=6, K<=0.1) [RHS<=1]` | #5065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4927 `Ba <- (Ca<=4, ID<=6, K<=0) [RHS<=1]` | #5064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4928 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #5038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4940 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5083, #5084 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4941 `Ba <- (Al<=0.1, ID<=4, Na<=0.6, Type<=0) [RHS<=1]` | #5078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4942 `Ba <- (Al<=0.6, ID<=4, Na<=0.4, Type<=0) [RHS<=1]` | #5074, #5075, #5076, #5077 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4946 `Ba <- (K<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #4954, #5009 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4948 `Ba <- (Al<=0.6, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #5055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #5032, #5033 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4960 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #5034 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4969 `Ba <- (Ca<=2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4972 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #4974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #5008, #5069 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5021 `Ba <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #5045, #5048 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5073 `Ba <- (Al<=0.6, K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #5088 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5080 `Ba <- (Al<=0.6, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #5087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5200 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5094, #5135, #5146, #5167, #5169, #5207, #5209, #5248, #5252, #5261, #5269 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5104 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5105, #5137, #5144, #5145, #5147, #5168, #5177, #5208, #5215, #5218, #5258, #5259, #5260, #5262, #5271 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #5107 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0]` | #5198, #5199 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5243 `Ba <- (Al<=0.1, ID<=6, K<=0) [RHS<=0]` | #5109, #5111, #5112, #5114, #5116, #5117, #5123, #5124, #5141, #5142, #5152, #5155, #5156, #5157, #5158, #5182, #5183, #5197, #5201, #5213, #5249, #5272 | condizione ridondante × 22 |
| RHS=Ba, soglia 0 | #5150 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.6) [RHS<=0]` | #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5204 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.6, Na<=0) [RHS<=0]` | #5206, #5246, #5247 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5227 `Ba <- (Al<=0.1, Mg<=0.6, Na<=0, Si<=0.6) [RHS<=0]` | #5228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5284 `Fe <- (Type<=6) [RHS<=1]` | #5276, #5278, #5280, #5281, #5282 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #5320 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #5286, #5289, #5321, #5352, #5358, #5409, #5421 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5287, #5340, #5353, #5422 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5359 `Fe <- (ID<=5, K<=0.6, Na<=0.3) [RHS<=0]` | #5288, #5431 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5291 `Fe <- (Al<=0.6, Na<=0.4, Si<=0.4) [RHS<=0]` | #5292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5330 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #5293, #5299, #5314, #5337, #5368, #5385 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #5294, #5331 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5307 `Fe <- (Al<=0.2, Ca<=1, Na<=0.6) [RHS<=0]` | #5296, #5312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5297 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #5350, #5419, #5437 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #5351 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #5300, #5372, #5406 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5342, #5367, #5387, #5435 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5338 `Fe <- (Al<=0.6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5302, #5317, #5332 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5303 `Fe <- (Mg<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5411 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #5304, #5333, #5365, #5407 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5308 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #5322, #5363, #5405, #5423 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5309 `Fe <- (ID<=1, Na<=0.4) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5336 `Fe <- (Al<=0.2, Mg<=0.6, Si<=0.6) [RHS<=0]` | #5313, #5329, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5438 `Fe <- (Al<=0.2, Type<=0) [RHS<=0]` | #5316 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5319 `Fe <- (ID<=6, K<=0.1) [RHS<=0]` | #5393, #5394 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5343, #5369 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5327 `Fe <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5345, #5356 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5334 `Fe <- (Al<=0.5, ID<=6, Si<=0.1) [RHS<=0]` | #5335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5374, #5378 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5392 `Fe <- (ID<=6, Mg<=0.6, Type<=0) [RHS<=0]` | #5341, #5348 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5346 `Fe <- (ID<=6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5354, #5360, #5376, #5383 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5364, #5382, #5390, #5391, #5404, #5425 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #5371 `Fe <- (Ca<=2, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5375 `Fe <- (Ca<=2, ID<=4, K<=0.6) [RHS<=0]` | #5379, #5430, #5432 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5426 `Fe <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=0]` | #5377 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5381 `Fe <- (Al<=0.2, Mg<=0.6, Type<=1) [RHS<=0]` | #5420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5428 `Fe <- (K<=0, Si<=0.6) [RHS<=0]` | #5389 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5445 `Type <- (RI<=0.6) [RHS<=6]` | #5442, #5446, #5447 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #5449 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5451, #5457, #5459, #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5546 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #5492, #5502, #5515, #5516, #5517, #5530, #5535, #5537, #5547 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5495 `Type <- (Al<=0, Ca<=3, Na<=0.1, Si<=0.1) [RHS<=2]` | #5494, #5500, #5505, #5536, #5539, #5540 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5553 `Type <- (Al<=0.6, ID<=3, Na<=0.6) [RHS<=1]` | #5558, #5565, #5568, #5585, #5591, #5595 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5555 `Type <- (Al<=0.6, ID<=6, Na<=0.5) [RHS<=1]` | #5559, #5560, #5566, #5570, #5586, #5592, #5594, #5596 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5582 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #5556 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5562 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #5573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5578 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #5571 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5672 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #5606, #5619, #5627, #5636, #5639, #5650, #5657, #5662, #5664, #5678, #5680, #5749, #5758 | condizione ridondante × 13 |
| RHS=Type, soglia 0 | #5607 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #5620, #5679, #5750 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5624 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #5608, #5609, #5610, #5647, #5648, #5649, #5660, #5661, #5663, #5688, #5689, #5691, #5692, #5700, #5701, #5708, #5711, #5714, #5722, #5723, #5733, #5734, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 11 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5611, #5612, #5637, #5651, #5673, #5674, #5702, #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5745 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #5614 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5630 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5638, #5653, #5755, #5756, #5757, #5759 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5697, #5721, #5732 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4672 | `Ba <- (Al<=0.6) [RHS<=3]` | 478 |
| 4678 | `Ba <- (Fe<=6) [RHS<=3]` | 836 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 56.82%; il minimo è 56.82%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 5015 regole riduce il termine quadratico di circa **1.3 volte** ((5763/5015)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4633 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_1/soglia_6/rfd_potate_glass_22_1_soglia_6.csv`
