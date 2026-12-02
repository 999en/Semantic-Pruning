# Potatura semantica delle RFD — glass_22_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_22_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 4217 |
| RFD rimosse | 1546 |
| Riduzione | 26.8% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 4217 |
| Cluster con più di una RFD | 503 |
| Cluster da una sola RFD | 3714 |
| RFD con donor set vuoto (non fuse) | 3188 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.87x |

## Lettura del risultato

La riduzione è 26.8% (1546 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 503 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4866 | `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4, Type<=2) [RHS<=1]` | 4 | 139 | 0.2614 | 0.0935 | sbilanciata (somma distanze 0.2614 contro 0.1959) |
| 4867 | `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | 4 | 126 | 0.1959 | 0.0000 | **rappresentante** |
| 4899 | `Ba <- (Ca<=1, K<=0.6, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | 5 | 124 | 0.1973 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4899 ha 5 attributi LHS contro 4 di #4867, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 24 regole; rappresentante scelta: #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1490 | `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | 4 | 10 | 1.2364 | 0.0000 | **rappresentante** |
| 1491 | `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.6) [RHS<=0.6]` | 4 | 10 | 1.2364 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1493 | `K <- (Al<=0.6, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | 4 | 9 | 2.9727 | 0.1000 | sbilanciata (somma distanze 2.9727 contro 1.2364) |
| 1807 | `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.6) [RHS<=0.6]` | 4 | 10 | 1.9364 | 0.1000 | sbilanciata (somma distanze 1.9364 contro 1.2364) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1490 ha la somma di distanze minima (1.2364). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1493 (2.9727). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.6 | #92 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #104, #106 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #191 `Mg <- (ID<=1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #118, #185, #196, #198 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #119, #129, #135 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #176, #184 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #136 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #140, #141, #142, #174 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #159 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #228 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #222, #229, #240, #241 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #260 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #318 `Mg <- (Al<=0.1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #276, #291, #302, #303 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #319 `Mg <- (Al<=0.3, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #325 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #374 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #357, #358, #359, #393, #394 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #422 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #401 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #448 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #526 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #472, #479 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #558 `Al <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.6]` | #473, #567 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #485 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #477, #499, #502, #533, #543, #545, #546, #575, #592, #607, #609, #621, #625, #626, #663, #677, #678, #694 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #589 `Al <- (ID<=2, K<=0.6, Na<=0) [RHS<=0.6]` | #494, #501, #505, #508, #519, #521, #522, #564, #572, #573, #577, #583, #590, #594, #595, #599, #614, #634, #646, #648, #655, #668, #675, #689, #696, #697, #702, #710, #713 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #495, #500, #513, #523, #524, #531, #613, #667, #685, #715 | condizione ridondante × 10 |
| RHS=Al, soglia 0.6 | #503 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #532, #544, #547, #606, #623, #647, #669, #687, #701, #712, #714 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #653, #673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #520 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #507, #509, #548, #549, #555, #576, #579, #608, #610, #654, #674, #676, #693 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #660, #681, #682, #684, #686 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #550, #612, #698, #699 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #574 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #622 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #615, #679, #688, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #691 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #624 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #797 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #719, #811 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #739 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #740, #744, #746, #748, #757, #773, #774, #789, #813, #817, #828, #830, #831, #844, #851, #864, #871, #881, #884, #890, #895, #902, #903, #913 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Al, soglia 0.5 | #819 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #742, #752, #779, #783, #790, #818, #834, #846, #853, #855, #863, #870, #878, #898, #912 | condizione ridondante × 15 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #759, #812, #837, #849, #862, #865, #867, #877, #880, #882, #887, #892, #897, #900, #914 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #756 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #876 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=0.5]` | #854, #911 | condizione ridondante × 2 |
| RHS=Al, soglia 0.4 | #970 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #915, #921, #964, #965, #967, #973, #996, #1014, #1015, #1027, #1028 | condizione ridondante × 11 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #945, #962, #974, #975, #1003, #1004, #1006, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #952 `Al <- (Ca<=2, ID<=6, Mg<=0.6, Na<=0, Si<=0.1) [RHS<=0.4]` | #954, #959, #983, #989, #1009, #1011, #1013, #1025, #1030 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #1041 `Al <- (Ca<=2, ID<=5, Na<=0, Si<=0.1) [RHS<=0.3]` | #1043, #1044, #1047, #1051, #1057, #1065, #1069, #1071, #1074, #1079, #1081, #1089, #1092 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #1046 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1066, #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #1102 `Al <- (ID<=1, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #1117, #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.1 | #1155 `Al <- (Ca<=2, ID<=1, Na<=0, Si<=0.1) [RHS<=0.1]` | #1160, #1161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1189 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1240 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.5]` | #1246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1366, #1412, #1491, #1492, #1493, #1544, #1584, #1618, #1620, #1622, #1657, #1666, #1687, #1688, #1689, #1772, #1801, #1802, #1805, #1807, #1812, #1825, #1831 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1418, #1502, #1523 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1387, #1466, #1467, #1524, #1545, #1558, #1559, #1649, #1728, #1735, #1806, #1888, #1892 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1527, #1690, #1693, #1696 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1747 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #1373, #1528, #1745, #1824, #1829, #1832 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1386 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1374, #1378, #1531, #1532, #1538, #1539, #1691, #1698, #1746, #1769 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1375, #1389, #1615, #1648, #1654, #1656, #1695, #1727, #1778, #1789, #1811, #1836, #1890, #1891, #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1376, #1379, #1530, #1543, #1560, #1617, #1619, #1642, #1643, #1699, #1771 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1432 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #1377, #1495, #1504, #1529, #1641, #1645 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1737 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #1380, #1480, #1710, #1716, #1718, #1815, #1818 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1814 `K <- (Al<=0.2, Ca<=1, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1381, #1423, #1426, #1509, #1900 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1708 `K <- (Ca<=1, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1382, #1429, #1431, #1518, #1629, #1768, #1775, #1784, #1846 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1383 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #1819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1385 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1388 `K <- (Ba<=0, ID<=3, Mg<=0.6, Si<=0.3) [RHS<=0.6]` | #1651, #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1897 `K <- (Ca<=1, ID<=2, Na<=0.6) [RHS<=0.6]` | #1390, #1463, #1740 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1515 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1871, #1872, #1881 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1508, #1551, #1724, #1868 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1400 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1870 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1403 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #1719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1574 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #1407, #1410, #1496, #1540, #1546, #1644, #1658, #1828 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1408, #1435, #1458, #1499, #1623, #1887 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1749 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #1409, #1459, #1460, #1461, #1605, #1664, #1742, #1743, #1752, #1790, #1800, #1808, #1809, #1810, #1826, #1827, #1834, #1898 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1411 `K <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #1433, #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422, #1425, #1533, #1853 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1424 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1707 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1430 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1652 `K <- (Al<=0.6, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1434, #1646, #1655, #1889 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1441 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1624, #1874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1577, #1580, #1581, #1582, #1780, #1781, #1782, #1792, #1865 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1445, #1511, #1569, #1591, #1758, #1787, #1864, #1876 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1446, #1668, #1671, #1856, #1858 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1661 `K <- (Ca<=0, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1447, #1450, #1455, #1712 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1630, #1855 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1457, #1631, #1675, #1731, #1863 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456, #1503, #1730 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1462, #1494, #1501, #1830 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1470 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.6]` | #1793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1474 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.6]` | #1564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1475, #1677, #1786, #1866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1476, #1554, #1575, #1576, #1578, #1579, #1590, #1592, #1593, #1595, #1779, #1795, #1796, #1798 | condizione ridondante × 14 |
| RHS=K, soglia 0.6 | #1603 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1479, #1583, #1589, #1636, #1670, #1673, #1674, #1761, #1783, #1794, #1859, #1861, #1862 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1571 `K <- (Al<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1600 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588, #1723, #1725, #1726, #1788 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1497 `K <- (Al<=0.6, ID<=3, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1512 `K <- (Al<=0.2, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1536, #1587, #1854 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1711 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1535, #1841 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1647, #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1621, #1697, #1770 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1774 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #1549, #1721 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1562, #1607, #1669, #1706 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1817 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1565, #1705 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1848 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1640, #1676, #1901 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1653 `K <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1667 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1703 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #1680, #1681, #1753 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1903 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #1904, #1962, #1979, #2008, #2044 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1905 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #1908, #1927, #1978, #1989, #2021, #2047 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1918, #1930, #1939, #1970, #1973, #1975, #1991, #2031, #2048, #2050 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1941 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #1909, #1968, #1981, #2039, #2049 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1940 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #1992, #1996, #2020, #2029, #2032, #2043 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2055 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #2066, #2090, #2121, #2131, #2145, #2189, #2190, #2192, #2193, #2196 | condizione ridondante × 10 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2220, #2221, #2244, #2283, #2284, #2290, #2293, #2294, #2299 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2454 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #2464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638, #2650 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2640 `Ca <- (Al<=0.6, K<=0.3, Si<=0.2) [RHS<=6]` | #2641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2645 `Ca <- (ID<=6, K<=0.5, Si<=0.6) [RHS<=6]` | #2666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2646 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2690 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2668 `Ca <- (Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2676, #2686 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #2670 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.6) [RHS<=6]` | #2688 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672, #2675 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2700 `Ca <- (Na<=0.6, Si<=0.6, Type<=1) [RHS<=6]` | #2678 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2683 `Ca <- (Al<=0.6, Ba<=1, K<=0.3, Si<=0.6) [RHS<=6]` | #2684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2692 `Ca <- (Al<=0.6, K<=0.3, Si<=0.6, Type<=4) [RHS<=6]` | #2696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2704 `Ca <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=5]` | #2777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2705 `Ca <- (Al<=0.5, ID<=6, Na<=0.2) [RHS<=5]` | #2744, #2775 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2713 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.3) [RHS<=5]` | #2782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2779, #2823 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2715 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.6, Type<=4) [RHS<=5]` | #2824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2718 `Ca <- (Al<=0.2, K<=0.6, Si<=0) [RHS<=5]` | #2721, #2734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2719 `Ca <- (Al<=0.6, K<=0.4, Si<=0) [RHS<=5]` | #2728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2723 `Ca <- (Mg<=0.6, Si<=0.6, Type<=1) [RHS<=5]` | #2724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2725 `Ca <- (Mg<=0.6, Si<=0.2, Type<=4) [RHS<=5]` | #2826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2781 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #2726 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2730, #2785 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2801 `Ca <- (K<=0.4, Na<=0.6, Si<=0.6) [RHS<=5]` | #2732, #2787 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2753 `Ca <- (Na<=0, Si<=0.6) [RHS<=5]` | #2733, #2792 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2743 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #2771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2758, #2762, #2799 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2759 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2761 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #2798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2763 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #2802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2768 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.5) [RHS<=5]` | #2796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2811 `Ca <- (Al<=0.6, ID<=4, K<=0.4) [RHS<=5]` | #2812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2814 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2821 `Ca <- (ID<=6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2831, #2871, #2911 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #2832 `Ca <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=4]` | #2873, #2917 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2834 `Ca <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=4]` | #2874, #2918 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2835 `Ca <- (Al<=0, Na<=0.6, Si<=0.4) [RHS<=4]` | #2900, #2914 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2912, #2926 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2842 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Type<=4) [RHS<=4]` | #2906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2844 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2913 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.6) [RHS<=4]` | #2845, #2928, #2936 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2920 `Ca <- (K<=0, Na<=0.4, Si<=0.6) [RHS<=4]` | #2848, #2921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2879, #2880 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2945 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #2851 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2858 `Ca <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=4]` | #2876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2864 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #2872, #2915 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2867 `Ca <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2925 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2897 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=4) [RHS<=4]` | #2870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2875 `Ca <- (Al<=0.2, ID<=6, Si<=0.2) [RHS<=4]` | #2934, #2941 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2903 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.4, Type<=1) [RHS<=4]` | #2877 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2905 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.6, Type<=2) [RHS<=4]` | #2881, #2907 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2884 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2948 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.6, Na<=0.3) [RHS<=3]` | #2950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2949 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #3159, #3182 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2951 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.6, Na<=0.2) [RHS<=3]` | #3184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2954 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #2961, #3021 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #2962, #2963, #3092, #3152, #3153 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #2960 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.1) [RHS<=3]` | #3098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2966 `Ca <- (ID<=3, K<=0.6, Si<=0.3) [RHS<=3]` | #3022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2970 `Ca <- (Mg<=0.6, Si<=0, Type<=2) [RHS<=3]` | #2993, #3039, #3053, #3061, #3120, #3164, #3174, #3196 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #2971 `Ca <- (Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3141 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3204 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=3]` | #2976 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3199 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #2977, #3083 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2980 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2981 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=3]` | #3143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2984 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #2985, #2986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #2988 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.6) [RHS<=3]` | #3069, #3109 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3147 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #2989 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3103 `Ca <- (ID<=6, K<=0.4, Na<=0.6, Si<=0.5) [RHS<=3]` | #2991 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2992 `Ca <- (K<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3067 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2994 `Ca <- (K<=0.1, Na<=0.4, Si<=0.1, Type<=3) [RHS<=3]` | #3071 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #3048, #3156 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2997 `Ca <- (K<=0.6, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #3028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3002 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3074 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3004, #3127, #3130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3089 `Ca <- (ID<=2, K<=0.3, Na<=0.6) [RHS<=3]` | #3009 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3012 `Ca <- (ID<=6, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3101, #3192 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3019 `Ca <- (Al<=0.1, K<=0.1, Na<=0.6, Type<=0) [RHS<=3]` | #3126, #3190 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3027 `Ca <- (Al<=0.3, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3064 `Ca <- (Al<=0.3, K<=0.6, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3029, #3030 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3034 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3037 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Si<=0.3) [RHS<=3]` | #3162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3041 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3176 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3168 `Ca <- (Ba<=2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3044, #3046, #3107, #3169, #3171, #3205 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3049 `Ca <- (Ba<=2, Mg<=0.6, Na<=0.4, Si<=0.1, Type<=5) [RHS<=3]` | #3050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3058 `Ca <- (Al<=0.4, Mg<=0.6, Si<=0) [RHS<=3]` | #3138, #3140, #3149, #3172, #3175 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3131 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3065 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3124 `Ca <- (Al<=0.2, Na<=0.6, Si<=0.5, Type<=0) [RHS<=3]` | #3066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3119 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #3072 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3076 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=3]` | #3111 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3077 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #3116 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3079 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3082 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=3]` | #3117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3096 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #3151 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3102 `Ca <- (ID<=6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=3]` | #3105, #3177, #3179 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #3104 `Ca <- (ID<=3, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=3]` | #3178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3112 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.6, Na<=0.6, Type<=3) [RHS<=3]` | #3114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3209 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #3128 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3142 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.1, Type<=4) [RHS<=3]` | #3155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3148 `Ca <- (Mg<=0.6, Na<=0.1, Si<=0.6, Type<=3) [RHS<=3]` | #3157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3181 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3222 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3224 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3225 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3334, #3382 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3227, #3329, #3383 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3518 `Ca <- (Al<=0.5, ID<=6, Si<=0) [RHS<=2]` | #3228, #3230, #3254, #3267, #3269, #3272, #3297, #3313, #3341, #3342, #3343, #3357, #3358, #3394, #3400, #3406, #3413, #3424, #3462, #3464, #3510, #3546, #3548, #3579, #3584, #3601, #3619, #3621, #3624 | condizione ridondante × 29 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3234, #3299, #3583 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3545 `Ca <- (ID<=6, K<=0.6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3238, #3270, #3620 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3408, #3450 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3504 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #3247, #3280, #3284, #3288, #3290, #3292, #3293, #3467, #3470, #3472, #3482, #3484, #3488, #3628 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #3445 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3257 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3417 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3258, #3350, #3444, #3608 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3534 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.5, Si<=0) [RHS<=2]` | #3259, #3609, #3613 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3263 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3310, #3322 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3556 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3265 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3306, #3441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3538 `Ca <- (ID<=1, K<=0.3, Na<=0.6) [RHS<=2]` | #3295 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3296 `Ca <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3430, #3461 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3520 `Ca <- (Al<=0.6, ID<=1, Si<=0.4) [RHS<=2]` | #3300, #3301, #3304, #3305, #3522, #3586, #3589, #3590, #3591, #3630 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3324 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=2]` | #3325, #3427, #3575, #3600 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3326, #3527, #3530 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3331 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.5, Type<=3) [RHS<=2]` | #3492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3332 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.1, Na<=0.6, Type<=2) [RHS<=2]` | #3335, #3533 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3333 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.6, Type<=4) [RHS<=2]` | #3431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3337 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #3338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3360 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3363 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3364 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3378 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3365, #3376 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3370 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3396 `Ca <- (Al<=0.6, ID<=2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3407, #3623 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3437 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3419 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #3612 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3435 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3439 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #3440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3456 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #3457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3458 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #3587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3459 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #3460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3494 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #3497, #3531 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3495 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #3532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3507 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3511, #3555, #3625 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3524 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=2]` | #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3528 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3564 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.1, Type<=4) [RHS<=2]` | #3571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3635 `Ca <- (Al<=0.4, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3700, #3703, #3788, #3794, #3949, #3953 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4005 `Ca <- (Al<=0.3, ID<=6, Na<=0.1, Si<=0.1) [RHS<=1]` | #3636, #3637, #3643, #3645, #3646, #3661, #3665, #3669, #3818, #3826, #3827, #3883, #3950, #3975, #4006, #4007, #4133, #4134, #4165, #4189, #4190 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3719, #3935, #4038, #4241 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #3670, #3805, #3806, #3807, #3833, #4124, #4127, #4192, #4193, #4194, #4195, #4202, #4213, #4214 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3671, #3674, #4030 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3676 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3677, #3679, #3813 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3686, #3687, #3689, #3770, #3771, #3772, #3774, #3776, #3781, #3783, #3784, #3875, #3908, #3987, #4090, #4104, #4108, #4128, #4131, #4182, #4184, #4216, #4225, #4230, #4266, #4275, #4276, #4277, #4279 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3721 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4041 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #3722, #3851, #3856, #3861, #3866, #4064 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #3723 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3724 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3941 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.6, Si<=0) [RHS<=1]` | #3726, #3850, #3870, #4155 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4040 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Si<=0) [RHS<=1]` | #3727, #4243, #4251, #4259 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #3942 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3753, #3754, #3755, #3876, #3878, #3899, #3900, #3906 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #3760 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #3764, #3867, #3890, #4223, #4227 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3985 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #3761, #3834, #3844, #4068, #4229, #4248, #4257 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4029, #4080, #4116, #4162 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3836 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.1) [RHS<=1]` | #3869, #4047, #4067 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3892 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3858, #3860, #4057 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3859, #3938, #4061, #4086, #4095 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3862 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3863 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #4063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3864 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #4062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4264 `Ca <- (Ba<=1, ID<=6, Na<=0.1, Si<=0) [RHS<=1]` | #3877, #3962, #3981, #4073 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3884 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.4) [RHS<=1]` | #3889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3888 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3886, #3894 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3912 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3915 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #4151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3922 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=1]` | #4130, #4271 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3926 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #3930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4020 `Ca <- (ID<=1, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4076, #4140, #4141 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4039 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.6) [RHS<=1]` | #4046 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #4044 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4173 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4103 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=1]` | #4107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4132 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4147 `Ca <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #4183, #4185 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4149 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #4153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4175 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.6, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #4178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4269 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Si<=0.1, Type<=1) [RHS<=1]` | #4177 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4222 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4226 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #4237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4232 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4680 `Ba <- (Type<=6) [RHS<=3]` | #4674, #4676, #4677, #4678 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4681 `Ba <- (Al<=0.6, ID<=6, Na<=0.6) [RHS<=2]` | #4726, #4790 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4788 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4684, #4717, #4736, #4793 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4686 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.6) [RHS<=2]` | #4720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4687 `Ba <- (Al<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #4750 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4688 `Ba <- (Al<=0.6, Na<=0, Si<=0.6) [RHS<=2]` | #4803, #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #4702 `Ba <- (Ca<=4, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4690, #4745 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4691, #4694, #4743 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692, #4782 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4695 `Ba <- (Al<=0.2, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4697 `Ba <- (K<=0, Mg<=0.6) [RHS<=2]` | #4741 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4758 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4724 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #4703, #4718, #4733 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4705 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4738 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.6) [RHS<=2]` | #4707, #4732, #4764, #4766 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4710 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4783 `Ba <- (Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4711, #4737 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4734, #4781, #4809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4729 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #4756, #4784 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4744, #4778 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4792 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4748, #4755, #4780 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4754 `Ba <- (Al<=0.5, Ca<=2, Si<=0.6, Type<=3) [RHS<=2]` | #4811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4759, #4761, #4772, #4773, #4774, #4799 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4763 `Ba <- (Al<=0.4, Ca<=2, K<=0) [RHS<=2]` | #4791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4798 `Ba <- (Al<=0, Ca<=3, Type<=3) [RHS<=2]` | #4775 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4776 `Ba <- (Al<=0.3, Ca<=4, K<=0.1, Type<=2) [RHS<=2]` | #4777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4822 `Ba <- (Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #4779 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4818 `Ba <- (K<=0.1, Si<=0.6) [RHS<=2]` | #4786, #4806 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4826 `Ba <- (Al<=0.1, ID<=3, Na<=0.6) [RHS<=1]` | #4941, #5078 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4827 `Ba <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=1]` | #4918 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4971 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4886, #4994, #5043 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4833, #4842 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4836 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #4844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4839 `Ba <- (Al<=0.6, Na<=0.1, Si<=0.4) [RHS<=1]` | #5051 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4888, #5019 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879, #4923 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4860 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #4852, #4853, #4861, #4871, #4896, #4917, #4944, #4945, #4951, #4953, #4962, #5006, #5036, #5037, #5039, #5040, #5059 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855, #4980 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4948, #4983, #5055 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4974 `Ba <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=1]` | #4857, #4892, #4972 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #4862 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #4915, #4924, #4950, #4952, #4964, #5035 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4863 `Ba <- (K<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #4970, #4990, #5088 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4864 `Ba <- (Al<=0.6, ID<=6, K<=0.6, Na<=0.6) [RHS<=1]` | #4919, #4922 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899, #4906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #4930 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4875 `Ba <- (Al<=0.6, Na<=0, Type<=0) [RHS<=1]` | #4949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #5073 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4881 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #4991, #4992, #4995, #5016, #5020 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #5056 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #4884 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4889 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.6, Si<=0.1, Type<=1) [RHS<=1]` | #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4963 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4973 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #4897, #5034 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978, #5018 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5031, #5079 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4905 `Ba <- (ID<=6, K<=0.1, Mg<=0.6) [RHS<=1]` | #4926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #4975, #5005 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4921 `Ba <- (Al<=0.6, ID<=4, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4942, #5074, #5076, #5077 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #4925 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #5023, #5032, #5033 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4927 `Ba <- (Ca<=4, ID<=6, K<=0) [RHS<=1]` | #5064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4940 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5083, #5084 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #4946, #5009 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4956 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4957 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4958 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #4960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5072 `Ba <- (Al<=0.4, K<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #4959, #5024 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4969 `Ba <- (Ca<=2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5080 `Ba <- (Al<=0.6, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #4977, #4979, #4981, #5046, #5087 | sbilanciata × 5 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #5004 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5048 `Ba <- (Al<=0.2, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #5015, #5021, #5045 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #5027 `Ba <- (Al<=0.1, ID<=6, Mg<=0.6) [RHS<=1]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5060 `Ba <- (Ca<=0, Na<=0.6, Si<=0.3) [RHS<=1]` | #5061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5102 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #5094, #5105, #5111, #5112, #5135, #5136, #5137, #5138, #5144, #5145, #5146, #5147, #5148, #5167, #5168, #5169, #5172, #5177, #5207, #5208, #5209, #5212, #5215, #5216, #5217, #5218, #5248, #5252, #5258, #5259, #5260, #5262, #5271 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5104 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5106 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #5158, #5224, #5237 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5110 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #5228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5204 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.6, Na<=0) [RHS<=0]` | #5206, #5246, #5247 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 1 | #5275 `Fe <- (Mg<=0.6) [RHS<=1]` | #5277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5284 `Fe <- (Type<=6) [RHS<=1]` | #5278, #5280, #5281, #5282 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5320 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #5286, #5289, #5304, #5321, #5333, #5347, #5352, #5354, #5358, #5360, #5365, #5376, #5377, #5383, #5407, #5409, #5411, #5421, #5430, #5432 | condizione ridondante × 17; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5287, #5353, #5422 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5288 `Fe <- (Al<=0.6, ID<=5, Na<=0.3) [RHS<=0]` | #5359, #5431 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5291, #5371, #5386, #5398 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5293 `Fe <- (Al<=0.4, Na<=0.6, Si<=0.4) [RHS<=0]` | #5292, #5323, #5343, #5368, #5369, #5385 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5331 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #5294, #5315 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5307 `Fe <- (Al<=0.2, Ca<=1, Na<=0.6) [RHS<=0]` | #5296, #5312, #5313, #5329, #5336, #5361 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5297 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #5350, #5419, #5437 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #5308 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #5298, #5327, #5345, #5356 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5299, #5314, #5330, #5337, #5364, #5382, #5390, #5391, #5404, #5425 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #5351 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #5300, #5372, #5406 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5342, #5367, #5387, #5435 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5325 `Fe <- (Na<=0.4, Si<=0.1) [RHS<=0]` | #5302, #5317, #5332, #5338, #5395, #5401 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #5303 `Fe <- (Mg<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5316, #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305, #5436 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5310 `Fe <- (ID<=5, Na<=0.1) [RHS<=0]` | #5334, #5346, #5380, #5426 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5319 `Fe <- (ID<=6, K<=0.1) [RHS<=0]` | #5393, #5394, #5412 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5423 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #5322, #5363, #5405 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5328 `Fe <- (Al<=0.2, Ca<=0, Si<=0.6) [RHS<=0]` | #5344, #5362, #5366, #5370, #5388, #5413, #5424 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5375, #5379 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5341 `Fe <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=0]` | #5392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5374 `Fe <- (Ca<=1, ID<=5, K<=0.6) [RHS<=0]` | #5348, #5378 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5349 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #5381, #5420 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5428 `Fe <- (K<=0, Si<=0.6) [RHS<=0]` | #5389 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5445 `Type <- (RI<=0.6) [RHS<=6]` | #5442, #5446, #5447 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #5449 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5451, #5457, #5459 | sbilanciata × 3 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5546 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #5492, #5494, #5500, #5505, #5515, #5516, #5517, #5530, #5535, #5536, #5537, #5539, #5540, #5547 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5553 `Type <- (Al<=0.6, ID<=3, Na<=0.6) [RHS<=1]` | #5585, #5591, #5595 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5592 `Type <- (Ca<=2, ID<=6, Na<=0.5) [RHS<=1]` | #5555, #5559, #5566, #5596 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #5556 `Type <- (Al<=0.6, Ca<=1, ID<=3) [RHS<=1]` | #5571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5558 `Type <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5565, #5568 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560, #5586, #5594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5577 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #5561, #5581 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5579 `Type <- (ID<=1, K<=0.6) [RHS<=1]` | #5562, #5573 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5575 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #5593 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5590 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #5580 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5599 `Type <- (ID<=1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5603, #5616, #5633, #5681, #5747 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #5600 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #5627, #5636 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5601 `Type <- (ID<=2, Mg<=0, Na<=0.6) [RHS<=0]` | #5655 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5672 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #5602, #5621, #5634, #5751 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #5617 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #5604, #5748 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5605 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #5667, #5668, #5669, #5682, #5684, #5704, #5705, #5706, #5713 | condizione ridondante × 9 |
| RHS=Type, soglia 0 | #5606 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #5619, #5678, #5749 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5620 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #5607, #5679, #5750 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5648 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5608, #5609, #5661, #5663, #5689, #5691, #5700, #5701, #5711, #5714 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5624 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #5610, #5660, #5688, #5708 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5611, #5612, #5674, #5675, #5702 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5736 `Type <- (Al<=0.6, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #5613, #5659, #5724, #5742 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5618 `Type <- (ID<=2, K<=0, Na<=0.6) [RHS<=0]` | #5643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5623 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0]` | #5703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5637, #5651, #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5680 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #5630, #5638, #5653, #5759 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #5639 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #5664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5642 `Type <- (ID<=4, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0]` | #5652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5697, #5721, #5732 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5646 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #5658, #5666, #5707, #5709, #5717, #5719, #5744 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5647 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.6) [RHS<=0]` | #5649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5650 `Type <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5725 `Type <- (Ca<=1, ID<=6, K<=0, Mg<=0) [RHS<=0]` | #5654, #5740 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5657 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #5662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5665 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5710 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #5698 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5723 `Type <- (Ca<=1, ID<=5, K<=0, Mg<=0.1) [RHS<=0]` | #5712, #5722, #5733, #5734, #5735, #5738 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5726 `Type <- (Al<=0.6, ID<=2, K<=0) [RHS<=0]` | #5739 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5444 | `Type <- (K<=0.6) [RHS<=6]` | 920 |
| 5447 | `Type <- (Ba<=6) [RHS<=6]` | 1230 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 73.94%; il minimo è 73.94%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 4217 regole riduce il termine quadratico di circa **1.9 volte** ((5763/4217)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3188 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_5/soglia_6/rfd_potate_glass_22_5_soglia_6.csv`
