# Potatura semantica delle RFD — glass_64_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_64_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3465 |
| RFD rimosse | 2298 |
| Riduzione | 39.9% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3465 |
| Cluster con più di una RFD | 759 |
| Cluster da una sola RFD | 2706 |
| RFD con donor set vuoto (non fuse) | 1966 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.77x |

## Lettura del risultato

La riduzione è 39.9% (2298 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 759 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 7 regole; rappresentante scelta: #1865 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1581 | `K <- (Al<=0.4, Ca<=3, Mg<=0.3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | 6 | 67 | 0.3637 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1674 | `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | 5 | 65 | 0.4663 | 0.0746 | sbilanciata (somma distanze 0.4663 contro 0.3593) |
| 1865 | `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | 5 | 69 | 0.3593 | 0.0000 | **rappresentante** |

La regola #1581 ha 6 attributi LHS contro 5 di #1865, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 13 regole; rappresentante scelta: #1852 `K <- (Ca<=1, Na<=0.4, Si<=0) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1398 | `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | 3 | 4 | 2.0000 | 0.2000 | sbilanciata (somma distanze 2.0000 contro 0.6000) |
| 1845 | `K <- (Ca<=2, Na<=0.3, Si<=0) [RHS<=0.6]` | 3 | 4 | 2.0000 | 0.2000 | sbilanciata (somma distanze 2.0000 contro 0.6000) |
| 1852 | `K <- (Ca<=1, Na<=0.4, Si<=0) [RHS<=0.6]` | 3 | 5 | 0.6000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1852 ha la somma di distanze minima (0.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1398 (2.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.5 | #112 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #117, #132, #134, #164, #168, #170 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #113 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #136, #139, #140, #141, #153 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #181 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #119, #129, #135, #175, #185, #190, #196, #198, #199 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #174 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.6) [RHS<=0.5]` | #142 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #171 `Mg <- (Al<=0.6, ID<=2, K<=0, Na<=0.6, Si<=0.5) [RHS<=0.5]` | #172, #173 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #220 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #225, #232 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #235 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #227, #236 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #228 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #261 `Mg <- (ID<=2, K<=0, Si<=0.1) [RHS<=0.3]` | #307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #295, #296, #298, #299, #320 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #268 `Mg <- (ID<=2, K<=0, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #351 `Mg <- (ID<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #326, #327, #368, #384 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #350 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #376 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #471 `Al <- (Ba<=0, K<=0, Mg<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.6]` | #478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #526 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #472, #479, #481, #529 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #590 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #494, #501, #522, #601, #698 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #495 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #500, #523 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #503 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #532, #544, #606, #623, #687, #712, #714 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #512, #653, #660, #673, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #608 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #507, #654, #674 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #610 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #509, #579, #676, #693 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #619 `Al <- (Ca<=0, ID<=1, Si<=0.4) [RHS<=0.6]` | #514, #516, #552 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #520 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #548, #549, #555 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #524 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #690 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #528 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=2) [RHS<=0.6]` | #563, #708 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #531 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #667, #715 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #550 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #574 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #622, #686 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #612 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #613, #688 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #615, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #624 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #677 `Al <- (Ba<=0, ID<=6, Mg<=0, Na<=0.5, Si<=0.5) [RHS<=0.6]` | #625, #694 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #659 `Al <- (ID<=6, K<=0, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #748, #774, #844, #871 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #880 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #745 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #756, #885 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #829 `Al <- (Ca<=0, ID<=1, Na<=0.6, Si<=0.4) [RHS<=0.5]` | #753, #784 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #759, #812, #862, #867, #877 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #777 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #828 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #789, #830, #884, #895, #903 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #796 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #810 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #835 `Al <- (ID<=6, K<=0, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #837 `Al <- (ID<=2, K<=0.6, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #882 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #849 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #853 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0, Si<=0.6) [RHS<=0.5]` | #898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #876 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=0.5]` | #854, #911 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #897 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0.5]` | #914 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #974, #1003, #1006 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #945 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #975, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #1044 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1065, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #1046 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1066, #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #1102 `Al <- (ID<=1, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #1117, #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1166 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #1167, #1169, #1170, #1176, #1177, #1178, #1183, #1187, #1188, #1194, #1195, #1196, #1197, #1200, #1201, #1202, #1203, #1206, #1207, #1209 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.6 | #1168 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1175, #1181 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1204 `Si <- (Al<=0.1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1205, #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #1216 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #1213, #1222, #1223, #1224, #1225, #1226, #1263, #1264, #1265, #1266, #1268, #1269, #1270, #1271, #1272, #1273, #1274, #1280, #1281, #1282, #1283 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1237 | condizione ridondante × 1 |
| RHS=Si, soglia 0.4 | #1301 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #1286, #1287, #1288, #1291, #1302, #1303, #1304, #1305, #1306, #1307, #1310, #1311, #1312, #1313, #1314, #1315, #1316, #1317, #1318, #1325, #1326, #1327 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 0.3 | #1332 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #1333, #1340, #1341, #1342, #1343, #1344, #1345, #1346, #1347, #1348, #1354, #1355, #1356, #1357, #1358, #1359, #1360, #1361 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #1362 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #1364 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1366 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1622, #1689 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1418 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1892 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1525 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #1371, #1427, #1526 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1527, #1693, #1696 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1373 `K <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1528, #1745 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1374, #1378, #1532, #1769 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1654 `K <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1375, #1615, #1694, #1695, #1891 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1376, #1530, #1543, #1617, #1642, #1643, #1771 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1379 `K <- (Al<=0.6, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1619, #1699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1464 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #1380, #1409, #1416, #1417, #1437, #1459, #1460, #1461, #1480, #1489, #1505, #1561, #1605, #1664, #1665, #1679, #1692, #1700, #1703, #1704, #1710, #1716, #1742, #1743, #1744, #1748, #1749, #1751, #1752, #1753, #1768, #1800, #1815, #1818, #1826, #1827, #1833, #1834, #1835, #1898, #1899 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426, #1814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1701 `K <- (Al<=0.2, Ca<=1, Na<=0) [RHS<=0.6]` | #1382, #1428, #1429, #1431, #1708, #1775 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1383 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #1819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1384 `K <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1385 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1386 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1618, #1620, #1772 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1387, #1545, #1558, #1735, #1806, #1888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1388 `K <- (Ba<=0, ID<=3, Mg<=0.6, Si<=0.3) [RHS<=0.6]` | #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1778, #1836 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1390 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1463, #1740 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1465 `K <- (Ba<=1, ID<=6, Si<=0) [RHS<=0.6]` | #1391, #1557, #1734, #1895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1396, #1445, #1511, #1515, #1569, #1591, #1758, #1787 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1852 `K <- (Ca<=1, Na<=0.4, Si<=0) [RHS<=0.6]` | #1398, #1486, #1521, #1522, #1572, #1594, #1756, #1760, #1762, #1767, #1799, #1845 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1508, #1551, #1724, #1868 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1564 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1410 `K <- (Ca<=1, ID<=3, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1546, #1828 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1500 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #1411, #1433 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1825 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #1412, #1490, #1491, #1666 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1413 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #1683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1791 `K <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=4) [RHS<=0.6]` | #1419, #1420, #1820 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422, #1425 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1707 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1430 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1432 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #1495, #1504, #1641, #1645 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #1435 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #1499, #1887 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1436 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #1682, #1776 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1438 `K <- (Al<=0.6, Si<=0, Type<=0) [RHS<=0.6]` | #1482, #1598, #1627, #1713, #1837, #1840, #1882 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1439 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #1821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1874 `K <- (Al<=0.6, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1441, #1624, #1864, #1876 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1580, #1792 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1659 `K <- (Ca<=2, Mg<=0.6, Si<=0) [RHS<=0.6]` | #1444, #1473, #1477, #1766, #1803, #1842, #1843, #1877, #1878 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #1446 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1668, #1858 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1662 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1447, #1450, #1455, #1712 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1448, #1503, #1730, #1855 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1457, #1731, #1863 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1501 `K <- (Ba<=0, Ca<=4, ID<=1, Na<=0.6) [RHS<=0.6]` | #1462, #1494 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1728 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1470 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.6]` | #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1796 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1476, #1798 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1636 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1479, #1583, #1673, #1783, #1794, #1861 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1483 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #1634, #1880, #1883 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1600 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1492 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #1802 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1493 `K <- (Al<=0.6, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #1687 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1496 `K <- (Al<=0.5, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1497 `K <- (Al<=0.6, ID<=3, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1498 `K <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #1613 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1553, #1900 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1520 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1539 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1531, #1698 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1867 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1533, #1853 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1536 `K <- (Al<=0.2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1647, #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1648, #1890 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1544 `K <- (Ca<=1, ID<=5, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1621, #1697, #1770 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1549 `K <- (Al<=0.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1562, #1607, #1706 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1817 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1565, #1705 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1795 `K <- (Ca<=2, Mg<=0.6, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #1575, #1595, #1779 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1592 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1576, #1578, #1579 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1859 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1577, #1670, #1780 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1865 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1581, #1582, #1674, #1781, #1782, #1862 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1805 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #1584, #1807 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1663, #1678, #1736 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1761 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1589, #1603 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1590 `K <- (Al<=0.6, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1630 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1669 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1631 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1675 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1671, #1856 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1635 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=0.6]` | #1875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1637 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0) [RHS<=0.6]` | #1638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1640 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1676 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1889 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1652, #1653, #1893 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1656 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1667 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1677 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1709 `K <- (Ca<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1680, #1681 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1715 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #1686 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1691 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1688, #1690, #1746 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1711 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1717 `K <- (Al<=0, Ca<=1, Mg<=0.6, Type<=3) [RHS<=0.6]` | #1764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1737 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #1718 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1785 `K <- (Al<=0, Ba<=1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1722 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1723 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #1725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1822 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #1765, #1839 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1789 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #1811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1831 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #1801 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1804 `K <- (Al<=0.6, Mg<=0.2, Si<=0, Type<=5) [RHS<=0.6]` | #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1829 `K <- (Al<=0.2, Ca<=1, ID<=5, Mg<=0.6) [RHS<=0.6]` | #1824, #1832 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1848 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1901 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1871 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1854 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1991 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1930, #2050 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1908 `K <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #1909, #1978, #1989, #2021 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #2023 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #1910, #1953 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1935 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #1912, #1917, #1920, #1921, #1922, #1925, #1928, #1929, #1932, #1934, #1936, #1942, #1943, #1944, #1945, #1946, #1952, #1966, #1967, #1969, #1971, #1974, #1976, #1977, #1980, #1998, #2005, #2010, #2014, #2015, #2040, #2041, #2042, #2051, #2052, #2053 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #1918 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.1) [RHS<=0.5]` | #1931, #1939, #1970, #1973, #1975 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1926, #1972 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1924 `K <- (Ba<=0, Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #1958, #1999 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1965 `K <- (Al<=0.1, Mg<=0, Si<=0) [RHS<=0.5]` | #1937, #1986, #1993, #2002, #2006, #2011, #2016, #2030, #2045 | condizione ridondante × 9 |
| RHS=K, soglia 0.5 | #1940 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #2020 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1941 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #1968, #1981, #2039, #2049 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #1947 `K <- (Al<=0, Si<=0, Type<=2) [RHS<=0.5]` | #1964, #1990 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1948 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #1951, #2009, #2027, #2033 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1957 `K <- (Al<=0.1, Ba<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=0.5]` | #2000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1979 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #2008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1992 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #1996, #2032, #2043 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #2031 `K <- (Ba<=1, ID<=3, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #2048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2056 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #2057, #2058, #2059, #2061, #2062, #2071, #2072, #2073, #2079, #2081, #2082, #2083, #2084, #2085, #2086, #2087, #2088, #2092, #2093, #2094, #2095, #2096, #2097, #2098, #2111, #2112, #2113, #2114, #2115, #2116, #2120, #2122, #2123, #2154, #2157, #2170, #2184, #2185, #2186, #2187, #2188, #2199, #2200 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.4 | #2060 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #2138, #2139, #2156 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2063 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2146, #2147 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2065 `K <- (Al<=0.1, ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #2118 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2066 `K <- (Al<=0.1, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2153 `K <- (Al<=0.1, Mg<=0, Si<=0, Type<=1) [RHS<=0.4]` | #2067, #2078, #2110, #2117, #2132, #2135, #2137, #2152, #2169, #2180, #2191 | condizione ridondante × 11 |
| RHS=K, soglia 0.4 | #2100 `K <- (Al<=0, Si<=0, Type<=1) [RHS<=0.4]` | #2074, #2076, #2140, #2141, #2167 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #2080 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0, Na<=0.1) [RHS<=0.4]` | #2091, #2119 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2090 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=0.4]` | #2131, #2145, #2189 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #2121 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2155 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2282 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #2201, #2204, #2208, #2211, #2213, #2226, #2227, #2228, #2242, #2243, #2245, #2246, #2268, #2276, #2280, #2291, #2292, #2301 | condizione ridondante × 18 |
| RHS=K, soglia 0.3 | #2202 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #2212, #2225 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2205 `K <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2221, #2244, #2283, #2293, #2294 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.3 | #2209 `K <- (Ba<=1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #2206, #2222, #2256, #2257, #2258, #2271, #2273, #2274, #2278, #2285, #2295, #2298 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.3 | #2290 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2220, #2263, #2284, #2299 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2235 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #2255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2304 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #2305, #2306, #2307, #2318, #2319, #2322, #2324, #2325, #2326, #2333, #2334, #2335, #2336, #2337, #2338, #2339, #2340, #2341, #2342, #2343, #2344, #2345, #2346, #2347, #2354, #2362, #2363, #2364, #2365, #2366, #2369, #2370, #2371, #2381, #2392, #2417, #2418, #2419, #2426, #2471, #2472, #2473, #2474, #2475 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.2 | #2415 `K <- (Al<=0.2, Mg<=0, Si<=0, Type<=0) [RHS<=0.2]` | #2309, #2310, #2317, #2327, #2356, #2376, #2377, #2378, #2407, #2428, #2441 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2311 `K <- (Al<=0.6, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2331, #2442, #2445 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #2323 `K <- (Ca<=1, ID<=6, Mg<=0, Na<=0.1) [RHS<=0.2]` | #2316, #2332, #2447 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #2373 `K <- (Al<=0.1, Mg<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.2]` | #2375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2449, #2459 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #2477 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #2478, #2493, #2494, #2495, #2496, #2523, #2524, #2525, #2526, #2527, #2575, #2576, #2577, #2578, #2579, #2580 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #2544 `K <- (Al<=0.2, ID<=6, Mg<=0, Si<=0) [RHS<=0.1]` | #2481, #2490, #2518, #2548 | condizione ridondante × 4 |
| RHS=K, soglia 0 | #2583 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #2603, #2626, #2627, #2628, #2629 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2656, #2681 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2699 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638, #2657 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2640 `Ca <- (Al<=0.6, K<=0.3, Si<=0.2) [RHS<=6]` | #2641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2665 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #2653, #2680 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2690 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2668 `Ca <- (Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2676 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672, #2675 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2696 `Ca <- (Al<=0.4, K<=0.4, Si<=0.6, Type<=4) [RHS<=6]` | #2683, #2684, #2692 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #2685 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.6) [RHS<=6]` | #2695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2686 `Ca <- (K<=0.6, Na<=0.6, Si<=0.6) [RHS<=6]` | #2700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2736 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #2702, #2774 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2804 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #2704, #2777 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2707 `Ca <- (Al<=0.3, Na<=0.1, Si<=0.6) [RHS<=5]` | #2795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2708 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2713 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.3) [RHS<=5]` | #2782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2823 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2717 `Ca <- (Mg<=0.6, Na<=0) [RHS<=5]` | #2740, #2756, #2792, #2819 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2719 `Ca <- (Al<=0.6, K<=0.4, Si<=0) [RHS<=5]` | #2721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2723 `Ca <- (Mg<=0.6, Si<=0.6, Type<=1) [RHS<=5]` | #2724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2726, #2781 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2750 `Ca <- (ID<=6, K<=0.1) [RHS<=5]` | #2727 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2789 `Ca <- (Al<=0.5, Na<=0.4, Si<=0.6, Type<=1) [RHS<=5]` | #2729, #2730 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2753 `Ca <- (Na<=0, Si<=0.6) [RHS<=5]` | #2733 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2737 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #2775 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2742 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #2738 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2813 `Ca <- (Al<=0, Si<=0.3) [RHS<=5]` | #2741, #2809 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2799, #2827 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2788 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2765 `Ca <- (Al<=0.4, ID<=6, Si<=0.5) [RHS<=5]` | #2766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2802 `Ca <- (K<=0.6, Na<=0.4, Si<=0.4) [RHS<=5]` | #2828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2807 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #2811, #2812 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2814 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2820 `Ca <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2869 `Ca <- (K<=0, Na<=0) [RHS<=4]` | #2832, #2844, #2853, #2896, #2908, #2916, #2917, #2929, #2943 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2874 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #2834, #2918, #2944 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2840 `Ca <- (Mg<=0.6, Si<=0.1, Type<=4) [RHS<=4]` | #2876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2894 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2913 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.6) [RHS<=4]` | #2845, #2912 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2879 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2858 `Ca <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=4]` | #2872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2933 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #2861, #2873, #2939 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #2864 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #2915 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2871, #2941 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2936 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=4]` | #2870, #2928 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2903 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.4, Type<=1) [RHS<=4]` | #2877 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2901 `Ca <- (Al<=0.3, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2880 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2884 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2897 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=4) [RHS<=4]` | #2926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2938 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2907 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=4]` | #2905, #2931 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2924 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #2937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2947 `Ca <- (Al<=0, ID<=6, Na<=0.6) [RHS<=3]` | #2972, #3023, #3024, #3055, #3091, #3128, #3135, #3206, #3207 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #2948 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.6, Na<=0.3) [RHS<=3]` | #3115 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #3116, #3159 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2954 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #3056 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #2962, #3197 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2963 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3092, #3162 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2966 `Ca <- (ID<=3, K<=0.6, Si<=0.3) [RHS<=3]` | #3014, #3104, #3153 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2973 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.2, Type<=2) [RHS<=3]` | #3077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3184 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=3]` | #2974, #3113 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2977 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3106 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3198 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #2978 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2980 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #2983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2984 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #2986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2985 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.5) [RHS<=3]` | #3069 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3147 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #2989 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2993 `Ca <- (K<=0.6, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #3001, #3120 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #2997 `Ca <- (K<=0.6, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #3028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2999 `Ca <- (K<=0.3, Na<=0.4, Si<=0.6, Type<=0) [RHS<=3]` | #3002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3003 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #3074 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3004 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #3130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3011 `Ca <- (ID<=6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=3]` | #3102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3194 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #3012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3013 `Ca <- (ID<=6, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3020 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #3018 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3019 `Ca <- (Al<=0.1, K<=0.1, Na<=0.6, Type<=0) [RHS<=3]` | #3190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3022 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #3040, #3178 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3156 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #3027 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3029 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #3064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3036 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=1) [RHS<=3]` | #3085, #3186 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3037 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Si<=0.3) [RHS<=3]` | #3179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3042 `Ca <- (K<=0.6, Mg<=0.6, Na<=0) [RHS<=3]` | #3068, #3100, #3209, #3211 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3043 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.1) [RHS<=3]` | #3096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3107 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3044, #3168, #3169, #3171, #3205 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #3045, #3170 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3046, #3047 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3050 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.6, Si<=0.1, Type<=5) [RHS<=3]` | #3048, #3049 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3054 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #3095, #3166, #3167 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3142 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3063 `Ca <- (Al<=0.3, K<=0.6, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3131 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3065 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3124 `Ca <- (Al<=0.2, Na<=0.6, Si<=0.5, Type<=0) [RHS<=3]` | #3066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3119 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #3072 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3076 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=3]` | #3181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3185 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.6) [RHS<=3]` | #3082, #3114, #3117 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3163 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Si<=0.6) [RHS<=3]` | #3093, #3193 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3094 `Ca <- (Al<=0.2, ID<=6, Si<=0.5, Type<=0) [RHS<=3]` | #3164, #3165 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3101 `Ca <- (ID<=6, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=3]` | #3103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3112, #3183 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3127 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3139 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3148 `Ca <- (Mg<=0.6, Na<=0.1, Si<=0.6, Type<=3) [RHS<=3]` | #3151, #3176 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3307, #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3216 `Ca <- (Al<=0, ID<=4, Na<=0.6) [RHS<=2]` | #3217, #3219, #3229, #3239, #3245, #3250, #3252, #3281, #3303, #3366, #3423, #3444, #3452, #3466, #3475, #3478, #3479, #3486, #3499, #3515, #3519, #3561, #3572, #3573, #3595, #3616 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #3218 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #3402, #3481 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3222 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3495 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3420 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3223 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3224 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3227 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3329 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3232 `Ca <- (Ba<=1, ID<=6, Mg<=0, Si<=0.3) [RHS<=2]` | #3255, #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3235, #3243, #3247, #3249, #3279, #3291, #3338, #3388, #3398, #3451, #3467, #3469, #3514, #3529, #3574, #3592 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3354 `Ca <- (Fe<=0, ID<=6, K<=0.6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3620 `Ca <- (Ba<=0, ID<=6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3240 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3251 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #3244, #3345 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3502 `Ca <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3253, #3599 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3445 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3257 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3576 `Ca <- (Al<=0, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=2]` | #3258, #3509 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3261 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=3) [RHS<=2]` | #3273, #3551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3438 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #3266, #3556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3397 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #3269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3545 `Ca <- (ID<=6, K<=0.6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3270, #3372, #3392, #3543 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3585 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3548 `Ca <- (ID<=6, K<=0.6, Na<=0.2, Si<=0.3) [RHS<=2]` | #3272, #3297 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3441 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3455 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #3280 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3283 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #3286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3456 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #3284, #3457 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3341 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #3287, #3342, #3343, #3458, #3462, #3464, #3468 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3459 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #3288, #3290, #3293 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3460 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #3289 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3538 `Ca <- (ID<=1, K<=0.3, Na<=0.6) [RHS<=2]` | #3295 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3296 `Ca <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3298 `Ca <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.6) [RHS<=2]` | #3369 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3299, #3630 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3500 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #3300 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3301 `Ca <- (ID<=1, K<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3521 `Ca <- (Al<=0.1, ID<=3, Si<=0.6) [RHS<=2]` | #3302, #3401, #3593 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3594 `Ca <- (Al<=0.6, ID<=4, K<=0.2, Si<=0.2) [RHS<=2]` | #3304, #3305, #3323, #3391, #3407, #3544, #3623 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3310 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3566 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #3311 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3610 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #3312 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3315, #3607 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3319 `Ca <- (Ba<=1, Fe<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3321 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3600 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3325, #3427, #3575 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3330, #3532 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3332 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.1, Na<=0.6, Type<=2) [RHS<=2]` | #3496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3560 `Ca <- (Al<=0.6, Mg<=0, Na<=0.6, Type<=0) [RHS<=2]` | #3333, #3431 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3334 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3335, #3533 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3351 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #3337, #3426, #3488 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3557 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3350 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3425, #3487 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3520 `Ca <- (Al<=0.6, ID<=1, Si<=0.4) [RHS<=2]` | #3368, #3405, #3522, #3586 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3370, #3590, #3591 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3371 `Ca <- (Ba<=0, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #3461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3375 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3376 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=2]` | #3378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3377 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3531 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3383, #3570, #3571 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3384 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3491 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3387 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3474 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3393 `Ca <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #3476, #3618 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3394 `Ca <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.3) [RHS<=2]` | #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3396, #3542 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3403 `Ca <- (Al<=0.6, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #3550, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3406 `Ca <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=2]` | #3624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3437 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3421 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #3484, #3588 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3435 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3443, #3553 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3436 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #3554 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3439 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #3440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3517 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #3448, #3617 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3453 `Ca <- (Al<=0, K<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #3602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3626 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #3473 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3541 `Ca <- (ID<=6, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3477, #3549 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3492 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=2]` | #3494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3503 `Ca <- (ID<=4, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #3501, #3596 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3504 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #3628 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3507 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3555, #3625 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3526, #3530, #3569 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3528 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3565 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3631 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #3632, #3634, #3652, #3654, #3656, #3658, #3659, #3660, #3668, #3688, #3689, #3690, #3694, #3697, #3701, #3702, #3708, #3709, #3718, #3729, #3744, #3745, #3746, #3756, #3757, #3760, #3761, #3762, #3763, #3764, #3765, #3766, #3769, #3781, #3787, #3797, #3804, #3834, #3844, #3871, #3890, #3897, #3904, #3921, #3925, #3927, #3931, #3945, #3966, #3982, #3983, #3990, #3995, #4002, #4012, #4016, #4032, #4033, #4060, #4068, #4072, #4074, #4077, #4078, #4089, #4091, #4092, #4094, #4109, #4110, #4111, #4122, #4123, #4125, #4135, #4143, #4158, #4160, #4161, #4186, #4201, #4218, #4223, #4229, #4230, #4231, #4236, #4248, #4263 | condizione ridondante × 80; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 1 | #3997 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #3633, #3730, #3743, #4200 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3648 `Ca <- (Al<=0.5, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #3635, #3640, #3647, #3703, #3974 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3637 `Ca <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.4) [RHS<=1]` | #3636, #3704, #3707, #3793 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3802 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #3638, #3705, #3792, #3798, #3814, #3958, #3970, #4162 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3796 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3639, #3644, #4000 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3967 `Ca <- (Ba<=1, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3641, #3790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3968 `Ca <- (Ba<=1, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3642, #3815, #3959 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3643 `Ca <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.4, Si<=0.2) [RHS<=1]` | #3706, #3791 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3645 `Ca <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=1]` | #3825, #3826, #3955 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3646 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=1]` | #3981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3803 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #3649, #3961, #3963, #3965, #4136, #4137 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3687, #3751, #3881, #3902, #3919, #3935, #4104, #4234 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3655 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #4192 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3661 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=1]` | #4193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3662 `Ca <- (Al<=0.1, Ba<=0, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=1]` | #3669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3664 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3678 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3979 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=1]` | #3666, #3681, #3684, #3980, #4079, #4081 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3964 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3667, #3680, #3683, #3978 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4124 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]` | #3670, #4127, #4195 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3671, #4031 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3672 `Ca <- (ID<=4, K<=0.6, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #3673, #3948 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3674 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3971 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3676, #3679, #3682, #3788 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3677 `Ca <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3770 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #3686, #3784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3691 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #3692, #3993 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3693 `Ca <- (Al<=0.6, Ba<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3695 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3799, #4023 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3696 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3699 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #3732, #3734 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3949 `Ca <- (ID<=6, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3813 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3714 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.6) [RHS<=1]` | #3739, #3740, #3783, #4117, #4198 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3715 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #3828, #3832, #4181 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4038 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3719, #4241, #4270 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3721 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3851 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #3722, #3858 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3723 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3724 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3942 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #4269 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4003 `Ca <- (Al<=0.6, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #3731, #3786, #4168, #4170, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4007 `Ca <- (Al<=0.2, ID<=6, Na<=0.2, Si<=0.1) [RHS<=1]` | #3733 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4205 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #3735, #3738 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4011 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #3736 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4210 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #3737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3741, #3998, #4207 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4196 `Ca <- (Al<=0.1, ID<=3, K<=0.6, Si<=0.6) [RHS<=1]` | #3742, #4212 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4010 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #3747 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4202 `Ca <- (Al<=0.6, ID<=1, K<=0.4, Si<=0.6) [RHS<=1]` | #3749, #3833, #4213, #4214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4254 `Ca <- (Al<=0.6, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #3750, #3879, #3918, #4255 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3752 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3874, #3880 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3753 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #4128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3754 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #3876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3755 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3878, #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3758 `Ca <- (Ba<=1, K<=0, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=1]` | #4015 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3795 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #3759, #3768, #3775, #3785, #3896, #3903, #3923, #3926, #3930, #3933, #3988, #4071, #4098 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #3772 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #3776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4095 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #3773 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3774 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4087 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #3777 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4082 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3782, #3809 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3789 `Ca <- (Ba<=0, ID<=4, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #4028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3806 `Ca <- (ID<=6, K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4199 `Ca <- (Al<=0.3, ID<=6, K<=0, Si<=0.3) [RHS<=1]` | #3808, #3820, #3829, #4206, #4211 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3957 `Ca <- (ID<=6, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3810, #3812, #3956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3951 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3811, #3827, #4134 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4119 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #3816 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3817 `Ca <- (Al<=0.5, ID<=6, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3821, #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3819 `Ca <- (Al<=0.5, ID<=6, K<=0.2, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3818, #3824 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3835 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3869 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.1) [RHS<=1]` | #3836, #4177, #4178 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3842, #3884 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3847 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #3864, #3865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #4057 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4058 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #3853, #3866, #4064 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3855 `Ca <- (Al<=0.6, K<=0.6, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #3868, #4049, #4066 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3856 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #3861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4172, #4173 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4258 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #3873 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #3882, #4044 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3889 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.4) [RHS<=1]` | #3894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3908, #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4276 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4278 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #3913, #3915 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4159 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #3943, #3946, #4164, #4260 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3950 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4021 `Ca <- (ID<=2, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=1]` | #3952, #4022, #4030 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4029 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3953 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4167 `Ca <- (ID<=1, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=1]` | #3960, #4118 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4005 `Ca <- (Al<=0.3, ID<=6, Na<=0.1, Si<=0.1) [RHS<=1]` | #3962 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4017 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #3984, #3985, #3986, #3994, #4001, #4004, #4014, #4059, #4065, #4083, #4148, #4169, #4197, #4208, #4216, #4238, #4257 | condizione ridondante × 17 |
| RHS=Ca, soglia 1 | #3999 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #4009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4008 `Ca <- (Al<=0.6, ID<=1, Na<=0.4, Si<=0.6) [RHS<=1]` | #4166, #4265 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4047, #4067 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #4267 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4046 `Ca <- (Al<=0, Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.6) [RHS<=1]` | #4268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4244 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #4048 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4050 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=1]` | #4175 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4062 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #4129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4063 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #4105 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4069 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #4070, #4176 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4090 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #4099, #4100, #4112, #4113, #4114, #4115, #4150, #4179, #4180, #4183, #4185, #4261 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #4103 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=1]` | #4106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4132 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4131, #4174 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4138 `Ca <- (Al<=0.6, ID<=3, K<=0.5, Mg<=0.2, Na<=0.6) [RHS<=1]` | #4140, #4141, #4142 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4139 `Ca <- (Al<=0.5, ID<=5, K<=0.6, Mg<=0, Na<=0.2) [RHS<=1]` | #4227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4151 `Ca <- (Al<=0.1, K<=0.6, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #4271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4163 `Ca <- (ID<=2, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #4209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4217 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0, Na<=0.4) [RHS<=1]` | #4182, #4184, #4219 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4226 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #4237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4232 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4245 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #4247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4275 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4280 `Ca <- (Al<=0, ID<=6, Na<=0) [RHS<=0]` | #4281, #4282, #4284, #4285, #4291, #4292, #4293, #4295, #4296, #4298, #4299, #4300, #4301, #4302, #4308, #4309, #4314, #4315, #4317, #4318, #4320, #4321, #4322, #4325, #4327, #4328, #4329, #4331, #4335, #4336, #4337, #4339, #4340, #4341, #4342, #4343, #4344, #4345, #4346, #4347, #4348, #4349, #4350, #4351, #4352, #4353, #4354, #4355, #4356, #4359, #4360, #4365, #4366, #4367, #4369, #4371, #4372, #4377, #4378, #4381, #4386, #4387, #4388, #4390, #4391, #4393, #4399, #4400, #4402, #4403, #4413, #4417, #4420, #4421, #4422, #4423, #4425, #4426, #4427, #4430, #4431, #4432, #4433, #4434, #4435, #4436, #4442, #4444, #4451, #4458, #4459, #4462, #4463, #4464, #4469, #4471, #4472, #4480, #4485, #4486, #4487, #4489, #4493, #4494, #4495, #4496, #4497, #4500, #4501, #4502, #4504, #4508, #4510, #4514, #4519, #4523, #4524, #4525, #4526, #4531, #4532, #4533, #4534, #4542, #4544, #4547, #4556, #4568, #4569, #4570, #4571, #4573, #4574, #4576, #4579, #4580, #4581, #4582, #4587, #4588, #4589, #4593, #4596, #4611, #4614, #4616, #4628, #4629, #4630, #4631, #4634, #4635, #4641, #4645, #4646, #4647, #4648, #4649, #4650, #4652, #4654, #4655, #4657, #4658, #4660, #4663, #4664 | condizione ridondante × 164; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4429 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #4283, #4286, #4376 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4653 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #4288, #4409, #4478, #4561, #4662 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4290 `Ca <- (Al<=0.3, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #4297, #4307, #4312, #4375, #4383, #4540, #4604, #4626, #4640, #4643, #4644 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4659 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #4310 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4334 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4311, #4316, #4319, #4323, #4324, #4326, #4330, #4361, #4401, #4424, #4460, #4461, #4503, #4522, #4567, #4585, #4637, #4656 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4332 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4373, #4374, #4380, #4385, #4395, #4406, #4412, #4414, #4467, #4468, #4528, #4619 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4333 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #4357, #4364, #4379, #4389, #4396, #4405, #4439, #4466, #4475, #4476, #4527, #4530, #4627 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #4362 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #4370, #4384, #4392, #4394, #4397, #4410, #4411, #4438, #4441, #4443, #4455, #4456, #4457, #4465, #4470, #4479, #4488, #4491, #4529, #4537, #4546, #4559, #4564, #4601, #4602, #4606, #4620, #4623, #4624, #4625, #4666 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4382 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4450 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4415 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #4437, #4506, #4509, #4511, #4518, #4520, #4538, #4543, #4545, #4554, #4562, #4586, #4590, #4600, #4651, #4665, #4668, #4669 | condizione ridondante × 18 |
| RHS=Ca, soglia 0 | #4428 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #4609 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4473 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4440, #4445, #4452, #4453, #4474, #4481 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4477 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #4446 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4617 `Ca <- (ID<=3, K<=0.5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #4447 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4618 `Ca <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #4448, #4449, #4603 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #4482 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.6) [RHS<=0]` | #4615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4633 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #4490 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4539 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #4558, #4565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4578 `Ca <- (Ba<=0, ID<=4, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #4592 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4584 `Ca <- (Ba<=0, ID<=4, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #4670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4610 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #4621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4680 `Ba <- (Type<=6) [RHS<=3]` | #4674, #4677, #4678 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4681 `Ba <- (Al<=0.6, ID<=6, Na<=0.6) [RHS<=2]` | #4726, #4790 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #4682 `Ba <- (Ca<=0, Si<=0.6) [RHS<=2]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4816 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #4683 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4808 `Ba <- (Ca<=2, K<=0.6, Si<=0.5) [RHS<=2]` | #4684, #4711, #4737, #4783, #4807, #4811 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4686 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.6) [RHS<=2]` | #4710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4716 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #4687, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4723 `Ba <- (K<=0.6, Na<=0) [RHS<=2]` | #4688 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4745 `Ba <- (Mg<=0.6, Na<=0.1, Type<=4) [RHS<=2]` | #4690, #4702 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4691, #4694, #4695, #4743, #4748 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692, #4782 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4822 `Ba <- (Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #4693, #4767, #4779 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4697 `Ba <- (K<=0, Mg<=0.6) [RHS<=2]` | #4741, #4763 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4736, #4758, #4786, #4788, #4806 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4724 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #4703, #4718, #4733 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735, #4805 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4705 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4766 `Ba <- (Al<=0.1, Mg<=0.6, Type<=1) [RHS<=2]` | #4707, #4796 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4815 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #4715, #4728, #4751 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4717 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4734, #4781, #4809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4722 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #4729, #4784, #4823 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4799 `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]` | #4732, #4738, #4759, #4764, #4773 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4744, #4778 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4755 `Ba <- (Al<=0.2, Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4742, #4780, #4792 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4761 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #4772, #4774 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4795 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #4798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4803 `Ba <- (Ca<=4, Na<=0, Si<=0.6) [RHS<=2]` | #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4828 `Ba <- (Al<=0.6, ID<=3, Na<=0.4) [RHS<=1]` | #4942, #5077 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4925, #4971 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4886, #4994, #5043 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4871, #4896, #4915, #4917, #4924, #4950, #4951, #4952, #5028, #5059, #5060, #5061 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4842 `Ba <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.4) [RHS<=1]` | #4833, #4922 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4837, #5002 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4838 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #4848, #4859, #4876, #4935, #5003, #5005, #5071 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #4839 `Ba <- (Al<=0.6, Na<=0.1, Si<=0.4) [RHS<=1]` | #4868, #4898, #5051 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4841 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=1]` | #4869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4845 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #4975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #4930, #5022, #5067 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4977, #4979, #4981, #5046, #5087 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855, #4980 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4894, #4948, #4983, #5055 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4892 `Ba <- (Ca<=2, K<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4857, #4947, #4974 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #4858, #4943, #4961, #5014, #5025, #5044, #5049 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4863, #4904, #4990, #5073, #5088 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4864 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865, #4969, #4996, #4998 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899, #4906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4870 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #4982 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #5064 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4875 `Ba <- (Al<=0.6, Na<=0, Type<=0) [RHS<=1]` | #4949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4877 `Ba <- (Al<=0.1, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4881 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #5029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4883 `Ba <- (ID<=6, K<=0.6, Mg<=0.3, Si<=0.2) [RHS<=1]` | #5018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5056 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #4884 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4887, #4957 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5019 `Ba <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4888 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5070 `Ba <- (Al<=0.6, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #4889, #5032, #5033, #5089 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4963 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4973 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #4897, #4972 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #4918, #5031, #5079 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4903 `Ba <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=1]` | #5080 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4919 `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4997 `Ba <- (Al<=0.4, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #4923, #4970 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5084 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #4940, #5083 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4941 `Ba <- (Al<=0.1, ID<=4, Na<=0.6, Type<=0) [RHS<=1]` | #5078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #4946, #5009 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #5072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4960 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #5034 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4991 `Ba <- (K<=0.6, Mg<=0.6, Si<=0, Type<=1) [RHS<=1]` | #4992, #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5045 `Ba <- (Al<=0.2, Ca<=2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #5015, #5021, #5048 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #5016 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0, Type<=1) [RHS<=1]` | #5020, #5047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #5076 `Ba <- (Al<=0.6, Ca<=1, ID<=4, Na<=0.6) [RHS<=1]` | #5074, #5075 | sbilanciata × 2 |
| RHS=Ba, soglia 0 | #5168 `Ba <- (Al<=0.3, Ca<=4, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #5094, #5169, #5248 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #5095 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #5110, #5204, #5206, #5227, #5228, #5246, #5247 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #5099 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #5103, #5113, #5139, #5140, #5163, #5179, #5186 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5102 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #5217 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5138 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #5105, #5172, #5177, #5215, #5262 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #5106 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #5158 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5107 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0]` | #5130, #5150, #5173, #5199, #5267 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #5109 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.2) [RHS<=0]` | #5112, #5116, #5141, #5142, #5156, #5157, #5183, #5197, #5201, #5272 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5245 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #5127, #5219, #5240, #5266, #5268 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #5135 `Ba <- (Al<=0.3, ID<=6, K<=0.6, Na<=0.6, Si<=0.1) [RHS<=0]` | #5137, #5146, #5167, #5207 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #5212 `Ba <- (Al<=0.6, ID<=1, Mg<=0.2, Si<=0.1) [RHS<=0]` | #5144, #5145, #5147, #5208 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5218 `Ba <- (Al<=0.3, ID<=2, K<=0.6, Si<=0.1) [RHS<=0]` | #5258, #5260, #5271 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5252 `Ba <- (Al<=0.3, ID<=6, Na<=0.3, Si<=0.1) [RHS<=0]` | #5259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5282 `Fe <- (Ba<=6) [RHS<=1]` | #5278, #5280, #5281, #5284 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5286 `Fe <- (Al<=0.5, ID<=4, Na<=0.6) [RHS<=0]` | #5289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5292 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #5293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5296 `Fe <- (Al<=0.2, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5303 `Fe <- (Mg<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5321 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #5304 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5308 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #5327 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5316 `Fe <- (Al<=0.5, Si<=0.4, Type<=0) [RHS<=0]` | #5368 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5317 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #5338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5361 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5365 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5337 `Fe <- (Al<=0.4, Mg<=0.6, Si<=0.4) [RHS<=0]` | #5391 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5341, #5392 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5346 `Fe <- (ID<=6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5376 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5352 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5353, #5422 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5354 `Fe <- (ID<=6, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5409 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #5358 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5359 `Fe <- (ID<=5, K<=0.6, Na<=0.3) [RHS<=0]` | #5431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5360 `Fe <- (Ca<=2, ID<=6, K<=0.6, Si<=0.6) [RHS<=0]` | #5383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5364 `Fe <- (Al<=0.5, Ca<=1, K<=0.6, Si<=0.4) [RHS<=0]` | #5385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5369, #5371 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5382 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5378 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #5374, #5375, #5379 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5438 `Fe <- (Al<=0.2, Type<=0) [RHS<=0]` | #5381 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5405 `Fe <- (K<=0.1, Mg<=0.6, Si<=0.6) [RHS<=0]` | #5423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5447 `Type <- (Ba<=6) [RHS<=6]` | #5442, #5444, #5445, #5446 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5453 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #5448, #5450, #5452, #5455, #5458, #5461 | condizione ridondante × 6 |
| RHS=Type, soglia 5 | #5451 `Type <- (K<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5449, #5457, #5459 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5464 `Type <- (Al<=0.4, Mg<=0.1, Na<=0) [RHS<=4]` | #5469, #5474, #5476 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 4 | #5470 `Type <- (K<=0, Na<=0.1, Si<=0) [RHS<=4]` | #5465, #5480 | condizione ridondante × 2 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5488 `Type <- (Al<=0.6, Mg<=0, Na<=0) [RHS<=2]` | #5498, #5510, #5518, #5521, #5522, #5523, #5533, #5541, #5543, #5548, #5549, #5552 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #5509 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #5490, #5491, #5504, #5527, #5538, #5551 | condizione ridondante × 6 |
| RHS=Type, soglia 2 | #5508 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #5534 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5591 `Type <- (Ca<=2, ID<=3, Na<=0.6) [RHS<=1]` | #5553, #5556, #5558, #5565, #5568, #5571, #5585, #5595 | sbilanciata × 8 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5559 `Type <- (ID<=6, K<=0.6, Na<=0.5) [RHS<=1]` | #5555, #5566, #5592 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #5586 `Type <- (Al<=0.6, ID<=6, Si<=0.4) [RHS<=1]` | #5560, #5570, #5594, #5596 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5579 `Type <- (ID<=1, K<=0.6) [RHS<=1]` | #5562, #5573 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5575 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #5593 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5577 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #5581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5578 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #5582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5599 `Type <- (ID<=1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5603, #5616, #5623, #5633, #5681, #5703, #5747 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5600 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #5604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5601 `Type <- (ID<=2, Mg<=0, Na<=0.6) [RHS<=0]` | #5613, #5629, #5642, #5652, #5655, #5754, #5761 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #5602 `Type <- (ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0]` | #5606, #5619, #5621, #5634, #5678, #5749, #5751 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #5607 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #5620, #5679, #5750 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5611, #5612, #5674, #5702 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5745 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #5614 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5617 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #5748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5627 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5636, #5650, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5637, #5651, #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5630 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5638, #5653, #5759 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5639 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #5664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5697, #5721, #5732 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5647 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.6) [RHS<=0]` | #5648, #5649, #5711, #5712, #5722, #5723 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5657 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #5662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5724 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #5659 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5720 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #5736, #5741, #5742 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5726 `Type <- (Al<=0.6, ID<=2, K<=0) [RHS<=0]` | #5739 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5733 `Type <- (Al<=0.6, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #5734, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5752 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5440 | `Type <- (Al<=0.6) [RHS<=6]` | 948 |
| 5446 | `Type <- (Fe<=6) [RHS<=6]` | 1218 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 66.16%; il minimo è 66.16%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3465 regole riduce il termine quadratico di circa **2.8 volte** ((5763/3465)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1966 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_4/soglia_6/rfd_potate_glass_64_4_soglia_6.csv`
