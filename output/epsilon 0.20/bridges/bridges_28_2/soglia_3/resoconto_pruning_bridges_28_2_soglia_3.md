# Potatura semantica delle RFD — bridges_28_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_28_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1633 |
| RFD rimosse | 197 |
| Riduzione | 10.8% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1633 |
| Cluster con più di una RFD | 52 |
| Cluster da una sola RFD | 1581 |
| RFD con donor set vuoto (non fuse) | 1542 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.26x |

## Lettura del risultato

La riduzione è 10.8% (197 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 52 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #1413 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1351 | `REL-L <- (ERECTED<=3, MATERIAL<=3, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | 5 | 5 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1407 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3) [RHS<=2]` | 4 | 4 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |
| 1413 | `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | 4 | 5 | 0.2000 | 0.0000 | **rappresentante** |

La regola #1351 ha 5 attributi LHS contro 4 di #1413, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #1413 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1407 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3) [RHS<=2]` | 4 | 4 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |
| 1413 | `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | 4 | 5 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1413 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1407 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #405 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #432, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #408 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, RIVER<=3) [RHS<=0]` | #494, #498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #413, #484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #417 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #456 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #904 `T-OR-D <- (CLEAR-G<=3, ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #906 `T-OR-D <- (LANES<=0.3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #905, #933, #940, #948, #989, #1005 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #953 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #907, #946, #972, #1004, #1039 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #908 `T-OR-D <- (LENGTH<=0, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #957 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #1048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #911, #922, #945, #983, #984, #1052 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #1062 `T-OR-D <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #912, #939, #981 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #913, #976, #990, #1050, #1053, #1060 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #914 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=3) [RHS<=0]` | #938, #958, #959, #968, #996, #1016, #1029, #1041, #1054 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #915 `T-OR-D <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #923, #936, #954, #956, #963, #986, #998, #1001, #1017, #1026, #1027, #1034, #1047, #1059 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #917 `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1002, #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #921 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=2, SPAN<=3) [RHS<=0]` | #918, #944, #969 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #920 `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | #964 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #925 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=1, RIVER<=3) [RHS<=0]` | #982 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #977 `T-OR-D <- (ERECTED<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #930, #1007, #1030, #1046 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #947 `T-OR-D <- (LENGTH<=30, LOCATION<=2, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #1006 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1010 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #950, #951, #962, #1036, #1037 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #979 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=3) [RHS<=0]` | #975 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #987 `T-OR-D <- (LENGTH<=30, LOCATION<=0) [RHS<=0]` | #985, #1033, #1043 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #988 `T-OR-D <- (ID<=1, LANES<=0.3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #1000, #1014, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #991 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=2, PURPOSE<=3) [RHS<=0]` | #1049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1081 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1084, #1086, #1089, #1090, #1091, #1092 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #1087 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, SPAN<=3) [RHS<=3]` | #1088, #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1124 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #1105, #1106, #1113, #1120, #1127, #1139, #1143, #1145, #1152, #1153, #1154, #1160, #1162, #1196, #1197, #1206, #1217 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1125, #1147, #1200, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1151 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1129, #1214 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1321 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #1237, #1239, #1275, #1279, #1286, #1290 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #1364 `REL-L <- (LANES<=0.3, LOCATION<=0, MATERIAL<=3) [RHS<=2]` | #1344 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1404 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1348, #1401 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1413 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | #1351, #1407 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #1386 `REL-L <- (LANES<=0.3, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #1352, #1367, #1370 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1393 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=3) [RHS<=2]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1397 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=2]` | #1400 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1421 `REL-L <- (ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=1]` | #1417, #1418, #1434, #1435, #1447, #1452, #1453, #1454, #1456, #1463, #1464, #1465, #1469, #1476, #1477, #1478, #1483, #1497 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #1470 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.3, LOCATION<=3, T-OR-D<=3) [RHS<=1]` | #1422, #1458, #1467, #1471 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1459 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.3, LOCATION<=3, SPAN<=3) [RHS<=1]` | #1424, #1444, #1460, #1461, #1500 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1430 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=3, T-OR-D<=3) [RHS<=1]` | #1448, #1481 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1455 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.3, RIVER<=3, SPAN<=3, T-OR-D<=3) [RHS<=1]` | #1486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1506 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #1625 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1542 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #1518, #1534, #1535, #1539, #1546, #1547, #1555, #1571, #1590, #1603, #1614, #1617, #1618, #1627, #1633, #1641 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #1523 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.3, LOCATION<=2, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #1524, #1541 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611, #1612 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1605 `REL-L <- (LANES<=0.3, LOCATION<=0, MATERIAL<=2, T-OR-D<=3) [RHS<=0]` | #1560, #1572, #1626 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1651 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=3, RIVER<=1, T-OR-D<=3) [RHS<=0]` | #1652, #1654, #1713, #1756, #1825 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1823 `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, REL-L<=1, RIVER<=3) [RHS<=0]` | #1672, #1673, #1749 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 36 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 29 |

Copertura: Cov(A→B) = 52.78%, Cov(B→A) = 67.86%; il minimo è 52.78%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1633 regole riduce il termine quadratico di circa **1.3 volte** ((1830/1633)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1542 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_2/soglia_3/rfd_potate_bridges_28_2_soglia_3.csv`
