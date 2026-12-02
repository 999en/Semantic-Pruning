# Potatura semantica delle RFD — bridges_42_3, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_42_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1398 |
| RFD rimosse | 432 |
| Riduzione | 23.6% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1398 |
| Cluster con più di una RFD | 98 |
| Cluster da una sola RFD | 1300 |
| RFD con donor set vuoto (non fuse) | 1233 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.71x |

## Lettura del risultato

La riduzione è 23.6% (432 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 98 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #771 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 771 | `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | 3 | 5 | 0.0000 | 0.0000 | **rappresentante** |
| 788 | `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | 3 | 5 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 839 | `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3, REL-L<=1) [RHS<=0]` | 4 | 5 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #839 ha 4 attributi LHS contro 3 di #771, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #383 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #368, #371, #391, #394, #396, #398, #399, #415, #420, #427, #430, #433, #434, #435, #436, #437, #440, #446, #451, #457, #470, #483, #485, #487, #488, #491, #504, #505 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390, #412, #417, #432 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #750 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #632, #634 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #722 `LANES <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=3, TYPE<=3) [RHS<=0]` | #633, #638, #640, #643, #645, #646, #649, #650, #654, #655, #657, #663, #666, #670, #673, #674, #675, #676, #678, #681, #691, #694, #695, #698, #700, #715, #723, #724, #726, #727, #730, #731, #732, #734, #735, #736, #737, #739, #747, #751 | condizione ridondante × 40 |
| RHS=LANES, soglia 0 | #656 `LANES <- (CLEAR-G<=3, ERECTED<=3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #635, #641, #662, #667, #680, #690, #692, #696, #718, #744 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #746 `LANES <- (LENGTH<=0, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #636, #647, #665, #686, #703, #733 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #637 `LANES <- (LENGTH<=30, LOCATION<=3, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #743 `LANES <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #652, #653, #659, #693, #704, #709, #710, #712, #714, #721 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #677 `LANES <- (CLEAR-G<=3, ERECTED<=0, ID<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=0]` | #661, #685, #697 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #745 `LANES <- (LENGTH<=30, LOCATION<=0, PURPOSE<=3) [RHS<=0]` | #679, #688 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #687 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #741, #748 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #752, #765, #772, #779, #782, #789, #803, #806, #808, #813, #815, #817, #818, #824, #829, #832, #834, #841, #842, #844, #845, #849, #852, #853, #857, #860, #864, #876, #878, #885, #888, #901 | condizione ridondante × 32 |
| RHS=CLEAR-G, soglia 0 | #756 `CLEAR-G <- (ID<=1, LENGTH<=30, LOCATION<=3, REL-L<=0) [RHS<=0]` | #833, #854, #856, #863 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #869 `CLEAR-G <- (ID<=1, LENGTH<=0, MATERIAL<=3) [RHS<=0]` | #757, #761, #793, #887, #892, #900 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #830 `CLEAR-G <- (LENGTH<=0, LOCATION<=0) [RHS<=0]` | #758, #898 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #769 `CLEAR-G <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #760, #768, #773, #781, #784, #792, #801, #809, #859, #866, #867, #877, #896 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #764 `CLEAR-G <- (ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=3, REL-L<=1) [RHS<=0]` | #786, #821, #843, #883, #897 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #766 `CLEAR-G <- (LENGTH<=30, LOCATION<=2, TYPE<=3) [RHS<=0]` | #811, #848 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #770 `CLEAR-G <- (LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=0]` | #787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #771 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #788, #839, #893 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #794 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, TYPE<=3) [RHS<=0]` | #802, #822 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #827 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, RIVER<=3) [RHS<=0]` | #804, #814 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #810 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #828 `CLEAR-G <- (LANES<=0.3, LENGTH<=0, LOCATION<=1, REL-L<=3) [RHS<=0]` | #879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #840 `CLEAR-G <- (ID<=1, LANES<=0.3, LOCATION<=1, REL-L<=0) [RHS<=0]` | #899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #855 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #882 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, MATERIAL<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #904 `T-OR-D <- (CLEAR-G<=3, ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #921, #922, #947, #948, #987, #1052, #1057 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #916 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #982 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #920 `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | #963, #1026 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #949 `T-OR-D <- (ID<=1, LANES<=0.3, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #929, #1051 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #930 `T-OR-D <- (ERECTED<=3, LANES<=0.3, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1007 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #931 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #937, #943, #951, #993, #1022, #1028, #1045, #1063 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959, #972, #996, #1004, #1039, #1058 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #970 `T-OR-D <- (ERECTED<=3, REL-L<=0, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #971, #1018, #1019, #1025 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #977 `T-OR-D <- (ERECTED<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1030, #1046 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1015 `T-OR-D <- (LENGTH<=0, TYPE<=3) [RHS<=0]` | #986, #1017, #1059 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #1049, #1050 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #1074 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=3]` | #1066, #1082, #1083, #1091, #1098 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1070 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30) [RHS<=3]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1104 `MATERIAL <- (ERECTED<=3, LENGTH<=30) [RHS<=3]` | #1071 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1077 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3) [RHS<=3]` | #1093 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1113 `MATERIAL <- (CLEAR-G<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #1157, #1159, #1217 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1230 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #1128, #1132, #1133, #1142, #1174, #1185, #1187, #1192, #1193, #1203, #1224 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #1227 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1173, #1184 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1324 `SPAN <- (ERECTED<=2, LANES<=0.3, LOCATION<=2, MATERIAL<=2, T-OR-D<=3) [RHS<=0]` | #1245, #1253 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1319 `SPAN <- (ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=2, PURPOSE<=3, T-OR-D<=3) [RHS<=0]` | #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1351 `REL-L <- (ERECTED<=3, MATERIAL<=3, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | #1401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1352 `REL-L <- (ID<=2, LENGTH<=20, MATERIAL<=2, SPAN<=3) [RHS<=2]` | #1390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1353 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | #1368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1354 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1358, #1402 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1362 `REL-L <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=2]` | #1398, #1399, #1406 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #1363 `REL-L <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | #1372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1365 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1366 `REL-L <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1377 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1369 `REL-L <- (ERECTED<=3, LOCATION<=3, T-OR-D<=3) [RHS<=2]` | #1403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1370 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1379 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #1374 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1375 `REL-L <- (LENGTH<=30, MATERIAL<=3, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | #1385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1380 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1382 `REL-L <- (ERECTED<=0, LOCATION<=3) [RHS<=2]` | #1414 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1389 `REL-L <- (LENGTH<=30, RIVER<=3, TYPE<=3) [RHS<=2]` | #1409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1415 `REL-L <- (ERECTED<=2, LENGTH<=30) [RHS<=2]` | #1394 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1404 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1417 `REL-L <- (CLEAR-G<=3, ERECTED<=0, ID<=2, TYPE<=3) [RHS<=1]` | #1434, #1478 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #1485 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #1418, #1421, #1435, #1448, #1452, #1456, #1463, #1464, #1465, #1469, #1476, #1481, #1497 | condizione ridondante × 13 |
| RHS=REL-L, soglia 1 | #1420 `REL-L <- (ERECTED<=3, LANES<=0.3, LOCATION<=1) [RHS<=1]` | #1475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1459 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.3, LOCATION<=3, SPAN<=3) [RHS<=1]` | #1422, #1424, #1444, #1458, #1461, #1500 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #1423 `REL-L <- (LENGTH<=20, LOCATION<=3, TYPE<=3) [RHS<=1]` | #1433, #1450, #1491, #1494 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1498 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #1425, #1443 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1490 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=3) [RHS<=1]` | #1429, #1445, #1493 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #1431 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=3) [RHS<=1]` | #1472, #1496 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1449 `REL-L <- (LENGTH<=20, PURPOSE<=3, RIVER<=1, TYPE<=3) [RHS<=1]` | #1432, #1442, #1473, #1480 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1438 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=1]` | #1447, #1466, #1483, #1499 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1462 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=1, TYPE<=3) [RHS<=1]` | #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1470 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.3, LOCATION<=3, T-OR-D<=3) [RHS<=1]` | #1467, #1486 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1510 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1505, #1532, #1549, #1550, #1559, #1576, #1582, #1588, #1596, #1642, #1643 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #1508 `REL-L <- (ID<=2, LANES<=0.3, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #1551, #1560, #1626 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1635 `REL-L <- (ERECTED<=2, LENGTH<=30, LOCATION<=2) [RHS<=0]` | #1511, #1519, #1529, #1561, #1567, #1573, #1574, #1575, #1578, #1589, #1591, #1595, #1604, #1610, #1628, #1638, #1647, #1650 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1516 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.3, LOCATION<=2, PURPOSE<=3, T-OR-D<=3) [RHS<=0]` | #1524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1540 `REL-L <- (ERECTED<=1, LENGTH<=30, TYPE<=3) [RHS<=0]` | #1518, #1534, #1542, #1547, #1564, #1571, #1590, #1607, #1627, #1630, #1633, #1641 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1527 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #1545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1814 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1657, #1665, #1694, #1695, #1730, #1761 | condizione ridondante × 6 |
| RHS=TYPE, soglia 0 | #1658 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #1670, #1673, #1731, #1762 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #1736 `TYPE <- (LENGTH<=30, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1660, #1676, #1691, #1723, #1765 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #1733 `TYPE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #1663, #1672, #1677, #1679, #1681, #1699, #1705, #1737, #1760, #1769, #1805, #1806, #1807, #1809, #1810, #1824 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1667 `TYPE <- (LENGTH<=30, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1668, #1687, #1704, #1747, #1815 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1669 `TYPE <- (LANES<=0.3, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1701, #1748, #1770, #1823 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1821 `TYPE <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #1680, #1690, #1692, #1697, #1720, #1724, #1742, #1753, #1754, #1758, #1774, #1776, #1791, #1803, #1808 | condizione ridondante × 15 |
| RHS=TYPE, soglia 0 | #1751 `TYPE <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #1684 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1734 `TYPE <- (LANES<=0.3, LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=0]` | #1685, #1735, #1738, #1752, #1801 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1778 `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=10, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1728 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1768 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1739, #1775, #1780, #1798, #1804 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #1757 `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 43 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 58 |

Copertura: Cov(A→B) = 71.43%, Cov(B→A) = 51.72%; il minimo è 51.72%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1398 regole riduce il termine quadratico di circa **1.7 volte** ((1830/1398)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1233 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_3/soglia_3/rfd_potate_bridges_42_3_soglia_3.csv`
