# Potatura semantica delle RFD — bridges_56_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_56_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1521 |
| RFD rimosse | 309 |
| Riduzione | 16.9% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1521 |
| Cluster con più di una RFD | 65 |
| Cluster da una sola RFD | 1456 |
| RFD con donor set vuoto (non fuse) | 1394 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.45x |

## Lettura del risultato

La riduzione è 16.9% (309 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 65 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 2 regole; rappresentante scelta: #920 `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 920 | `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | 3 | 6 | 0.0000 | 0.0000 | **rappresentante** |
| 964 | `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, REL-L<=1) [RHS<=0]` | 4 | 6 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #964 ha 4 attributi LHS contro 3 di #920, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=0. Cluster di 13 regole; rappresentante scelta: #1751 `TYPE <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1733 | `TYPE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | 4 | 4 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.0000) |
| 1751 | `TYPE <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | 4 | 3 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1751 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1733 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #277 `LOCATION <- (CLEAR-G<=3, ID<=1, LANES<=0.3, LENGTH<=20, PURPOSE<=3) [RHS<=3]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #291 `LOCATION <- (CLEAR-G<=3, ID<=1, LENGTH<=0, PURPOSE<=3, REL-L<=0) [RHS<=2]` | #301, #313, #328, #336 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #372 `PURPOSE <- (ID<=1, LANES<=0.3, LENGTH<=10, MATERIAL<=3, RIVER<=3) [RHS<=0]` | #439, #467, #479, #492 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #417 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #377, #380, #395, #405, #458, #462, #472, #476, #480, #499, #502 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #412, #432, #442, #495 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #390 `PURPOSE <- (LANES<=0.3, LOCATION<=0, MATERIAL<=3) [RHS<=0]` | #388, #408, #463, #474 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #443 `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1) [RHS<=0]` | #393, #418, #461, #471, #473, #494, #497, #498 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #397 `PURPOSE <- (CLEAR-G<=3, ERECTED<=0, LANES<=0.3, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | #501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #510 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #455 `PURPOSE <- (LANES<=0.3, LENGTH<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #404, #478 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #413 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #445 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, TYPE<=3) [RHS<=0]` | #469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #584 `LENGTH <- (CLEAR-G<=3, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=3, TYPE<=3) [RHS<=0]` | #582, #590 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #682 `LANES <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #633, #635, #638, #639, #640, #641, #643, #645, #646, #649, #650, #654, #655, #656, #657, #661, #662, #663, #665, #666, #667, #670, #673, #674, #675, #676, #677, #678, #680, #681, #684, #685, #690, #691, #692, #694, #695, #696, #697, #698, #699, #700, #701, #703, #715, #718, #722, #723, #724, #726, #727, #728, #730, #731, #732, #734, #735, #736, #737, #739, #744, #747, #751 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #754, #755, #815, #817, #818, #858, #886 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #758 `CLEAR-G <- (LOCATION<=0, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #770 `CLEAR-G <- (LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=0]` | #771, #787, #788, #839 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #794 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, TYPE<=3) [RHS<=0]` | #802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #800 `CLEAR-G <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #821, #823, #873, #883, #897 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #841, #842, #853, #876 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #904 `T-OR-D <- (CLEAR-G<=3, ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #979 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=3) [RHS<=0]` | #906, #923, #933, #940, #949, #954, #975, #986, #988, #1016, #1027, #1034 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #953 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #907, #914, #946, #1000 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #965, #1002, #1035 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #916 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #982 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #920 `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | #964 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #977 `T-OR-D <- (ERECTED<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #930 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #931 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #937, #942, #950, #952, #978, #994, #995, #1022, #1028, #1044 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #958 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #972, #996, #1039, #1058 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #1060 `T-OR-D <- (LENGTH<=10, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #976, #984, #990, #1053 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #1030 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1007 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1008 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=3) [RHS<=0]` | #1010, #1037, #1038 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1014 `T-OR-D <- (ID<=1, LENGTH<=30, MATERIAL<=3, RIVER<=3) [RHS<=0]` | #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1059 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1017 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1036 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=1) [RHS<=0]` | #1063 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1079 `MATERIAL <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=3]` | #1093 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1095 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #1086, #1089 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1121 `MATERIAL <- (LENGTH<=20, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1116, #1136, #1140, #1156, #1175, #1177, #1191, #1193, #1202, #1223, #1224 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1165 `MATERIAL <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #1122, #1138, #1168, #1198, #1231 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1216 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #1129, #1130, #1150, #1161, #1173, #1176, #1181, #1190, #1215, #1218, #1228 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #1230 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #1132, #1174, #1229 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1151 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1201, #1214 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1162 `MATERIAL <- (ERECTED<=0, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1164 `MATERIAL <- (LENGTH<=30, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1172, #1199 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1227 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1180 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1184 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=20, REL-L<=3, SPAN<=3) [RHS<=0]` | #1185, #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=SPAN, soglia 0 | #1240 `SPAN <- (ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #1256, #1257, #1269, #1309, #1310 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383, #1384 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1346 `REL-L <- (LENGTH<=10, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1352, #1365, #1370, #1375, #1387, #1390, #1395, #1405 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1363, #1368 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1382 `REL-L <- (ERECTED<=0, LOCATION<=3) [RHS<=2]` | #1369 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1392 `REL-L <- (ERECTED<=3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1404 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1401 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1447 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=1]` | #1499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1814 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1653, #1657, #1661, #1665, #1675, #1678, #1694, #1695, #1696, #1700, #1715, #1730, #1732, #1749, #1768, #1771, #1775, #1777, #1779, #1788, #1789, #1794, #1803, #1804, #1811, #1813, #1821, #1822 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1658 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #1670, #1731, #1778, #1826 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1667 `TYPE <- (LENGTH<=30, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1668, #1669, #1676, #1687, #1701, #1704, #1734, #1735, #1747, #1752, #1761, #1792 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1751 `TYPE <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #1672, #1673, #1677, #1681, #1699, #1705, #1733, #1762, #1769, #1805, #1809, #1810 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=TYPE, soglia 0 | #1776 `TYPE <- (ID<=1, LENGTH<=30, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #1757, #1780, #1793, #1827 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #1770 `TYPE <- (LANES<=0.3, LENGTH<=0, REL-L<=0, RIVER<=3) [RHS<=0]` | #1815, #1823 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1806 `TYPE <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=0, RIVER<=1) [RHS<=0]` | #1807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 26 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 37 |

Copertura: Cov(A→B) = 83.33%, Cov(B→A) = 57.14%; il minimo è 57.14%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1521 regole riduce il termine quadratico di circa **1.4 volte** ((1830/1521)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1394 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_4/soglia_3/rfd_potate_bridges_56_4_soglia_3.csv`
