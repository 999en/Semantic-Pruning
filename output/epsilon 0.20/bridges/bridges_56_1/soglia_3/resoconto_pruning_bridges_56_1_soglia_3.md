# Potatura semantica delle RFD — bridges_56_1, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_56_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1475 |
| RFD rimosse | 355 |
| Riduzione | 19.4% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1475 |
| Cluster con più di una RFD | 56 |
| Cluster da una sola RFD | 1419 |
| RFD con donor set vuoto (non fuse) | 1372 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.54x |

## Lettura del risultato

La riduzione è 19.4% (355 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 56 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=LOCATION, soglia RHS=3. Cluster di 12 regole; rappresentante scelta: #250 `LOCATION <- (LANES<=0.3, LENGTH<=0, REL-L<=0, TYPE<=3) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 250 | `LOCATION <- (LANES<=0.3, LENGTH<=0, REL-L<=0, TYPE<=3) [RHS<=3]` | 4 | 3 | 0.0000 | 0.0000 | **rappresentante** |
| 258 | `LOCATION <- (LANES<=0.3, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | 4 | 3 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 282 | `LOCATION <- (LANES<=0.3, LENGTH<=0, PURPOSE<=3, REL-L<=1, TYPE<=3) [RHS<=3]` | 5 | 3 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #282 ha 5 attributi LHS contro 4 di #250, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 3 regole; rappresentante scelta: #882 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, MATERIAL<=3, REL-L<=3, TYPE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 810 | `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | 5 | 5 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |
| 882 | `CLEAR-G <- (LANES<=0.3, LOCATION<=1, MATERIAL<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | 5 | 4 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #882 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #810 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #250 `LOCATION <- (LANES<=0.3, LENGTH<=0, REL-L<=0, TYPE<=3) [RHS<=3]` | #247, #255, #258, #261, #262, #265, #266, #267, #269, #280, #282 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=LOCATION, soglia 3 | #256 `LOCATION <- (ERECTED<=3, LENGTH<=20, RIVER<=3) [RHS<=3]` | #249, #252, #254, #264, #272, #275, #277, #278 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 2 | #310 `LOCATION <- (ERECTED<=3, LENGTH<=20, REL-L<=0) [RHS<=2]` | #293, #295, #298, #300, #302, #306, #309, #311, #312, #314, #316, #317, #324, #326, #328, #329, #330, #333, #334, #335 | condizione ridondante × 20 |
| RHS=PURPOSE, soglia 0 | #368 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #440, #457, #483 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #387, #392, #399, #445, #447, #469, #485, #493, #506 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #383 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390, #417 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #394 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #386, #396, #402, #414, #415, #424, #428, #446, #503 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #408 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, RIVER<=3) [RHS<=0]` | #393, #423, #448, #449, #458, #460, #494, #499 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #454, #510 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #745 `LANES <- (LENGTH<=30, LOCATION<=0, PURPOSE<=3) [RHS<=0]` | #647, #688 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #676 `LANES <- (CLEAR-G<=3, ERECTED<=1, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #649, #751 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #703 `LANES <- (CLEAR-G<=3, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #665 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #728 `LANES <- (CLEAR-G<=3, ERECTED<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #667 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #705 `LANES <- (LENGTH<=0, LOCATION<=3, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #711 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #766 `CLEAR-G <- (LENGTH<=30, LOCATION<=2, TYPE<=3) [RHS<=0]` | #752, #765, #788, #804, #814, #827, #839, #842, #845, #876, #893 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #776 `CLEAR-G <- (LENGTH<=30, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #774, #780, #791, #808, #816, #820, #836, #846, #847, #849, #855, #858, #862, #880 | condizione ridondante × 14 |
| RHS=CLEAR-G, soglia 0 | #813 `CLEAR-G <- (LENGTH<=30, MATERIAL<=3, RIVER<=1, TYPE<=3) [RHS<=0]` | #789, #817, #878 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #803, #811, #815, #818, #853, #874 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #882 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, MATERIAL<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #810, #884 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #823 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1008 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=3) [RHS<=0]` | #924, #926, #930, #935, #949, #955, #961, #967, #968, #977, #1003, #1011, #1020, #1030, #1031, #1032, #1051 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #960 `T-OR-D <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #964, #965, #992, #1002, #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #1080 `MATERIAL <- (LANES<=0.3, LOCATION<=0, REL-L<=0, SPAN<=3) [RHS<=3]` | #1066, #1074, #1082, #1083, #1091, #1097, #1098, #1102 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1076 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=1) [RHS<=3]` | #1078, #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #1088 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=3) [RHS<=3]` | #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1135, #1162, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1134 `MATERIAL <- (CLEAR-G<=3, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1113, #1157, #1159, #1209, #1217 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1227 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1122, #1180 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1131 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=20, PURPOSE<=3) [RHS<=0]` | #1178 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1329 `SPAN <- (ERECTED<=2, LOCATION<=3, MATERIAL<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #1274, #1292, #1315 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #1296 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #1277, #1310 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1350 `REL-L <- (LENGTH<=30, LOCATION<=0) [RHS<=2]` | #1344, #1346, #1364 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1380 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1349, #1400 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1413 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | #1351 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1376 `REL-L <- (LENGTH<=30, MATERIAL<=3, TYPE<=3) [RHS<=2]` | #1352, #1390, #1395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1354 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1363 `REL-L <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | #1372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1367 `REL-L <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1370, #1385 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1368 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1373 `REL-L <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=2]` | #1383 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1375 `REL-L <- (LENGTH<=30, MATERIAL<=3, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | #1405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1382 `REL-L <- (ERECTED<=0, LOCATION<=3) [RHS<=2]` | #1397 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1393 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=3) [RHS<=2]` | #1396, #1407 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1417 `REL-L <- (CLEAR-G<=3, ERECTED<=0, ID<=2, TYPE<=3) [RHS<=1]` | #1469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1421 `REL-L <- (ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=1]` | #1434, #1435, #1447, #1454, #1456, #1459, #1460, #1464, #1476, #1477, #1483, #1497 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #1430 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=3, T-OR-D<=3) [RHS<=1]` | #1448, #1455, #1481, #1486 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #1542 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #1523, #1535, #1539, #1541, #1546, #1547, #1555, #1571, #1590, #1603, #1614, #1617, #1618, #1627, #1641 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1612 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1703 `TYPE <- (ERECTED<=0, LENGTH<=30, T-OR-D<=3) [RHS<=0]` | #1652, #1654, #1657, #1664, #1674, #1676, #1685, #1698, #1709, #1710, #1716, #1722, #1725, #1726, #1729, #1730, #1734, #1736, #1740, #1744, #1745, #1750, #1752, #1756, #1761, #1766, #1767, #1773, #1779, #1785, #1799, #1820, #1827 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1829 `TYPE <- (ERECTED<=2, LENGTH<=0) [RHS<=0]` | #1655, #1658, #1660, #1663, #1666, #1669, #1673, #1675, #1677, #1678, #1679, #1680, #1684, #1686, #1689, #1690, #1691, #1692, #1693, #1695, #1696, #1700, #1701, #1705, #1706, #1715, #1718, #1719, #1720, #1724, #1728, #1731, #1733, #1737, #1739, #1742, #1743, #1748, #1749, #1751, #1753, #1757, #1758, #1762, #1765, #1768, #1769, #1770, #1771, #1774, #1775, #1776, #1777, #1778, #1780, #1783, #1787, #1788, #1789, #1790, #1791, #1793, #1794, #1796, #1797, #1798, #1801, #1803, #1804, #1807, #1808, #1810, #1811, #1813, #1815, #1818, #1819, #1822, #1823, #1826 | condizione ridondante × 80 |
| RHS=TYPE, soglia 0 | #1781 `TYPE <- (ERECTED<=3, LENGTH<=30, REL-L<=0) [RHS<=0]` | #1659, #1662, #1670, #1672, #1681, #1699, #1702, #1714, #1717, #1741, #1755, #1760, #1782, #1784, #1805, #1806, #1809, #1812, #1817, #1824 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1671 `TYPE <- (ERECTED<=3, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=3) [RHS<=0]` | #1721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 26 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 29 |

Copertura: Cov(A→B) = 61.54%, Cov(B→A) = 57.14%; il minimo è 57.14%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1475 regole riduce il termine quadratico di circa **1.5 volte** ((1830/1475)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1372 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_1/soglia_3/rfd_potate_bridges_56_1_soglia_3.csv`
