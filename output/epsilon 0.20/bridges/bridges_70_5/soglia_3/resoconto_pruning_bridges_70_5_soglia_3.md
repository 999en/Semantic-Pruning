# Potatura semantica delle RFD — bridges_70_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_70_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1577 |
| RFD rimosse | 253 |
| Riduzione | 13.8% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1577 |
| Cluster con più di una RFD | 73 |
| Cluster da una sola RFD | 1504 |
| RFD con donor set vuoto (non fuse) | 1470 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.35x |

## Lettura del risultato

La riduzione è 13.8% (253 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 73 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 5 regole; rappresentante scelta: #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1363 | `REL-L <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | 4 | 7 | 0.2500 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 1411 | `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | 2 | 8 | 0.2361 | 0.0000 | **rappresentante** |

La regola #1363 ha 4 attributi LHS contro 2 di #1411, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #259 `LOCATION <- (LENGTH<=0, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=3]` | #261, #267, #279 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #396 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #375, #386, #414, #415, #420, #428, #459, #470 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #400 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2) [RHS<=0]` | #376, #403, #510 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #380 `PURPOSE <- (ID<=1, LANES<=0.3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | #458, #499 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390, #456, #484, #496 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #494 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=10, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #393 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #461 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | #397, #506 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #405 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #495 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #412, #432 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #443 `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1) [RHS<=0]` | #418 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #508 `PURPOSE <- (ERECTED<=0, LENGTH<=30) [RHS<=0]` | #498, #500 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #750 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #632, #634, #642, #651, #672, #716, #740 | condizione ridondante × 7 |
| RHS=LANES, soglia 0 | #703 `LANES <- (CLEAR-G<=3, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #635, #665, #684, #692, #720 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #679 `LANES <- (LENGTH<=30, LOCATION<=1, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #636, #647, #686 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #637 `LANES <- (LENGTH<=30, LOCATION<=3, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #644 `LANES <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #648, #660, #671, #689, #702, #717, #742 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #725 `LANES <- (ID<=1, LENGTH<=0, TYPE<=3) [RHS<=0]` | #652, #653, #658, #664 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #659 `LANES <- (ID<=1, LENGTH<=30, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #693, #709, #710, #714, #721, #733 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #687 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #741, #748 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #745 `LANES <- (LENGTH<=30, LOCATION<=0, PURPOSE<=3) [RHS<=0]` | #688, #746 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #743 `LANES <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #704 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #712 `LANES <- (LENGTH<=30, LOCATION<=1, PURPOSE<=3, REL-L<=1, SPAN<=3) [RHS<=0]` | #738 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #755, #818, #841, #842 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #754, #783, #803, #806, #815, #837, #845, #853, #874, #875, #876, #888 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #758 `CLEAR-G <- (LOCATION<=0, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #873 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #794 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, TYPE<=3) [RHS<=0]` | #802, #840, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #810 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #817 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=3) [RHS<=0]` | #858, #886 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #884 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1069 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3, PURPOSE<=3) [RHS<=3]` | #1075, #1093 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #1071 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=30) [RHS<=3]` | #1073, #1103 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #1088 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=3) [RHS<=3]` | #1072 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1081 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1090, #1092 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #1094 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, REL-L<=0) [RHS<=3]` | #1101 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1153 `MATERIAL <- (ERECTED<=2, LOCATION<=3, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1106, #1143 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1135, #1162, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1216 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #1109, #1116, #1121, #1129, #1133, #1150, #1175, #1178, #1181, #1210, #1212, #1218, #1224 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #1110 `MATERIAL <- (ID<=1, LANES<=0.3, LENGTH<=20, RIVER<=3, SPAN<=3) [RHS<=0]` | #1137, #1155, #1183, #1191, #1207, #1220 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #1117 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #1142, #1152, #1170, #1199, #1225, #1229 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1230 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #1128, #1132, #1173, #1203 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #1131 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=20, PURPOSE<=3) [RHS<=0]` | #1140, #1156, #1180, #1202, #1213, #1223 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1151 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1214 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1174 `MATERIAL <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=3) [RHS<=0]` | #1187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1227 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1179, #1192 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1185 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, REL-L<=1, SPAN<=3) [RHS<=0]` | #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1296 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #1232, #1240, #1241, #1243, #1267, #1277, #1282, #1288, #1297, #1305, #1309 | condizione ridondante × 11 |
| RHS=SPAN, soglia 0 | #1235 `SPAN <- (ERECTED<=2, LANES<=0.3, LENGTH<=30) [RHS<=0]` | #1301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1256 `SPAN <- (ERECTED<=2, LANES<=0.3, LOCATION<=2, MATERIAL<=2, REL-L<=3) [RHS<=0]` | #1245, #1257, #1273, #1274, #1291, #1292, #1324, #1326, #1338, #1340 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #1266 `SPAN <- (CLEAR-G<=3, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1276, #1322 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #1342 `SPAN <- (ERECTED<=2, LENGTH<=10) [RHS<=0]` | #1271, #1284, #1289, #1343 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1332 `SPAN <- (ID<=1, LANES<=0.3, LOCATION<=0, TYPE<=3) [RHS<=0]` | #1304, #1335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1346 `REL-L <- (LENGTH<=10, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1359, #1373, #1376, #1389, #1405 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1347 `REL-L <- (CLEAR-G<=3, LENGTH<=10, RIVER<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1348 `REL-L <- (ERECTED<=3, ID<=1, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1395 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=3) [RHS<=2]` | #1352, #1390 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1363, #1368, #1372 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #1354 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1365 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1366 `REL-L <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1367, #1377, #1386 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1381 `REL-L <- (ERECTED<=3, LOCATION<=1) [RHS<=2]` | #1369, #1380, #1397, #1407 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #1403 `REL-L <- (ERECTED<=3, LOCATION<=3, SPAN<=3) [RHS<=2]` | #1392 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1417, #1434, #1453, #1464, #1469, #1478 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #1420 `REL-L <- (ERECTED<=3, LANES<=0.3, LOCATION<=1) [RHS<=1]` | #1438, #1447, #1460, #1462, #1471, #1475, #1483, #1502 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1423 `REL-L <- (LENGTH<=20, LOCATION<=3, TYPE<=3) [RHS<=1]` | #1429, #1445, #1490, #1491, #1493, #1494 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1734 `TYPE <- (LANES<=0.3, LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=0]` | #1657, #1676, #1685, #1729, #1730, #1736, #1752, #1761, #1779, #1827 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1658 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #1731, #1757, #1789 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1669 `TYPE <- (LANES<=0.3, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1663, #1677, #1679, #1701, #1705, #1733, #1737, #1748, #1762, #1770, #1790 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #1806 `TYPE <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=0, RIVER<=1) [RHS<=0]` | #1672, #1809 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #1807 `TYPE <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, REL-L<=0, RIVER<=3) [RHS<=0]` | #1673 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1699 `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=0]` | #1681, #1760, #1805, #1824 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1742 `TYPE <- (CLEAR-G<=3, ID<=1, LENGTH<=20, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1765 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1769 `TYPE <- (LANES<=0.3, LENGTH<=20, REL-L<=0, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #1810 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 15 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 15 |

Copertura: Cov(A→B) = 80.00%, Cov(B→A) = 53.33%; il minimo è 53.33%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1577 regole riduce il termine quadratico di circa **1.3 volte** ((1830/1577)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1470 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_5/soglia_3/rfd_potate_bridges_70_5_soglia_3.csv`
