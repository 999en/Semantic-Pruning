# Potatura semantica delle RFD — glass_86_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_86_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3581 |
| RFD rimosse | 2182 |
| Riduzione | 37.9% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3581 |
| Cluster con più di una RFD | 785 |
| Cluster da una sola RFD | 2796 |
| RFD con donor set vuoto (non fuse) | 2140 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.59x |

## Lettura del risultato

La riduzione è 37.9% (2182 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 785 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 4 regole; rappresentante scelta: #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3275 | `Ca <- (Ba<=0, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | 5 | 329 | 0.1176 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3414 | `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | 4 | 340 | 0.1187 | 0.0000 | **rappresentante** |

La regola #3275 ha 5 attributi LHS contro 4 di #3414, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=0. Cluster di 16 regole; rappresentante scelta: #4290 `Ca <- (Al<=0.3, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4290 | `Ca <- (Al<=0.3, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | 5 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 4297 | `Ca <- (Al<=0.6, ID<=6, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | 5 | 4 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 4383 | `Ca <- (Al<=0.5, ID<=3, K<=0.4, Mg<=0.1, Na<=0.1) [RHS<=0]` | 5 | 5 | 3.0000 | 0.2000 | sbilanciata (somma distanze 3.0000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4290 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4383 (3.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.5 | #113 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #139, #142, #153, #171, #173 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #119, #129, #135, #199 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #159 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #170 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #164, #168 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #235 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #260 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #298, #299, #320 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #269 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #318 `Mg <- (Al<=0.1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #302, #303 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #384 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #326, #327 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #526 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #471, #472, #478, #479 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #541 `Al <- (Ba<=0, ID<=6, K<=0, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #476, #543, #545, #546, #556, #557, #575, #661 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #529 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #481 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #494, #501, #522, #590, #612 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #495, #500, #523, #613, #688 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #503 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #532, #606, #669, #712, #714 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #512, #653, #660, #673, #681 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #608 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #507, #509, #610, #654, #674, #676 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #513 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #514 `Al <- (Ca<=0, ID<=5, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #515, #516, #552, #645, #649 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #544, #547, #550, #623, #687, #698, #699 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #548 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #549, #555 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #574 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #622, #624, #690 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #576 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #579, #693 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #589 `Al <- (ID<=2, K<=0.6, Na<=0) [RHS<=0.6]` | #710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #615, #685, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #739 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #774 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #880 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #745 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #756, #885 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #752 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #877 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #759, #862, #867 | sbilanciata × 3 |
| RHS=Al, soglia 0.5 | #771 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #788, #793, #815, #835, #841 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #796 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #810 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #849, #882, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #854 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Mg<=0.1, Si<=0.4) [RHS<=0.5]` | #911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #974 `Al <- (ID<=3, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #1044 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1065, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1166 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1167 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #1174, #1180 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1168 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1175, #1181 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1202 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #1189, #1190 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1205 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1237, #1247, #1269 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1239 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.5]` | #1242, #1249, #1251, #1254 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.4 | #1286 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1544 `K <- (Ca<=1, ID<=5, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1366, #1620, #1622, #1772 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1367 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #1745 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1418 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1892 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1526 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #1371, #1427 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1527, #1539, #1646, #1693, #1769 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1373 `K <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1374, #1532 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1375, #1615, #1648, #1694, #1695, #1890 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1376, #1530, #1543, #1617, #1642, #1643, #1771 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1377 `K <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1652 `K <- (Al<=0.6, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1378, #1889 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1379 `K <- (Al<=0.6, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1619, #1699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1703 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #1380, #1480, #1680, #1681, #1710, #1716, #1718, #1737, #1753, #1815, #1818 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426, #1814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1382 `K <- (Al<=0.6, Ba<=0, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1431, #1775 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1384, #1401, #1419, #1420, #1421, #1791 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1586 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #1385, #1402 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1386 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1618 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1559 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #1387 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1388 `K <- (Ba<=0, ID<=3, Mg<=0.6, Si<=0.3) [RHS<=0.6]` | #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1778, #1789, #1811, #1836 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1692, #1701 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1393 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #1394, #1436, #1437, #1451, #1513, #1514, #1520, #1550, #1596, #1597, #1601, #1682, #1702, #1722, #1755, #1757, #1764, #1776, #1785, #1850, #1869, #1879 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1515 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1881 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1477, #1478, #1510, #1522, #1594, #1598, #1634, #1635, #1638, #1732, #1840, #1845, #1852, #1875, #1877, #1878, #1880, #1883 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1403 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #1719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1564 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1408 `K <- (Ca<=1, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1546 `K <- (Ca<=1, ID<=3, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1410, #1540, #1644 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1411 `K <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1412, #1666, #1687 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1439 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #1414, #1756, #1767 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1422 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.3, Type<=4) [RHS<=0.6]` | #1425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1846 `K <- (Ca<=1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1429, #1518, #1629, #1708, #1784 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1432 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #1495, #1504, #1641, #1645 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #1433 `K <- (Al<=0.6, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1434 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #1691, #1746 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1435 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #1499, #1690 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1438 `K <- (Al<=0.6, Si<=0, Type<=0) [RHS<=0.6]` | #1440, #1766, #1837, #1838 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1441 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1624, #1874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1442 `K <- (Ca<=1, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1580, #1792 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1483 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #1444, #1473, #1521, #1572, #1637, #1659, #1686, #1715, #1803, #1804, #1842, #1843, #1844 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1445, #1511, #1569, #1591, #1758, #1787 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1446 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1798 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1662 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1447, #1450, #1455, #1712, #1847 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456, #1503, #1855 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1685 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #1457, #1731 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1462 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #1494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1897 `K <- (Ca<=1, ID<=2, Na<=0.6) [RHS<=0.6]` | #1463, #1740 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1545, #1558, #1735, #1888 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1728 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1470 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.6]` | #1474, #1793 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1633 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #1475 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1590 `K <- (Al<=0.6, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #1476, #1578, #1579, #1593, #1796 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1636 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1479, #1589, #1603, #1761, #1794 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1571 `K <- (Al<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1600 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1822 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #1486, #1602, #1760, #1762, #1799 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588, #1726 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1492 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #1491, #1493, #1689 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1498 `K <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #1613 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1508 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1551, #1567, #1724, #1868 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1553, #1900 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1677, #1786, #1866 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1531, #1621, #1696, #1697, #1698, #1770 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1867 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1533, #1853 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1871 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1536, #1587, #1854 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1647, #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1549 `K <- (Al<=0.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1554 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1576, #1592 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1562, #1706 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1817 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1565, #1705 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1688 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1595 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #1575, #1779 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1865 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1577, #1581, #1780, #1781 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1873 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1582, #1782 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1673 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1583, #1783, #1861 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1812 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1584, #1805, #1807 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1607 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1669 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1887 `K <- (Ba<=0, ID<=4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1623 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1671, #1856 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1848 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1640, #1676, #1901 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1653 `K <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1654 `K <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1656 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1829 `K <- (Al<=0.2, Ca<=1, ID<=5, Mg<=0.6) [RHS<=0.6]` | #1657, #1824, #1832 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1658 `K <- (Al<=0.5, Ca<=1, ID<=3, Si<=0.6) [RHS<=0.6]` | #1828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1663 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #1678, #1717, #1736, #1820 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1667 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1668 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1859 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1670, #1674, #1862 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1675 `K <- (Al<=0.6, Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.6]` | #1863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1711 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1723 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #1725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1795 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1765 `K <- (Al<=0.6, Ca<=3, Si<=0, Type<=3) [RHS<=0.6]` | #1839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1831 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #1801, #1802 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1876 `K <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1864 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1931, #2038 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1903 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #1908, #1927, #1941, #1968, #1978, #1981, #1989, #2021, #2039, #2049 | condizione ridondante × 10 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1930 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #2013 `K <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0) [RHS<=0.5]` | #1910, #1953, #1957 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #1915 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #1959, #1960, #1963, #1985, #1986, #2002, #2011, #2018, #2028, #2037 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1918 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.1) [RHS<=0.5]` | #1939, #1970, #1973, #1975 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1926, #1972 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1948 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #1951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1967 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #1971, #2000, #2023 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1974 `K <- (Ba<=0, Ca<=3, ID<=6, Na<=0) [RHS<=0.5]` | #1976 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1991 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #2031, #2048 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1992 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #1996, #2020, #2029, #2032, #2043 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2055 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #2090, #2131, #2192 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #2063 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2060, #2065, #2068, #2079, #2099, #2114, #2118, #2138, #2139, #2146, #2147, #2155, #2156, #2173 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #2196 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2066, #2190 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2121 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2177 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2134 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2145 `K <- (Al<=0.1, Ca<=1, ID<=1, Si<=0.6, Type<=0) [RHS<=0.4]` | #2189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2220, #2221, #2244, #2283, #2284, #2290, #2293, #2294, #2299 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2282 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #2213, #2243 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2215 `K <- (Al<=0.1, Ba<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2266, #2297 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2271 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #2256, #2257, #2288 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2311, #2331, #2442, #2445, #2449, #2459 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2383 `K <- (Al<=0, Ca<=3, Na<=0, Si<=0.2) [RHS<=0.2]` | #2384, #2413, #2430 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2699 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638, #2650 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2639 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #2649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2640 `Ca <- (Al<=0.6, K<=0.3, Si<=0.2) [RHS<=6]` | #2641, #2652 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2669 `Ca <- (ID<=6, Mg<=0.6) [RHS<=6]` | #2645 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2648 `Ca <- (Ba<=0, K<=0, Si<=0.6) [RHS<=6]` | #2660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2653 `Ca <- (Al<=0.5, Na<=0, Type<=4) [RHS<=6]` | #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2658, #2690 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2700 `Ca <- (Na<=0.6, Si<=0.6, Type<=1) [RHS<=6]` | #2668, #2676, #2678, #2686 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2670 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.6) [RHS<=6]` | #2688 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672, #2675 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2684 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.6) [RHS<=6]` | #2683, #2692, #2696 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #2685 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.6) [RHS<=6]` | #2695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2701 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #2809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2702 `Ca <- (Al<=0.6, ID<=4, Na<=0.4) [RHS<=5]` | #2774, #2820 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2804 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #2704, #2777 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2737 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #2705, #2775 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2708 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2712 `Ca <- (ID<=4, Si<=0.2) [RHS<=5]` | #2821 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2713, #2726, #2781, #2782 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2779, #2823 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2717 `Ca <- (Mg<=0.6, Na<=0) [RHS<=5]` | #2756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2718 `Ca <- (Al<=0.2, K<=0.6, Si<=0) [RHS<=5]` | #2734, #2744 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2746 `Ca <- (K<=0.3, Si<=0, Type<=4) [RHS<=5]` | #2719, #2721, #2728 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2724 `Ca <- (Mg<=0.6, Si<=0.5, Type<=2) [RHS<=5]` | #2723, #2768 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2797 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6) [RHS<=5]` | #2727, #2769 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2785 `Ca <- (Al<=0.5, Ba<=0, Na<=0.4, Si<=0.6) [RHS<=5]` | #2729, #2730, #2789 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786, #2790 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2787, #2791 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735, #2739 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2742 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #2738 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2819 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #2740, #2792 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2748 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2811 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2762, #2799, #2827 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2788 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2761 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #2798, #2826 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2763 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #2802, #2828 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2765 `Ca <- (Al<=0.4, ID<=6, Si<=0.5) [RHS<=5]` | #2766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2803 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6) [RHS<=5]` | #2767, #2784 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2771 `Ca <- (Al<=0, Mg<=0.6) [RHS<=5]` | #2813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2796 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2807 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #2812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2814 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2831 `Ca <- (Al<=0.6, Na<=0.6, Si<=0) [RHS<=4]` | #2911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2832 `Ca <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=4]` | #2853, #2873, #2916, #2917, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2874 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #2834, #2918, #2944 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2835 `Ca <- (Al<=0, Na<=0.6, Si<=0.4) [RHS<=4]` | #2856 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2836 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2841 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2837 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.2) [RHS<=4]` | #2922 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2845, #2897, #2912, #2913, #2926 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #2840 `Ca <- (Mg<=0.6, Si<=0.1, Type<=4) [RHS<=4]` | #2858, #2876 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2894, #2906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2844 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2846 `Ca <- (Al<=0.1, K<=0.2, Na<=0.6, Si<=0.4) [RHS<=4]` | #2877, #2903 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848, #2852 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2850, #2879, #2923 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2919 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2851 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2857 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=4]` | #2883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2860, #2938 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2863 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #2932 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2871, #2941 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2936 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=4]` | #2870, #2924, #2928, #2937 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2915 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1) [RHS<=4]` | #2872, #2910 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2901 `Ca <- (Al<=0.3, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2880 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2905 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.6, Type<=2) [RHS<=4]` | #2881, #2907, #2925, #2931 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #2884 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2933 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #2908 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2947 `Ca <- (Al<=0, ID<=6, Na<=0.6) [RHS<=3]` | #3055, #3091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #2950 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #2948, #3115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #2951, #3077, #3113, #3116, #3159, #3184 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2973 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.2, Type<=2) [RHS<=3]` | #2953, #2974, #3200 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2954 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #2963, #3056, #3089 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #2962 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2957 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3096 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #2960, #3098 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3152 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #2961, #3021, #3051 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #2964 `Ca <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=3]` | #3166, #3167 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3037, #3092, #3162 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3153 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #2966, #3014, #3022, #3104, #3178 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2968 `Ca <- (Al<=0.3, K<=0, Si<=0) [RHS<=3]` | #3146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2970 `Ca <- (Mg<=0.6, Si<=0, Type<=2) [RHS<=3]` | #3058, #3059, #3061, #3140 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2971 `Ca <- (Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3141 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3024 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #2972, #3032, #3125, #3186 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #3203 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #2975 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3204 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=3]` | #2976 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #2977, #3111, #3112 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3198 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #2978 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #2979, #2981, #2982, #2983, #3045, #3170 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2980 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2985 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.5) [RHS<=3]` | #3069 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2987 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #3122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3033 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #2990 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2991 `Ca <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.6, Si<=0.5) [RHS<=3]` | #3192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2992 `Ca <- (K<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3067 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3137 `Ca <- (Mg<=0.2, Na<=0.6, Si<=0) [RHS<=3]` | #2993, #3001, #3120, #3149 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #2994, #3049, #3156 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2996 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #3070 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3147 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #2997, #3028 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3002 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #2999, #3074, #3150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3158 `Ca <- (Ba<=0, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3000, #3026 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3097 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #3004, #3130 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3090 `Ca <- (ID<=6, K<=0.2, Na<=0.1) [RHS<=3]` | #3007 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3008 `Ca <- (Al<=0.1, ID<=6, K<=0.2, Na<=0.6) [RHS<=3]` | #3193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3011 `Ca <- (ID<=6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=3]` | #3102, #3177 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3194 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #3012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3013 `Ca <- (ID<=6, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #3105, #3179 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3019 `Ca <- (Al<=0.1, K<=0.1, Na<=0.6, Type<=0) [RHS<=3]` | #3126, #3190 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3023 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #3085, #3135 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3027 `Ca <- (Al<=0.3, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3064 `Ca <- (Al<=0.3, K<=0.6, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3029, #3030 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3034 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3038 `Ca <- (Al<=0.1, Ba<=0, ID<=6, Si<=0.6) [RHS<=3]` | #3093, #3163 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3164 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Si<=0.5) [RHS<=3]` | #3039, #3094, #3165 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3054 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #3040, #3095 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3041 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3148, #3151, #3176 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3107 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3044, #3168, #3169, #3171, #3205 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3046, #3047, #3078, #3106, #3199 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3048 `Ca <- (Ba<=2, Mg<=0.6, Na<=0.6, Si<=0.1, Type<=4) [RHS<=3]` | #3050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3142 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3131 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3065 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3124 `Ca <- (Al<=0.2, Na<=0.6, Si<=0.5, Type<=0) [RHS<=3]` | #3066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3100 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #3068, #3128, #3209, #3211 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3119 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #3072 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3075 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Type<=2) [RHS<=3]` | #3084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3076 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=3]` | #3082, #3114, #3117, #3181, #3183, #3185 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3079 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3101 `Ca <- (ID<=6, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=3]` | #3081, #3103 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3118 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #3157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3127 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3132 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=3]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3138 `Ca <- (Mg<=0.6, Na<=0.2, Si<=0) [RHS<=3]` | #3155, #3172, #3174, #3175 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #3189 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #3191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3206 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.6, Type<=3) [RHS<=3]` | #3207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3307, #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3216 `Ca <- (Al<=0, ID<=4, Na<=0.6) [RHS<=2]` | #3217, #3219, #3239, #3243, #3253, #3351, #3398, #3423, #3452, #3475, #3478, #3479, #3514, #3515, #3519, #3572, #3573, #3574, #3592, #3595 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #3218 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #3402 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3222, #3330, #3495, #3532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3420 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3223 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3227 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3224, #3329 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3225, #3334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3231 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #3232, #3233, #3255, #3559, #3582 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3234, #3299, #3630 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3235 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #3249, #3281, #3291, #3466, #3487 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3318 `Ca <- (Ba<=0, Fe<=0, ID<=6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237, #3354 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3543 `Ca <- (ID<=6, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #3238, #3270, #3391, #3392 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3240 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3284, #3450, #3457, #3482, #3483, #3488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3247 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #3248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3252 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #3250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3256 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #3277, #3282, #3336, #3339, #3341, #3356, #3357, #3454, #3463, #3464, #3468 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #3445 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3257 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3576 `Ca <- (Al<=0, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=2]` | #3258, #3350, #3444, #3509 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3579 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0, Type<=1) [RHS<=2]` | #3259, #3424, #3510, #3587 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3384 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3261, #3273, #3491, #3493, #3551 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #3560 `Ca <- (Al<=0.6, Mg<=0, Na<=0.6, Type<=0) [RHS<=2]` | #3262 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3263, #3310, #3322, #3326, #3524, #3527, #3530, #3569 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274, #3554 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3342 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #3267, #3268, #3287, #3313, #3316, #3343, #3358, #3412, #3458, #3603, #3614 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #3397 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #3269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3506 `Ca <- (Al<=0.1, Ba<=0, ID<=4, Si<=0.5) [RHS<=2]` | #3271, #3401, #3593 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3394 `Ca <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.3) [RHS<=2]` | #3272, #3548, #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3306, #3441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3352 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #3276, #3278, #3465, #3485 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3460 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #3289 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3290 `Ca <- (Al<=0.6, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #3484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3467 `Ca <- (K<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #3292 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3421, #3529 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3538 `Ca <- (ID<=1, K<=0.3, Na<=0.6) [RHS<=2]` | #3295, #3368, #3405 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3296 `Ca <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3371, #3430, #3461 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3298 `Ca <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.6) [RHS<=2]` | #3369 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3522 `Ca <- (Al<=0.5, ID<=1, Si<=0.6) [RHS<=2]` | #3301, #3586, #3589 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3521 `Ca <- (Al<=0.1, ID<=3, Si<=0.6) [RHS<=2]` | #3302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3594 `Ca <- (Al<=0.6, ID<=4, K<=0.2, Si<=0.2) [RHS<=2]` | #3304, #3305, #3323, #3500, #3544 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3562 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3309, #3528 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3566 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #3311 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3378 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3312, #3360, #3365, #3376, #3610 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3315 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3319 `Ca <- (Ba<=1, Fe<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3575 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3325, #3427, #3600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328, #3377, #3381, #3494, #3497, #3531 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3333 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.6, Type<=4) [RHS<=2]` | #3431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3346 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3628 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3362 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3492 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3364 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3366 `Ca <- (Ba<=0, K<=0.2, Mg<=0.6, Na<=0) [RHS<=2]` | #3499 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3370, #3590 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3407 `Ca <- (Al<=0.6, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #3372, #3545, #3620, #3623 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3375, #3383, #3498, #3564, #3570, #3571 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #3403 `Ca <- (Al<=0.6, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #3393, #3550, #3618, #3622 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3517 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #3395 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3396, #3542 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3406 `Ca <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=2]` | #3624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3437 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3410 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.4) [RHS<=2]` | #3555 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3413 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #3462, #3534, #3609, #3613 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #3417 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3453, #3608 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3435 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3438 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #3436, #3556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3447 `Ca <- (Al<=0.6, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #3512, #3601 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3448 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #3617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3507 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3473, #3511, #3625, #3626 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3537 `Ca <- (ID<=6, K<=0.1, Na<=0.1) [RHS<=2]` | #3476 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3541 `Ca <- (ID<=6, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3477, #3549 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3501 `Ca <- (ID<=6, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3502 `Ca <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3503 `Ca <- (ID<=4, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #3591 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3508, #3629 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3553 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.2, Type<=4) [RHS<=2]` | #3557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3565 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3584 `Ca <- (Al<=0.2, ID<=6, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3631 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #3632, #3649, #3652, #3654, #3694, #3697, #3702, #3714, #3729, #3740, #3744, #3745, #3746, #3757, #3797, #3804, #3829, #3896, #3961, #3963, #3995, #4001, #4002, #4004, #4016, #4032, #4033, #4078, #4083, #4090, #4091, #4092, #4094, #4109, #4110, #4111, #4122, #4123, #4125, #4135, #4139, #4143, #4156, #4158, #4159, #4160, #4161, #4169, #4186, #4197, #4201, #4208, #4217, #4218, #4248, #4263 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #4200 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #3633, #3743, #3993 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3635 `Ca <- (Al<=0.4, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3637, #3640 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3638 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3796 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3639, #3644, #4000 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3641, #3691, #3730, #3790, #3967 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3642 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3643, #3706, #3791, #3968 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3646 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=1]` | #3962, #3981 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3647 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3648, #3703, #3704, #3707, #3793, #3974, #3977 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4017 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #3650, #3690, #3768, #3927, #4086, #4095 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #3655, #3656, #3658, #3659, #3660, #3668, #3711, #3715, #3716, #3717, #3803, #3828, #3830, #3832, #3948, #3965, #3972, #3982, #4077, #4137 | condizione ridondante × 20 |
| RHS=Ca, soglia 1 | #3661 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3669, #3818, #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3662 `Ca <- (Al<=0.1, Ba<=0, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=1]` | #3831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3805, #3815 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3665 `Ca <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3825, #3826 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3958 `Ca <- (ID<=4, K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.3) [RHS<=1]` | #3666, #3684, #3807, #3814, #3821, #3823, #3980 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3667 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.1, Si<=0.3) [RHS<=1]` | #3822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4118 `Ca <- (ID<=1, K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #3670, #3833, #4124, #4195, #4202, #4213 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3671, #3674, #3681, #3789, #3979, #4024, #4031, #4138 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3676 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3953 `Ca <- (ID<=6, K<=0.3, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3677, #3794 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4021 `Ca <- (ID<=2, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=1]` | #3678, #4075, #4080 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4073 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3679, #4134, #4140 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3964 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3680, #3683, #3810, #3812, #3956, #3957, #3978 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3951 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3682, #3811, #3971 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3770 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #3686, #3771 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3772 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #3687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4082 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3688, #3689, #3774, #3781, #3782, #3783, #3809 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #4126 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #3692, #3741, #4207 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3800 `Ca <- (Al<=0.6, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3693, #3749, #3960, #3976, #4008, #4020, #4076, #4166, #4167, #4265 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #3695 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3799, #4023, #4164 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #4026 `Ca <- (ID<=3, K<=0.6, Mg<=0.4, Na<=0.1) [RHS<=1]` | #3698, #3699, #3731, #3801, #4028, #4168 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3949 `Ca <- (ID<=6, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3788, #3954 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3970 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #3705, #3792 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3708 `Ca <- (Al<=0.1, K<=0.6, Na<=0, Type<=0) [RHS<=1]` | #3983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3935 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.5) [RHS<=1]` | #3719, #4038, #4039, #4268, #4270 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3722, #3723 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3725 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #3854, #4059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4189 `Ca <- (Al<=0.4, Mg<=0.6, Si<=0, Type<=1) [RHS<=1]` | #3726, #3727, #3939, #3941, #4040, #4043, #4133, #4273 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #4269 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3732 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.1, Si<=0.6) [RHS<=1]` | #3734, #3736 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3737 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3735, #3738 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4199 `Ca <- (Al<=0.3, ID<=6, K<=0, Si<=0.3) [RHS<=1]` | #3739, #4019 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4121 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.6) [RHS<=1]` | #3742, #4196 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4003 `Ca <- (Al<=0.6, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #3747, #4010, #4011, #4170, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3752 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3753 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #3899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3754 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #3876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3755 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3878, #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3756 `Ca <- (Ba<=1, Mg<=0.6, Na<=0, Si<=0.4, Type<=0) [RHS<=1]` | #3761, #4236 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3758 `Ca <- (Ba<=1, K<=0, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=1]` | #4015 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4254 `Ca <- (Al<=0.6, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #3762, #3763, #3766, #4231 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #4223 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #3764, #4227 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4085 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0) [RHS<=1]` | #3767, #3778, #3779, #4096 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4084 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #3776 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3777 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3924 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #3780, #3786, #3928, #3989, #4088, #4243, #4251 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3990 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #3785, #4046, #4241 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3795 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #3984, #3986 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4029 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3802, #4079, #4116, #4142, #4162 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3806 `Ca <- (ID<=6, K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3817, #3819, #3824, #4193 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4117 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #3808, #4198 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4119 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #3816, #4194, #4209 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3820 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3871 `Ca <- (Ba<=1, ID<=1, Na<=0) [RHS<=1]` | #3834, #3945, #4068, #4074, #4238, #4257 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #3836 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.1) [RHS<=1]` | #4047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4226 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #3838, #3891, #4237 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3884, #3889 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3843 `Ca <- (Al<=0.1, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.5) [RHS<=1]` | #4232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3985 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #3844, #3881, #3902, #3903, #3904 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3845 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3864 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #3847, #4062 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3848 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #3851, #3858 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #4057 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4155 `Ca <- (K<=0.3, Mg<=0.6, Na<=0.3, Si<=0) [RHS<=1]` | #3850, #3870, #3883, #4259 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3937 `Ca <- (Al<=0.6, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #3855, #3868, #4012, #4049, #4060, #4066 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3856 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #3861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4055, #4172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4053 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #3862, #4052 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3863 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #4063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3866 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4067 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.1) [RHS<=1]` | #3869, #4069, #4175 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4258 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #3873, #4051 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #3882, #4044 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3888 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3897 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3905 `Ca <- (K<=0.3, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3916 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3908 `Ca <- (K<=0, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4279 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3909 `Ca <- (K<=0.6, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #3910, #4187, #4215 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4275, #4276 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3912 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4154 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3913, #3914 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3915 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4179 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #3919, #4150 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3922, #4151 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3942 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4272 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4072 `Ca <- (Ba<=0, Fe<=0, ID<=1, Si<=0.4, Type<=0) [RHS<=1]` | #3946, #4260 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3950, #3975 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4030 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3952, #4022, #4163 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3955 `Ca <- (ID<=6, K<=0.3, Mg<=0.6, Na<=0.6, Si<=0.1) [RHS<=1]` | #3969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3959 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3966 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=1]` | #4136, #4181 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4007 `Ca <- (Al<=0.2, ID<=6, Na<=0.2, Si<=0.1) [RHS<=1]` | #4009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4045 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #4224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4173 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4255 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #4065 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4070 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #4176, #4177, #4178 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4081 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #4141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4129 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #4103, #4106 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4127 `Ca <- (Al<=0.6, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4128 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #4266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4130 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4277 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4131, #4132, #4278 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #4149 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #4153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4182 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #4184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4205 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #4210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4206 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #4211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4220 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4245 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #4247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4252 `Ca <- (Al<=0.6, Mg<=0.1, Na<=0.3, Si<=0) [RHS<=1]` | #4253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4280 `Ca <- (Al<=0, ID<=6, Na<=0) [RHS<=0]` | #4281, #4282, #4283, #4284, #4285, #4286, #4291, #4292, #4293, #4295, #4296, #4298, #4299, #4300, #4301, #4302, #4308, #4314, #4315, #4318, #4320, #4321, #4322, #4325, #4327, #4328, #4329, #4331, #4332, #4335, #4337, #4340, #4341, #4342, #4343, #4344, #4346, #4347, #4348, #4350, #4351, #4352, #4353, #4354, #4355, #4356, #4357, #4362, #4364, #4367, #4369, #4371, #4372, #4376, #4377, #4378, #4381, #4384, #4385, #4386, #4387, #4388, #4389, #4390, #4391, #4392, #4393, #4394, #4397, #4399, #4400, #4401, #4402, #4403, #4404, #4406, #4409, #4410, #4411, #4413, #4415, #4417, #4420, #4421, #4425, #4426, #4428, #4429, #4430, #4431, #4432, #4434, #4435, #4436, #4442, #4451, #4455, #4457, #4459, #4463, #4465, #4470, #4472, #4480, #4486, #4488, #4491, #4494, #4496, #4500, #4502, #4523, #4525, #4528, #4532, #4534, #4569, #4571, #4574, #4580, #4587, #4589, #4596, #4600, #4606, #4611, #4616, #4619, #4623, #4625, #4629, #4631, #4634, #4635, #4641, #4645, #4646, #4647, #4648, #4649, #4650, #4652, #4654, #4655, #4657, #4658, #4660, #4663, #4664 | condizione ridondante × 145; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #4653 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #4288, #4311, #4316, #4326, #4460, #4461, #4478, #4656 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4290 `Ca <- (Al<=0.3, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #4297, #4307, #4312, #4323, #4324, #4383, #4481, #4585, #4604, #4621, #4626, #4637, #4640, #4643, #4644 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #4333 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #4309, #4317, #4366, #4370, #4373, #4374, #4379, #4396, #4405, #4422, #4423, #4427, #4439, #4466, #4468, #4475, #4476, #4527, #4530, #4582, #4627, #4668, #4669 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4474 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4330, #4452, #4453 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4334 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4375, #4424 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4336 `Ca <- (ID<=1, K<=0.6, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4365 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #4380, #4395, #4412, #4414 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #4382 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4450 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4433 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4441, #4444, #4454, #4456, #4458, #4462, #4464, #4469, #4471, #4479, #4485, #4487, #4489, #4493, #4495, #4497, #4501, #4504, #4524, #4526, #4531, #4533, #4568, #4570, #4573, #4579, #4581, #4588, #4593, #4601, #4609, #4614, #4617, #4620, #4624, #4628, #4630 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #4473 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4440, #4445, #4522, #4567, #4584, #4610, #4670 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #4529 `Ca <- (ID<=2, K<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #4443, #4602 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4446 `Ca <- (Al<=0.6, ID<=2, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0]` | #4572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4633 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #4447, #4483, #4490, #4576 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #4449 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #4448, #4577 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4499 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #4505, #4512, #4516, #4550, #4551, #4552, #4555, #4560 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4511 `Ca <- (Al<=0, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=1) [RHS<=0]` | #4547, #4559, #4562 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4540 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4603 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #4575 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4618 `Ca <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #4578 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #4678 `Ba <- (Fe<=6) [RHS<=3]` | #4674, #4677, #4680 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4788 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4684, #4717, #4736, #4793 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4716 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #4687, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4688 `Ba <- (Al<=0.6, Na<=0, Si<=0.6) [RHS<=2]` | #4803, #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #4702 `Ba <- (Ca<=4, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4690, #4745 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4694, #4743 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4748 `Ba <- (Al<=0.2, Ca<=2, Na<=0.6, Si<=0.6) [RHS<=2]` | #4695, #4742, #4755 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4758 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4703 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4738 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.6) [RHS<=2]` | #4707, #4732, #4764, #4766 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4710 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4807 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #4711, #4806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4751 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4781, #4809 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4722 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #4729, #4823 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4726 `Ba <- (Al<=0.6, ID<=6, Si<=0.6) [RHS<=2]` | #4765, #4790 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4783 `Ba <- (Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4737, #4811 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4759, #4772, #4774, #4799 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4761 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #4773 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4795 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #4775, #4798 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4777 `Ba <- (Al<=0.4, Ca<=3, K<=0.1, Type<=2) [RHS<=2]` | #4778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4780 `Ba <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=2]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4782 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4826 `Ba <- (Al<=0.1, ID<=3, Na<=0.6) [RHS<=1]` | #4941, #5078 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4886, #4994, #5043 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4871 `Ba <- (Ca<=0, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4831, #4852, #4860, #4944, #4950, #4951, #4962 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4842 `Ba <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.4) [RHS<=1]` | #4833, #4922 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4837, #4882, #4993, #5002, #5016 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4838 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #4858 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4841 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=1]` | #4869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4845 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #4935, #5071 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4888, #5019 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4861 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #4853 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4857 `Ba <- (Al<=0.6, K<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4859 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #4943 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4862 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #4916, #4936, #4985, #4986, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4863 `Ba <- (K<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4864 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899, #4906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4870 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #4982 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #4927, #5064 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4875 `Ba <- (Al<=0.6, Na<=0, Type<=0) [RHS<=1]` | #4949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #5073 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4881 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #4991, #4992, #4995 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #5056 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #4884 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4889 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.6, Si<=0.1, Type<=1) [RHS<=1]` | #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4896 `Ba <- (Ca<=0, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=1]` | #4915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4897 `Ba <- (Ca<=1, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=1]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978, #5018 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5031, #5079 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4903 `Ba <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=1]` | #5046, #5087 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4990 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #5088 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4905 `Ba <- (ID<=6, K<=0.1, Mg<=0.6) [RHS<=1]` | #4926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4952 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #4917, #4945, #5059 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5082 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #4918 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4919 `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5074 `Ba <- (Al<=0.6, Ca<=3, ID<=4, Na<=0.5) [RHS<=1]` | #4921, #5075, #5076 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #4997 `Ba <- (Al<=0.4, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #4923 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5028 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #4924, #4964, #5035, #5036, #5037, #5039, #5040 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #4925 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #4971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4931 `Ba <- (Al<=0.1, Ca<=0, K<=0.4, Si<=0.6) [RHS<=1]` | #4934, #5042 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #4942, #5077, #5085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5084 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #4940, #5083 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4948 `Ba <- (Al<=0.6, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4983, #5055 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4953 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #5006 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #5009 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4955 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #4976, #5068 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4957 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4958 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #4963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #5032, #5033 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4960 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #5034 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4966 `Ba <- (Al<=0.3, Ca<=0, Si<=0.4, Type<=4) [RHS<=1]` | #5041 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4967, #4968, #5000 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4969 `Ba <- (Ca<=2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4972 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #4974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4975 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #5005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4977 `Ba <- (Ca<=2, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #5080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4979 `Ba <- (Ca<=1, ID<=6, Na<=0.6, Si<=0.6) [RHS<=1]` | #4981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5014 `Ba <- (Al<=0, Mg<=0.6, Si<=0.5, Type<=1) [RHS<=1]` | #5025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5021 `Ba <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #5015, #5045, #5048 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #5066 `Ba <- (Ca<=6, K<=0, Si<=0) [RHS<=1]` | #5020, #5047 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5023 `Ba <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #5024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5027 `Ba <- (Al<=0.1, ID<=6, Mg<=0.6) [RHS<=1]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5060 `Ba <- (Ca<=0, Na<=0.6, Si<=0.3) [RHS<=1]` | #5061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5070 `Ba <- (Al<=0.6, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #5072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5090 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #5213 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5091 `Ba <- (Al<=0, ID<=6, Na<=0.5) [RHS<=0]` | #5127, #5240, #5242, #5245, #5266 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5135 `Ba <- (Al<=0.3, ID<=6, K<=0.6, Na<=0.6, Si<=0.1) [RHS<=0]` | #5094, #5137, #5146, #5207, #5209 | sbilanciata × 5 |
| RHS=Ba, soglia 0 | #5099 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #5139, #5186, #5202, #5222, #5230, #5232 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5102 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #5138, #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5104 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5105 `Ba <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #5215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5109 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.2) [RHS<=0]` | #5157, #5183, #5201 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5113 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #5163, #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5116 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #5197 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5152 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.5) [RHS<=0]` | #5123, #5155, #5160, #5162 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5124 `Ba <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.1) [RHS<=0]` | #5249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5136 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.6, Si<=0.6) [RHS<=0]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5141 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5147 `Ba <- (Al<=0.5, ID<=2, K<=0.6, Mg<=0.2, Si<=0.1) [RHS<=0]` | #5144, #5145, #5208 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5226 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #5151, #5153, #5166, #5234, #5235 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5216 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.6) [RHS<=0]` | #5156 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5224 `Ba <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0]` | #5164, #5237 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #5169 `Ba <- (Al<=0.3, Ca<=3, ID<=6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5167, #5248 | sbilanciata × 2 |
| RHS=Ba, soglia 0 | #5260 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #5168, #5259 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5177, #5262 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5173 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.6) [RHS<=0]` | #5267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5243 `Ba <- (Al<=0.1, ID<=6, K<=0) [RHS<=0]` | #5182 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5204 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.6, Na<=0) [RHS<=0]` | #5206, #5246, #5247 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5258 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #5271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5261 `Ba <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5284 `Fe <- (Type<=6) [RHS<=1]` | #5278, #5280, #5281, #5282 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5286 `Fe <- (Al<=0.5, ID<=4, Na<=0.6) [RHS<=0]` | #5432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5287, #5353, #5422 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5359 `Fe <- (ID<=5, K<=0.6, Na<=0.3) [RHS<=0]` | #5288, #5431 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5290 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #5344, #5362, #5366, #5370, #5388, #5424 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #5292 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #5291, #5293 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5307 `Fe <- (Al<=0.2, Ca<=1, Na<=0.6) [RHS<=0]` | #5296, #5312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5298 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #5308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5299 `Fe <- (Al<=0.3, K<=0.2, Si<=0.4) [RHS<=0]` | #5363 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5302 `Fe <- (Mg<=0.6, Si<=0.1, Type<=2) [RHS<=0]` | #5317, #5338, #5395 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5303 `Fe <- (Mg<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5316, #5396 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5304 `Fe <- (ID<=6, K<=0.3, Si<=0.6) [RHS<=0]` | #5383 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5313, #5336, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #5330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5320 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #5352, #5375, #5379, #5421 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5321 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #5430 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5405 `Fe <- (K<=0.1, Mg<=0.6, Si<=0.6) [RHS<=0]` | #5322, #5423 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5327 `Fe <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5345, #5356 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5365 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5380 `Fe <- (Ca<=2, ID<=6, Si<=0.1) [RHS<=0]` | #5334, #5346 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5337 `Fe <- (Al<=0.4, Mg<=0.6, Si<=0.4) [RHS<=0]` | #5368, #5385 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5341, #5392, #5393 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5390 `Fe <- (Mg<=0.6, Na<=0.6, Si<=0.4) [RHS<=0]` | #5343, #5369 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5360, #5376, #5407 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5378 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #5348, #5374 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5349 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #5381 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5350 `Fe <- (Al<=0, Mg<=0.6) [RHS<=0]` | #5437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5354 `Fe <- (ID<=6, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #5355, #5413 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5411 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #5358 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5425 `Fe <- (Al<=0.5, K<=0.6, Si<=0.4, Type<=2) [RHS<=0]` | #5364, #5391 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5435 `Fe <- (Na<=0, Si<=0.6, Type<=1) [RHS<=0]` | #5367, #5387 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5371, #5386 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5382 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5426 `Fe <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=0]` | #5377 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5446 `Type <- (Fe<=6) [RHS<=6]` | #5442, #5444, #5445, #5447 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455, #5458, #5461 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #5451 `Type <- (K<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5449, #5459 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5474 `Type <- (Al<=0.2, Mg<=0.4, Na<=0, Si<=0.3) [RHS<=4]` | #5466, #5478, #5479, #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 3 | #5481 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #5483, #5485, #5486 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5487 `Type <- (Al<=0, Ca<=2, K<=0.4, Si<=0) [RHS<=2]` | #5496, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #5488 `Type <- (Al<=0.6, Mg<=0, Na<=0) [RHS<=2]` | #5489, #5491, #5493, #5523, #5524, #5532, #5541, #5548, #5549, #5552 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5515 `Type <- (Al<=0, K<=0.5, Mg<=0.5, Si<=0.1) [RHS<=2]` | #5492, #5517, #5537 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5530 `Type <- (Al<=0, Ca<=2, Mg<=0.4, Si<=0.1) [RHS<=2]` | #5494, #5536, #5540 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5500 `Type <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=2]` | #5505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5546 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #5502, #5516, #5535, #5547 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5545 `Type <- (Al<=0, Mg<=0.6, Si<=0) [RHS<=2]` | #5503, #5511, #5512 | condizione ridondante × 3 |
| RHS=Type, soglia 2 | #5508 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #5534 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5558 `Type <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5553, #5565, #5568, #5585, #5591, #5595 | sbilanciata × 6 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5559 `Type <- (ID<=6, K<=0.6, Na<=0.5) [RHS<=1]` | #5555, #5566, #5592, #5596 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #5578 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #5556, #5571 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560, #5586, #5594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5577 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #5561, #5581 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5579 `Type <- (ID<=1, K<=0.6) [RHS<=1]` | #5562, #5573 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5598 `Type <- (K<=0, Mg<=0, Na<=0, Si<=0.3) [RHS<=1]` | #5564 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5575 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #5593 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5590 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #5580 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5747 `Type <- (Ca<=2, ID<=1, Na<=0.6) [RHS<=0]` | #5599, #5603, #5616, #5623, #5633, #5681, #5703 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5604 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #5600, #5617, #5748 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5601 `Type <- (ID<=2, Mg<=0, Na<=0.6) [RHS<=0]` | #5613, #5629, #5642, #5652, #5655, #5659, #5720, #5724, #5736, #5741, #5742, #5754, #5761 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5751 `Type <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=0]` | #5602, #5606, #5619, #5621, #5634, #5678, #5749 | sbilanciata × 7 |
| RHS=Type, soglia 0 | #5605 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #5667, #5668, #5669, #5682, #5684, #5704, #5706 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #5620 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #5607, #5679, #5750 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5608 `Type <- (Al<=0.6, ID<=6, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #5609, #5688, #5689, #5701, #5714 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #5624 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #5610, #5660, #5691, #5708, #5711 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5611, #5612, #5702 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5615 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #5641, #5654, #5661, #5675, #5696, #5700, #5705, #5713, #5727, #5728, #5740, #5760 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5618 `Type <- (ID<=2, K<=0, Na<=0.6) [RHS<=0]` | #5643, #5712, #5726, #5738, #5739 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5650 `Type <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5627, #5636, #5758 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5637, #5651, #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5759 `Type <- (Al<=0.5, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5630, #5638, #5653, #5755 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #5639 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #5664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5697, #5721, #5732 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5647 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.6) [RHS<=0]` | #5649, #5722, #5723, #5733, #5734, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 0 | #5648 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5657 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #5662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5665 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5698 `Type <- (Al<=0, Ca<=1, ID<=6, K<=0.4) [RHS<=0]` | #5737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5756 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4676 | `Ba <- (K<=0.6) [RHS<=3]` | 1861 |
| 4678 | `Ba <- (Fe<=6) [RHS<=3]` | 2328 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 77.90%; il minimo è 77.90%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3581 regole riduce il termine quadratico di circa **2.6 volte** ((5763/3581)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 2140 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_4/soglia_6/rfd_potate_glass_86_4_soglia_6.csv`
