# Potatura semantica delle RFD — bridges_42_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_42_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1585 |
| RFD rimosse | 245 |
| Riduzione | 13.4% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1585 |
| Cluster con più di una RFD | 44 |
| Cluster da una sola RFD | 1541 |
| RFD con donor set vuoto (non fuse) | 1496 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.33x |

## Lettura del risultato

La riduzione è 13.4% (245 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 44 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=TYPE, soglia RHS=0. Cluster di 11 regole; rappresentante scelta: #1733 `TYPE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1705 | `TYPE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0, RIVER<=3) [RHS<=0]` | 5 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1733 | `TYPE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | 4 | 4 | 0.0000 | 0.0000 | **rappresentante** |

La regola #1705 ha 5 attributi LHS contro 4 di #1733, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #1679 `TYPE <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1679 | `TYPE <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | 5 | 4 | 0.0000 | 0.0000 | **rappresentante** |
| 1699 | `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=0]` | 5 | 5 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |
| 1823 | `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, REL-L<=1, RIVER<=3) [RHS<=0]` | 5 | 4 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1679 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1823 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #380 `PURPOSE <- (ID<=1, LANES<=0.3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | #372, #395, #406, #419, #444, #462, #472, #478, #479, #490, #492 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #450 `PURPOSE <- (LANES<=0.3, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #382, #431, #452, #466, #471, #473, #486, #497 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #448 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=10, RIVER<=3, TYPE<=3) [RHS<=0]` | #393, #460, #494 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #404, #510 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #495 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #405, #412, #432, #442 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #410 `PURPOSE <- (LANES<=0.3, LENGTH<=10, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #426, #477 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #443 `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1) [RHS<=0]` | #418, #498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #423 `PURPOSE <- (CLEAR-G<=3, ID<=1, LENGTH<=10, RIVER<=3, TYPE<=3) [RHS<=0]` | #449, #458, #499 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #461 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | #507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #703 `LANES <- (CLEAR-G<=3, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #665 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #754, #755, #783, #803, #806, #815, #817, #818, #837, #841, #842, #845, #853, #858, #874, #875, #876, #886, #888 | condizione ridondante × 19 |
| RHS=CLEAR-G, soglia 0 | #903 `CLEAR-G <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #768, #781, #784, #785, #790, #792, #795, #798, #805, #808, #816, #820, #836, #846, #848, #856, #862, #867, #868, #869, #871, #880, #894, #895 | condizione ridondante × 24 |
| RHS=CLEAR-G, soglia 0 | #810 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #823, #881, #884 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #1008 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=3) [RHS<=0]` | #927, #1010, #1031, #1032, #1036, #1037, #1038 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #933 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #1034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1047 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=3) [RHS<=0]` | #964, #965, #998 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #1025 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #997, #1040 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1296 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #1232, #1240, #1241, #1243, #1267, #1277, #1282, #1288, #1297, #1305 | condizione ridondante × 10 |
| RHS=SPAN, soglia 0 | #1332 `SPAN <- (ID<=1, LANES<=0.3, LOCATION<=0, TYPE<=3) [RHS<=0]` | #1304, #1335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1392 `REL-L <- (ERECTED<=3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1348, #1349, #1401 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1407 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3) [RHS<=2]` | #1351 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1415 `REL-L <- (ERECTED<=2, LENGTH<=30) [RHS<=2]` | #1352, #1354, #1374, #1379, #1386, #1390, #1398, #1406 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #1353 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | #1363, #1368, #1372 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1371 `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1375 `REL-L <- (LENGTH<=30, MATERIAL<=3, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | #1385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1393 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=3) [RHS<=2]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1416 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3, TYPE<=3) [RHS<=1]` | #1482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1417, #1434, #1453, #1478 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #1419 `REL-L <- (CLEAR-G<=3, ERECTED<=2, LANES<=0.3, LENGTH<=20) [RHS<=1]` | #1440, #1441, #1468, #1487, #1496 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #1433 `REL-L <- (LENGTH<=0, MATERIAL<=3, PURPOSE<=3, TYPE<=3) [RHS<=1]` | #1432, #1473 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1447 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=1]` | #1466 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1616 `REL-L <- (CLEAR-G<=3, ERECTED<=1, LENGTH<=20) [RHS<=0]` | #1512, #1519, #1579, #1593, #1613, #1630, #1634 | condizione ridondante × 7 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1612 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1814 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1653, #1657, #1660, #1661, #1665, #1675, #1678, #1680, #1689, #1690, #1691, #1692, #1694, #1695, #1696, #1697, #1700, #1715, #1718, #1720, #1723, #1724, #1729, #1730, #1732, #1742, #1749, #1753, #1754, #1758, #1765, #1768, #1771, #1774, #1775, #1776, #1777, #1779, #1780, #1788, #1791, #1793, #1794, #1797, #1798, #1803, #1804, #1808, #1811, #1813, #1821, #1822, #1827 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1658 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #1670, #1731 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #1669 `TYPE <- (LANES<=0.3, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1663, #1701, #1737, #1770, #1806, #1807, #1824 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1667 `TYPE <- (LENGTH<=30, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1668, #1676, #1684, #1685, #1687, #1704, #1734, #1735, #1738, #1747, #1752, #1761, #1792, #1815 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1679 `TYPE <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #1672, #1673, #1699, #1823 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=TYPE, soglia 0 | #1733 `TYPE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #1677, #1681, #1705, #1748, #1760, #1762, #1769, #1805, #1809, #1810 | condizione ridondante × 10 |
| RHS=TYPE, soglia 0 | #1739 `TYPE <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1728, #1778 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1736 `TYPE <- (LENGTH<=30, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1751, #1801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 18 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 24 |

Copertura: Cov(A→B) = 75.00%, Cov(B→A) = 50.00%; il minimo è 50.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1585 regole riduce il termine quadratico di circa **1.3 volte** ((1830/1585)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1496 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_5/soglia_3/rfd_potate_bridges_42_5_soglia_3.csv`
