# Potatura semantica delle RFD — bridges_56_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_56_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1473 |
| RFD rimosse | 357 |
| Riduzione | 19.5% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1473 |
| Cluster con più di una RFD | 72 |
| Cluster da una sola RFD | 1401 |
| RFD con donor set vuoto (non fuse) | 1344 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.54x |

## Lettura del risultato

La riduzione è 19.5% (357 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 72 cluster fusi la copertura reciproca minima è 0.9167, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 983 | `T-OR-D <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=0]` | 4 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1042 | `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | 3 | 4 | 0.0000 | 0.0000 | **rappresentante** |

La regola #983 ha 4 attributi LHS contro 3 di #1042, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #250 `LOCATION <- (LANES<=0.3, LENGTH<=0, REL-L<=0, TYPE<=3) [RHS<=3]` | #247, #255, #258, #261, #262, #265, #266, #267, #280 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #251 `LOCATION <- (ID<=1, LENGTH<=0, RIVER<=3, SPAN<=3) [RHS<=3]` | #248, #249, #253, #257, #259, #263, #268, #270, #271, #272, #274, #277, #278, #279, #284 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 3 | #264 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=3]` | #252, #254, #283 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #269 `LOCATION <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, RIVER<=3) [RHS<=3]` | #282 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #285 `LOCATION <- (ERECTED<=0, LENGTH<=30) [RHS<=3]` | #276 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #287 `LOCATION <- (ID<=1, LENGTH<=0, REL-L<=0, RIVER<=3) [RHS<=2]` | #288, #290, #291, #292, #297, #298, #299, #300, #301, #302, #303, #305, #306, #307, #308, #309, #312, #313, #314, #315, #316, #319, #321, #322, #325, #326, #327, #328, #330, #331, #333, #334, #335, #336 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 2 | #317 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #294, #304, #324 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #339 `LOCATION <- (ERECTED<=0, LENGTH<=30, TYPE<=3) [RHS<=1]` | #338, #341, #343, #344, #345, #348 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #408 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, RIVER<=3) [RHS<=0]` | #367, #393, #494 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #394 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #368, #370, #374, #375, #376, #379, #386, #391, #396, #400, #402, #403, #415, #416, #420, #424, #425, #433, #435, #437, #440, #446, #453, #454, #457, #459, #470, #483, #487, #503, #510 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #380 `PURPOSE <- (ID<=1, LANES<=0.3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | #458, #499 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #445, #469, #493 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #495 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #405, #432, #442 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #443 `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1) [RHS<=0]` | #418 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #447 `PURPOSE <- (ERECTED<=0, LANES<=0.3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #506 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #549 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=20]` | #514, #517, #521, #522, #524, #525, #527, #528, #531, #532, #534, #535, #536, #537, #541, #542, #543, #544, #545, #546, #550, #553, #557, #558, #559, #560, #561, #562, #563, #566, #567, #568, #569 | condizione ridondante × 33 |
| RHS=LENGTH, soglia 0 | #601 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, ID<=1, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #577, #585, #587, #588, #591, #592, #593, #604, #608, #609, #612, #613, #615, #616, #622, #626, #630 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #584 `LENGTH <- (CLEAR-G<=3, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=3, TYPE<=3) [RHS<=0]` | #582, #590 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #755, #783, #806, #837, #841, #842, #845, #858, #876 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #902 `CLEAR-G <- (ERECTED<=0, LENGTH<=30) [RHS<=0]` | #769, #847 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #803 `CLEAR-G <- (LENGTH<=10, MATERIAL<=3, PURPOSE<=3, RIVER<=1) [RHS<=0]` | #815, #817, #818, #874 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #853 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #875 `CLEAR-G <- (LENGTH<=30, MATERIAL<=3, PURPOSE<=3, RIVER<=1, SPAN<=3) [RHS<=0]` | #888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1058 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=2, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #904, #925 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #906 `T-OR-D <- (LANES<=0.3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #905, #911, #918, #933, #940, #947, #948, #989, #1005 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #907 `T-OR-D <- (CLEAR-G<=3, ID<=1, LENGTH<=10) [RHS<=0]` | #946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1047 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=3) [RHS<=0]` | #913, #923, #936, #956, #963, #986, #998, #1026, #1059 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #914 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=3) [RHS<=0]` | #988, #1054 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #915 `T-OR-D <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #954, #1017, #1027, #1034 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #916 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #982 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #917 `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1002, #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #920 `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | #964 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #921, #922, #944, #945, #969, #992, #1006, #1052 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #1008 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=3) [RHS<=0]` | #924, #950, #999, #1010, #1011, #1013 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #961 `T-OR-D <- (CLEAR-G<=3, ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #927, #951, #1032, #1036, #1037 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #967 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #928, #942, #943, #993, #994, #995, #1044, #1045 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #931 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #952, #962, #1003, #1063 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #974 `T-OR-D <- (ERECTED<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #935, #955, #968 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #960 `T-OR-D <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #970 `T-OR-D <- (ERECTED<=3, REL-L<=0, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #971, #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1039 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #972, #996 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1060 `T-OR-D <- (LENGTH<=10, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #976, #984, #990, #1053 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #977 `T-OR-D <- (ERECTED<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1030 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #983, #991, #1001, #1049, #1050 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #1015 `T-OR-D <- (LENGTH<=0, TYPE<=3) [RHS<=0]` | #985 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #987 `T-OR-D <- (LENGTH<=30, LOCATION<=0) [RHS<=0]` | #1033, #1043 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #997 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #1040 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1031 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=3, SPAN<=3) [RHS<=0]` | #1038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1081 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1092 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1087 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, SPAN<=3) [RHS<=3]` | #1088, #1094, #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1125, #1147, #1200, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1124 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #1154 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1296 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #1277, #1309, #1310 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #1319 `SPAN <- (ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=2, PURPOSE<=3, T-OR-D<=3) [RHS<=0]` | #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1346 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1415 `REL-L <- (ERECTED<=2, LENGTH<=30) [RHS<=2]` | #1351, #1362, #1398, #1406, #1413, #1414 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #1352 `REL-L <- (ID<=2, LENGTH<=20, MATERIAL<=2, SPAN<=3) [RHS<=2]` | #1377, #1390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1353 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | #1363, #1368, #1372, #1375, #1386, #1387 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1366 `REL-L <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1365, #1367, #1371, #1385 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1376 `REL-L <- (LENGTH<=30, MATERIAL<=3, TYPE<=3) [RHS<=2]` | #1370, #1389 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1380 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1396, #1397, #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1417, #1434, #1453, #1464, #1469, #1478 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #1490 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=3) [RHS<=1]` | #1429, #1445, #1493 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #1449 `REL-L <- (LENGTH<=20, PURPOSE<=3, RIVER<=1, TYPE<=3) [RHS<=1]` | #1432, #1442, #1473, #1480 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1447 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=1]` | #1455 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1486 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.3, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=1]` | #1466 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1510 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1505, #1532, #1549, #1550, #1559, #1576, #1582, #1588, #1596, #1642, #1643 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #1688 `TYPE <- (ERECTED<=0, ID<=1, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #1651, #1652, #1654, #1664, #1674, #1707, #1709, #1710, #1713, #1722, #1725, #1744, #1750, #1756, #1766, #1785, #1799, #1802, #1825 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 8 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 31 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 32 |

Copertura: Cov(A→B) = 70.00%, Cov(B→A) = 46.67%; il minimo è 46.67%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1473 regole riduce il termine quadratico di circa **1.5 volte** ((1830/1473)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1344 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_2/soglia_3/rfd_potate_bridges_56_2_soglia_3.csv`
