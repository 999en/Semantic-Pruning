# Potatura semantica delle RFD — glass_22_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_22_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 4105 |
| RFD rimosse | 1658 |
| Riduzione | 28.8% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 4105 |
| Cluster con più di una RFD | 646 |
| Cluster da una sola RFD | 3459 |
| RFD con donor set vuoto (non fuse) | 2896 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.97x |

## Lettura del risultato

La riduzione è 28.8% (1658 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 646 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 3 regole; rappresentante scelta: #4879 `Ba <- (Al<=0.6, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4851 | `Ba <- (Al<=0.6, Ca<=2, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | 5 | 79 | 0.1169 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 4879 | `Ba <- (Al<=0.6, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | 4 | 85 | 0.1585 | 0.0000 | **rappresentante** |

La regola #4851 ha 5 attributi LHS contro 4 di #4879, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #5722 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5722 | `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | 4 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 5724 | `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | 4 | 5 | 1.0000 | 0.2000 | sbilanciata (somma distanze 1.0000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #5722 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5724 (1.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #34 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #14, #15, #20, #21, #22, #23, #27, #28 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.5 | #112 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #113, #132, #173 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #178 `Mg <- (Ca<=0, ID<=1, Na<=0.6) [RHS<=0.5]` | #115, #123, #125, #127, #131, #134, #143, #169, #194, #202 | condizione ridondante × 10 |
| RHS=Mg, soglia 0.5 | #119 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #129, #135, #199 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #176, #184 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #155 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #185 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #159, #175, #196, #198 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #181 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #215 `Mg <- (Ca<=0, ID<=3, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #206, #236 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #258 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #251, #267, #279, #280, #299, #314 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #322 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #260, #269, #275, #316, #319, #325 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.2 | #341 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #327, #328, #337 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #494, #501, #522, #590, #612 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #495, #500, #523, #613, #688 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #502 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #607, #663 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #503 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #532, #544, #547, #606, #623, #647, #669, #687, #701, #712, #714 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #524 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #506, #653, #673 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #608 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #507, #520, #654, #674 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #610 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #509, #676 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #660, #681, #686, #691 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #513 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #531 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #667, #715 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #545 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #626 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #548 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #549, #690, #693 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #554 `Al <- (Ba<=0, Ca<=0, ID<=6, K<=0.3, Na<=0.1) [RHS<=0.6]` | #604, #645 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #576 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #555, #579 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #615, #685, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #622 `Al <- (Ba<=0, ID<=6, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #745, #756, #774, #885 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #759, #867, #877, #880 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #837 `Al <- (ID<=2, K<=0.6, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #755, #879, #897, #900, #914 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #846 `Al <- (ID<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=0.5]` | #790, #855, #870, #912 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #812 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #849, #882, #887, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #876 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=0.5]` | #854, #911 | condizione ridondante × 2 |
| RHS=Al, soglia 0.4 | #921 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #964, #965, #996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #974, #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #945 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #962, #975, #1004, #1006, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #1046 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1241 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #1246, #1250, #1253, #1255 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #1492 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #1366, #1386, #1618, #1622, #1688, #1689, #1802 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1418 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1896, #1897 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1524, #1892 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1371 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #1427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1527, #1646, #1653, #1693, #1696, #1893 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1373 `K <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1528, #1745 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1374 `K <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1654 `K <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1375, #1379 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1543 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1376, #1530, #1643, #1771 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1377 `K <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1529, #1690 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1424, #1426, #1552, #1553, #1900 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1640 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1383, #1548, #1676, #1901 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1387, #1558, #1735, #1806 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1388 `K <- (Ba<=0, ID<=3, Mg<=0.6, Si<=0.3) [RHS<=0.6]` | #1525 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1778, #1836 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1390 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1462, #1463, #1494, #1501, #1740 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1515 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1872, #1881 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1414, #1438, #1439, #1444, #1473, #1477, #1478, #1483, #1486, #1510, #1521, #1522, #1572, #1594, #1598, #1602, #1634, #1635, #1637, #1638, #1659, #1686, #1715, #1732, #1756, #1760, #1762, #1765, #1766, #1767, #1799, #1803, #1804, #1821, #1822, #1837, #1838, #1839, #1840, #1842, #1843, #1844, #1845, #1852, #1875, #1877, #1878, #1880, #1883 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1508, #1549, #1551, #1721, #1724, #1774, #1868 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1401, #1717, #1736, #1755, #1764 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1586 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #1402 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1403 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #1729 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1496, #1497 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1408 `K <- (Ca<=1, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1412, #1435, #1458, #1490, #1491, #1493, #1499, #1620, #1623, #1666, #1687, #1772, #1825, #1887 | condizione ridondante × 14 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422, #1773 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1777 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #1425 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1624 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1430, #1599 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1432 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #1495, #1504, #1641 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1433 `K <- (Al<=0.6, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1434 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #1741 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1440 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #1482, #1627, #1713, #1882 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1707 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1441, #1445 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1580, #1792 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1446 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1476, #1578, #1579, #1590, #1796, #1798 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456, #1607 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1457 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1610, #1728 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1526 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1575, #1595, #1671, #1779, #1797, #1856 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #1474 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.6]` | #1470, #1564 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1475, #1677, #1786, #1866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1761 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1479, #1589, #1794 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1600 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588, #1726 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1685 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #1503, #1684, #1730, #1731 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1511 `K <- (Al<=0.6, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1569, #1591, #1758 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1871 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1512, #1536, #1587, #1854 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1539 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1531, #1547, #1697, #1698 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1532 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1867 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1533, #1853 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1841 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1535 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1540 `K <- (Ca<=2, ID<=3, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1546, #1644 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1647, #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1648, #1890 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1858 `K <- (Al<=0.4, Ca<=3, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1554, #1576, #1592, #1593, #1668 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1562 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=0.6]` | #1669, #1675, #1706 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1817 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1667, #1705 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1876 `K <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1568, #1864, #1874 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1865 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1577, #1581, #1582, #1670, #1674, #1780, #1781, #1782, #1859, #1862 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #1673 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1583, #1783, #1861 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1805 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #1584, #1801, #1807, #1831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1603 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1613 `K <- (Ba<=1, ID<=3, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1754 `K <- (Ba<=1, Fe<=0, ID<=2, Na<=0.2) [RHS<=0.6]` | #1614 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1615 `K <- (Ba<=1, ID<=6, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1650 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1617, #1642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1621 `K <- (Ba<=0, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1691, #1746, #1769, #1770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1630 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1632, #1795 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1649 `K <- (Al<=0.1, ID<=5, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1656, #1727, #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1657 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=0.6) [RHS<=0.6]` | #1812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1658 `K <- (Al<=0.5, Ca<=1, ID<=3, Si<=0.6) [RHS<=0.6]` | #1828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1694 `K <- (Ca<=2, ID<=6, Mg<=0.3, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1695, #1699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1738 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #1719 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1788 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1723, #1725 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1787 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1747 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #1824, #1829, #1832 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1789 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #1811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1855, #1863 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1848 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1819 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1918, #1931, #1939, #1970, #1973, #1975, #1991, #2031, #2048 | condizione ridondante × 9 |
| RHS=K, soglia 0.5 | #1904 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #1979, #2008 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1905 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #2038, #2044, #2047 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #1908 `K <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #1909, #1927, #1989 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1967 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #1910 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1915 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #1959, #1960, #1963, #1985, #2018, #2028, #2037 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1992, #1996, #2020, #2032, #2043 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1940 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #1926, #1972, #2029 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1933 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #1948, #1951 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1941 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #1968, #1978, #1981, #2021, #2039 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1986 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #2002, #2011 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #2009 `K <- (Al<=0.6, Ca<=1, Mg<=0, Na<=0.1) [RHS<=0.5]` | #2027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2055 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #2090, #2131, #2145, #2189, #2192 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #2114 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #2060, #2155 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2196 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2066, #2190 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2205 `K <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2283, #2293, #2294 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #2215 `K <- (Al<=0.1, Ba<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2220, #2284, #2290, #2299 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2221 `K <- (Ca<=2, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2271 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #2256, #2257, #2258 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2311, #2331, #2442, #2445, #2449, #2454, #2459 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #2316 `K <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #2447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2323 `K <- (Ca<=1, ID<=6, Mg<=0, Na<=0.1) [RHS<=0.2]` | #2332 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2699 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2670 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.6) [RHS<=6]` | #2637, #2683, #2692 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2639 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #2649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2640 `Ca <- (Al<=0.6, K<=0.3, Si<=0.2) [RHS<=6]` | #2652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2641 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #2643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2645 `Ca <- (ID<=6, K<=0.5, Si<=0.6) [RHS<=6]` | #2698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2665 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #2646, #2653, #2680 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2650 `Ca <- (Al<=0.2, Ba<=0, Si<=0.6) [RHS<=6]` | #2657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2690 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2668 `Ca <- (Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2688 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2700 `Ca <- (Na<=0.6, Si<=0.6, Type<=1) [RHS<=6]` | #2678 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2684 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.6) [RHS<=6]` | #2685, #2695, #2696 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2701 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #2741, #2809 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2736 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #2702, #2774, #2776 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2704 `Ca <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=5]` | #2777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2705 `Ca <- (Al<=0.5, ID<=6, Na<=0.2) [RHS<=5]` | #2775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2782 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=5]` | #2713, #2726, #2780, #2781 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2823 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2717 `Ca <- (Mg<=0.6, Na<=0) [RHS<=5]` | #2733, #2740, #2792, #2819 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2718 `Ca <- (Al<=0.2, K<=0.6, Si<=0) [RHS<=5]` | #2719, #2721, #2744, #2746 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #2722 `Ca <- (Al<=0.3, K<=0, Si<=0.6) [RHS<=5]` | #2773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2768 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.5) [RHS<=5]` | #2723, #2724 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2725, #2826 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2750 `Ca <- (ID<=6, K<=0.1) [RHS<=5]` | #2727 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786, #2790 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2787, #2791 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2742 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #2738 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2743 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #2771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2811 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2763, #2802 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2762, #2799, #2827 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2764 `Ca <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=5]` | #2822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2765 `Ca <- (Al<=0.4, ID<=6, Si<=0.5) [RHS<=5]` | #2766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2794 `Ca <- (Al<=0.6, K<=0.1, Na<=0.6) [RHS<=5]` | #2788 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2796 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2807 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #2812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2814 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2831, #2862, #2863, #2871, #2911, #2932, #2941 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #2832 `Ca <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=4]` | #2853, #2873, #2916, #2917, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2874 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #2834, #2918, #2944 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2912 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2840 `Ca <- (Mg<=0.6, Si<=0.1, Type<=4) [RHS<=4]` | #2876, #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2894 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2868, #2906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2844, #2908 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2845 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=4]` | #2913, #2928 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2903 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.4, Type<=1) [RHS<=4]` | #2846, #2877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848, #2852 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2879 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2850 `Ca <- (K<=0.3, Na<=0.6, Si<=0.6, Type<=0) [RHS<=4]` | #2923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2919 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2851 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2857 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=4]` | #2883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2858 `Ca <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=4]` | #2872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2867 `Ca <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2905, #2907, #2925, #2931 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #2936 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=4]` | #2870, #2924, #2937 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2901 `Ca <- (Al<=0.3, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2880 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2884 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2886 `Ca <- (ID<=6, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2888 `Ca <- (ID<=4, K<=0.3, Na<=0.3) [RHS<=4]` | #2889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2897 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=4) [RHS<=4]` | #2926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2938 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2950 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #2948, #2952, #3115 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #2953, #3116 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3184 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=3]` | #2951, #3113 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2954 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #3056 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2955 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #2968, #2970, #2993, #3001, #3053, #3058, #3059, #3061, #3120, #3137, #3138, #3140, #3146, #3149, #3172, #3174, #3175, #3196, #3210 | condizione ridondante × 19 |
| RHS=Ca, soglia 3 | #2957 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2960 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.1) [RHS<=3]` | #3098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2962 `Ca <- (ID<=1, K<=0.4, Si<=0.6) [RHS<=3]` | #3197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2964 `Ca <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=3]` | #3167 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3013, #3105 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2966 `Ca <- (ID<=3, K<=0.6, Si<=0.3) [RHS<=3]` | #3014, #3104, #3153 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2967 `Ca <- (ID<=6, K<=0.5, Si<=0.2) [RHS<=3]` | #3011, #3102 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3023 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #2972, #3024, #3186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3077 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #2973, #3159 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3200 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.2, Si<=0.6) [RHS<=3]` | #2974 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3203 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #2975 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3198 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #2978 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #2979, #2983 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2980 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2984 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #2986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2985 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.5) [RHS<=3]` | #3069 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2987 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #3122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3039 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Si<=0.5) [RHS<=3]` | #2991 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3141 `Ca <- (Al<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #2992, #3067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #2994, #3049, #3156 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2997 `Ca <- (K<=0.6, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #3028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3002 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #2999, #3074, #3150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3130 `Ca <- (Al<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #3004, #3127 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3005 `Ca <- (Al<=0.6, ID<=6, K<=0.1, Na<=0.6) [RHS<=3]` | #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3054 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #3006 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3087 `Ca <- (ID<=6, Mg<=0.2, Na<=0.2) [RHS<=3]` | #3007 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3010 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #3088 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3195 `Ca <- (ID<=6, Na<=0.3, Si<=0.5) [RHS<=3]` | #3012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3017 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #3133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3020 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #3206 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3025 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #3125 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3063 `Ca <- (Al<=0.3, K<=0.6, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3027, #3071 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3030 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3033 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #3072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3037 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Si<=0.3) [RHS<=3]` | #3179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3038 `Ca <- (Al<=0.1, Ba<=0, ID<=6, Si<=0.6) [RHS<=3]` | #3093, #3163, #3193 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #3043 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.1) [RHS<=3]` | #3096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3168 `Ca <- (Ba<=2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3044, #3106, #3205 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #3045, #3170 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3046, #3047, #3199 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3154 `Ca <- (Ba<=0, K<=0.4, Mg<=0.6, Si<=0.1) [RHS<=3]` | #3048, #3050 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3073, #3142 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3131 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3065 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3124 `Ca <- (Al<=0.2, Na<=0.6, Si<=0.5, Type<=0) [RHS<=3]` | #3066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3078 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #3075, #3082, #3117 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3181 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3076, #3160 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3084 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #3110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3092 `Ca <- (Al<=0.6, ID<=6, Si<=0.3, Type<=0) [RHS<=3]` | #3162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3094 `Ca <- (Al<=0.2, ID<=6, Si<=0.5, Type<=0) [RHS<=3]` | #3164, #3165 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3095 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #3166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3101 `Ca <- (ID<=6, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=3]` | #3103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3107 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3169, #3171 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3111, #3112 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3185 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.6) [RHS<=3]` | #3114, #3183 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3118 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #3157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3139 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3151 `Ca <- (Mg<=0.3, Na<=0.1, Si<=0.6, Type<=4) [RHS<=3]` | #3148, #3176 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3189 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #3191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3295, #3536 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3222, #3330, #3495, #3532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3223 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3224 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3225, #3334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3227, #3383, #3570, #3571 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3596 `Ca <- (Al<=0.6, ID<=6, K<=0.1, Si<=0.3) [RHS<=2]` | #3228, #3501 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3260 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #3230, #3236, #3254, #3259, #3267, #3268, #3276, #3277, #3278, #3282, #3287, #3308, #3313, #3316, #3320, #3336, #3339, #3342, #3343, #3352, #3355, #3356, #3367, #3390, #3399, #3400, #3412, #3413, #3428, #3429, #3447, #3458, #3462, #3463, #3465, #3489, #3490, #3505, #3510, #3512, #3513, #3518, #3534, #3540, #3546, #3547, #3579, #3603, #3609, #3613, #3614, #3615, #3621 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #3231 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #3319 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3232 `Ca <- (Ba<=1, ID<=6, Mg<=0, Si<=0.3) [RHS<=2]` | #3369, #3448 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3269 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3620 `Ca <- (Ba<=0, ID<=6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3240 `Ca <- (Ba<=1, ID<=2, Mg<=0.6, Na<=0.2) [RHS<=2]` | #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3307 `Ca <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=2]` | #3241, #3449 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3450, #3483 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3417 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3244 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3245 `Ca <- (Al<=0, K<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3249, #3366, #3421, #3499, #3529 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3255 `Ca <- (ID<=6, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #3253, #3559 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3445 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3257 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3350 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3258, #3509, #3576 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3261 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=3) [RHS<=2]` | #3273, #3551 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3600 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3265 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3406 `Ca <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=2]` | #3270, #3392, #3543, #3545 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3548 `Ca <- (ID<=6, K<=0.6, Na<=0.2, Si<=0.3) [RHS<=2]` | #3272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3306, #3441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3288 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #3290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3389 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3289, #3460 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3297 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2) [RHS<=2]` | #3476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3299, #3403, #3550, #3630 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3305 `Ca <- (Al<=0.6, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #3300, #3393 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3302 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #3401, #3402, #3506, #3593 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #3500 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #3304, #3323, #3391, #3544, #3594 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3528 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3309, #3562 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3310 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3311, #3315 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3610 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #3312 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3395 `Ca <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3318 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3321 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3325 `Ca <- (K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3427, #3575 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3375 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3329, #3564 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3560 `Ca <- (Al<=0.6, Mg<=0, Na<=0.6, Type<=0) [RHS<=2]` | #3333, #3431 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3340 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #3344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3557 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3353, #3396, #3542, #3582 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3365 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3360, #3378 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3362 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3361, #3492 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3363 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3493 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3370 `Ca <- (Ba<=1, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.3) [RHS<=2]` | #3590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3371 `Ca <- (Ba<=0, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #3461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3624 `Ca <- (Ba<=1, ID<=6, Na<=0.3, Si<=0.2) [RHS<=2]` | #3372 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3377 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3381, #3494, #3497, #3531 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3384 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3491 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3388 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #3453, #3608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3394 `Ca <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.3) [RHS<=2]` | #3404, #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3437 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3435 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3443, #3553 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3438 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #3436, #3556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3455 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #3474 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3456 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #3457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3626 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #3473 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3502 `Ca <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3625 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3507, #3511, #3555 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3508, #3607, #3629 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3522 `Ca <- (Al<=0.5, ID<=1, Si<=0.6) [RHS<=2]` | #3586 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3524 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=2]` | #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3527 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #3526, #3530, #3563 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3541 `Ca <- (ID<=6, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3565 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3997 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #3633, #3730, #3743, #3832, #3961, #3963, #3965, #4200 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3635 `Ca <- (Al<=0.4, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3648 `Ca <- (Al<=0.5, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #3637, #3704 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3638, #3735, #3736, #4141 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3796 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3639 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3640 `Ca <- (Al<=0.4, ID<=4, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #4140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3714 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.6) [RHS<=1]` | #3641, #3717, #4117, #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3642 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3706, #3805, #3815, #3959 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3644 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3662, #3831 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3645 `Ca <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=1]` | #3825, #3826, #3969 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3646 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=1]` | #3822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3647 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3707, #3817, #3819 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3711 `Ca <- (ID<=6, K<=0.6, Mg<=0, Si<=0.2) [RHS<=1]` | #3649, #3828 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3919, #4234 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4018 `Ca <- (ID<=6, K<=0.1, Si<=0) [RHS<=1]` | #3657, #3712, #3713, #3726, #3727, #3733, #3767, #3778, #3779, #3850, #3870, #3883, #3909, #3910, #3939, #3940, #3941, #3999, #4013, #4036, #4043, #4085, #4096, #4120, #4133, #4146, #4155, #4157, #4187, #4188, #4189, #4190, #4191, #4215, #4243, #4252, #4253, #4256, #4259, #4273 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3664 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3678, #4075, #4080, #4081 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3666 `Ca <- (Al<=0.6, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4124 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]` | #3670 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3671, #4138, #4142 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3803 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #3672, #3673, #3675, #4136, #4137, #4139 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3674, #4029, #4031 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4073 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3676, #3677, #3679 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3680 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3682 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=1]` | #3794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3688 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3695 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3693, #3696, #4072, #4076, #4127 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3698 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3747, #4010 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3954 `Ca <- (ID<=6, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3949 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3823 `Ca <- (Al<=0.6, ID<=4, K<=0.2, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3705, #3814, #3824, #3958 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3715 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #3740, #4181, #4199, #4203 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #3716, #3830, #4261 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3935 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.5) [RHS<=1]` | #3719, #4268 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3848 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #3722, #3723, #3851, #3858 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #3724 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4086 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #3725, #4217 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3942 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #3836, #4269, #4272 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #4168 `Ca <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.6) [RHS<=1]` | #3731 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4210 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #3737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3738 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.6, Si<=0.4) [RHS<=1]` | #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3820 `Ca <- (Al<=0.6, ID<=6, K<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #3739, #3829 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3741, #3790, #3967, #4207 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4008 `Ca <- (Al<=0.6, ID<=1, Na<=0.4, Si<=0.6) [RHS<=1]` | #3749, #3946, #4164 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4082 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3750, #3786, #3809, #4090 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3874 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3752, #3880 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3753 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #4128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3878 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3755, #3906 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3758 `Ca <- (Ba<=1, K<=0, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=1]` | #4015 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3760 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #4223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3762 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3763, #3890, #4065, #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3987 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #3770, #3784 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3772 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #3783, #4225 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3774 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #3773, #3776 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3777 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3781 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=1]` | #3782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3968 `Ca <- (Ba<=1, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3791 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3970 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #3792 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3974 `Ca <- (Ba<=1, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3793 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3799 `Ca <- (Al<=0.6, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3800, #4023 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3802, #4028, #4162 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3807 `Ca <- (ID<=3, K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4211 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #3808 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3810 `Ca <- (Al<=0.6, ID<=6, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3951 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3811 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4134 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4119 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #3816, #4209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4202 `Ca <- (Al<=0.6, ID<=1, K<=0.4, Si<=0.6) [RHS<=1]` | #3833 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837, #4267 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3884, #3889 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3847 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #3864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #4057 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3937 `Ca <- (Al<=0.6, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #3855, #3868, #4049, #4066, #4084 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3856 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #3861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4172 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3863 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #4063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3866 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3867 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #3916 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4070 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #3869, #4069, #4176, #4177, #4178 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4258 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #3873, #4051 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4254 `Ca <- (Al<=0.6, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #3879, #3901, #3918 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #3882, #4044 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3888 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3895 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=1]` | #4108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4265 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=0.6) [RHS<=1]` | #3897, #3976 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3899 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #4266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3908, #4147, #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3914 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Na<=0.6, Si<=0.5, Type<=0) [RHS<=1]` | #3915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3922, #4130 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4166 `Ca <- (ID<=1, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3943, #3960, #4167, #4260 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3950 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4163 `Ca <- (ID<=2, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3952 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3956 `Ca <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4005 `Ca <- (Al<=0.3, ID<=6, Na<=0.1, Si<=0.1) [RHS<=1]` | #3962 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4079 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #3964, #4116 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3971 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3985 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #4148, #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3990 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #4038, #4039, #4270 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3992 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #4095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4017 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #4089 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4022 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.6) [RHS<=1]` | #4021, #4030 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4047 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4241 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Si<=0.5) [RHS<=1]` | #4046 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4247 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4050 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4052 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=1]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4067 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.1) [RHS<=1]` | #4175 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4103 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=1]` | #4106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4132 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4131, #4174 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4149 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #4153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4179 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #4150 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4151 `Ca <- (Al<=0.1, K<=0.6, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #4271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4219 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4182, #4184 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4183 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=1]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4220 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4222 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4226 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #4237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4232 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4275 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4277 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4656 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #4287, #4288, #4290, #4297, #4311, #4312, #4316, #4323, #4326, #4330, #4361, #4450, #4460, #4461, #4478, #4567, #4604, #4626, #4640, #4644 | condizione ridondante × 20 |
| RHS=Ca, soglia 0 | #4313 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #4289, #4303, #4304, #4305, #4306, #4363, #4398, #4407, #4408, #4410, #4443, #4445, #4454, #4455, #4465, #4470, #4473, #4474, #4481, #4488, #4535, #4536, #4541, #4555, #4566, #4594, #4599, #4602, #4605, #4606, #4607, #4622, #4623, #4624, #4625, #4636, #4639, #4642 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #4332 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4373 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4334 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4336, #4337, #4375, #4383, #4428 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4357 `Ca <- (Al<=0.4, ID<=1, K<=0, Na<=0.2) [RHS<=0]` | #4364, #4379, #4389, #4396, #4403, #4404, #4405, #4439, #4466, #4475, #4476, #4527, #4530 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4374 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4447 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4528 `Ca <- (ID<=2, K<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #4380, #4395, #4412, #4414, #4467, #4468 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #4385 `Ca <- (Al<=0.3, ID<=3, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0]` | #4397, #4406, #4411, #4617, #4619, #4620 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #4440 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #4452, #4453 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4608 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0]` | #4446 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4603 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #4449, #4618 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4483 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0, Si<=0.4) [RHS<=0]` | #4484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4501 `Ca <- (Al<=0.2, K<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #4503, #4540, #4559, #4561, #4666 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4513 `Ca <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.2, Type<=1) [RHS<=0]` | #4553 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4537 `Ca <- (Al<=0.1, K<=0, Mg<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0]` | #4546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4539 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #4558, #4564, #4565 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4575 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0]` | #4577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4610 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #4621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4680 `Ba <- (Type<=6) [RHS<=3]` | #4674, #4676, #4677, #4678 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4681 `Ba <- (Al<=0.6, ID<=6, Na<=0.6) [RHS<=2]` | #4726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4684 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4754, #4793 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4687 `Ba <- (Al<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #4750 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4702 `Ba <- (Ca<=4, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4690, #4745 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4694, #4743 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4695 `Ba <- (Al<=0.2, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4758 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4703 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4705 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4732 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.6) [RHS<=2]` | #4707, #4738, #4764, #4766 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4710 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4779, #4822 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4788 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4717, #4736 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4781, #4809 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4722 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #4729, #4756, #4784, #4823 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4737 `Ba <- (Ca<=2, K<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #4811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4744, #4777, #4778 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4749, #4757 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4755 `Ba <- (Al<=0.2, Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4759, #4761, #4772, #4773, #4774, #4799 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4765 `Ba <- (Ca<=2, ID<=6, Si<=0.6) [RHS<=2]` | #4790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4786 `Ba <- (K<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #4806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4795 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #4798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4807 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #5032 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4886, #4994, #5043 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4833 `Ba <- (Ca<=1, ID<=6, K<=0.6, Na<=0.4) [RHS<=1]` | #4842, #4919, #4920, #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4837, #4881, #4991, #4992, #4995, #5002, #5016, #5020, #5029, #5047 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #4839 `Ba <- (Al<=0.6, Na<=0.1, Si<=0.4) [RHS<=1]` | #5051 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4844 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #5024, #5072 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4848 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #5071 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4981, #5046 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4879 `Ba <- (Al<=0.6, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4923 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4860 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #4852, #4871, #4951, #4962, #4966, #5041, #5060, #5061 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855, #4980 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4857 `Ba <- (Al<=0.6, K<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4859 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #4943 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4863 `Ba <- (K<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #4970, #5088 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4864 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4865 `Ba <- (Ca<=2, Mg<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899, #4906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #4927, #5064 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4990, #5073 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5056 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #4884 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4887, #4957 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4977 `Ba <- (Ca<=2, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #4888, #5080 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4889 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.6, Si<=0.1, Type<=1) [RHS<=1]` | #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4963 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4897 `Ba <- (Ca<=1, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=1]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978, #5018 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5017, #5031, #5079 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4905 `Ba <- (ID<=6, K<=0.1, Mg<=0.6) [RHS<=1]` | #4926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #4975, #5005 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4952 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #4915, #4917 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5082 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #4918 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4921 `Ba <- (Al<=0.6, ID<=4, Mg<=0.6, Na<=0.5) [RHS<=1]` | #5074, #5075, #5076 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #4925 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #5070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #4942, #5077, #5085 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4940 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5083, #5084 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4941 `Ba <- (Al<=0.1, ID<=4, Na<=0.6, Type<=0) [RHS<=1]` | #5078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #4946, #5009 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4948 `Ba <- (Al<=0.6, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4983, #5055 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4971 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #4959, #5033 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4969 `Ba <- (Ca<=2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4967, #4998, #5000 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4972 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #4974, #5034 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5019 `Ba <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4979, #5087 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #5004 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5014 `Ba <- (Al<=0, Mg<=0.6, Si<=0.5, Type<=1) [RHS<=1]` | #5044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5048 `Ba <- (Al<=0.2, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #5015, #5021, #5045 | sbilanciata × 3 |
| RHS=Ba, soglia 0 | #5090 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #5092, #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5094 `Ba <- (Al<=0.3, ID<=6, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5135, #5137, #5146, #5167, #5168, #5169, #5207, #5209, #5248 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 0 | #5102 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #5216, #5217, #5261, #5269 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5105, #5177, #5215, #5262 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5106 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #5158 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5108 `Ba <- (Al<=0.1, K<=0.3, Na<=0.6, Si<=0.1) [RHS<=0]` | #5200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5109 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.2) [RHS<=0]` | #5201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5114 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #5123, #5152, #5155 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5116 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #5156, #5157, #5182, #5183, #5197 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #5124 `Ba <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.1) [RHS<=0]` | #5213 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5136 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.6, Si<=0.6) [RHS<=0]` | #5141, #5148, #5272 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5218 `Ba <- (Al<=0.3, ID<=2, K<=0.6, Si<=0.1) [RHS<=0]` | #5144, #5145, #5147, #5208, #5258, #5260, #5271 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5252 `Ba <- (Al<=0.3, ID<=6, Na<=0.3, Si<=0.1) [RHS<=0]` | #5259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5445 `Type <- (RI<=0.6) [RHS<=6]` | #5442, #5446, #5447 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #5449 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5451, #5459, #5462, #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5465, #5473, #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5508 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #5490, #5491 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #5546 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #5492, #5494, #5505, #5515, #5516, #5517, #5535, #5536, #5537, #5539, #5540, #5547 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5553 `Type <- (Al<=0.6, ID<=3, Na<=0.6) [RHS<=1]` | #5585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5586, #5587 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5555 `Type <- (Al<=0.6, ID<=6, Na<=0.5) [RHS<=1]` | #5559, #5566, #5592, #5593, #5596 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 1 | #5556 `Type <- (Al<=0.6, Ca<=1, ID<=3) [RHS<=1]` | #5557, #5580, #5590 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560, #5594 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #5561 `Type <- (ID<=2, Si<=0.6) [RHS<=1]` | #5568, #5577, #5578 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5562 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #5573, #5579 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #5581 `Type <- (Al<=0.6, ID<=2) [RHS<=1]` | #5565 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5575 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #5569 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5582 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #5583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5591 `Type <- (Ca<=2, ID<=3, Na<=0.6) [RHS<=1]` | #5595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5599 `Type <- (ID<=1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5603, #5616, #5633, #5681, #5697, #5703, #5732, #5747 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5601 `Type <- (ID<=2, Mg<=0, Na<=0.6) [RHS<=0]` | #5618, #5643, #5655 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5607 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #5608, #5609, #5611, #5612, #5614, #5620, #5639, #5648, #5661, #5663, #5664, #5670, #5673, #5674, #5675, #5679, #5689, #5691, #5700, #5701, #5702, #5711, #5714, #5715, #5745, #5750, #5752, #5755, #5757 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5680 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #5610, #5624, #5630, #5638, #5653, #5660, #5688, #5690, #5708, #5728, #5756, #5759 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5629 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.6) [RHS<=0]` | #5613 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5623, #5721 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5637, #5651, #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5647 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.6) [RHS<=0]` | #5642, #5652 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5649 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=0.6) [RHS<=0]` | #5654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5722 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #5659, #5724, #5733, #5736, #5742 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5677 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #5692 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5723 `Type <- (Ca<=1, ID<=5, K<=0, Mg<=0.1) [RHS<=0]` | #5725, #5734, #5735, #5738, #5740 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #5726 `Type <- (Al<=0.6, ID<=2, K<=0) [RHS<=0]` | #5739 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4672 | `Ba <- (Al<=0.6) [RHS<=3]` | 568 |
| 4677 | `Ba <- (RI<=0.6) [RHS<=3]` | 840 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 68.27%; il minimo è 68.27%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 4105 regole riduce il termine quadratico di circa **2.0 volte** ((5763/4105)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 2896 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_3/soglia_6/rfd_potate_glass_22_3_soglia_6.csv`
