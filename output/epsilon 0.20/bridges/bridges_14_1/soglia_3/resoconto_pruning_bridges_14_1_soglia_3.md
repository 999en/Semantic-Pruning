# Potatura semantica delle RFD — bridges_14_1, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_14_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1704 |
| RFD rimosse | 126 |
| Riduzione | 6.9% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1704 |
| Cluster con più di una RFD | 35 |
| Cluster da una sola RFD | 1669 |
| RFD con donor set vuoto (non fuse) | 1648 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.15x |

## Lettura del risultato

La riduzione è 6.9% (126 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 35 cluster fusi la copertura reciproca minima è 0.8333, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 4 regole; rappresentante scelta: #1353 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1353 | `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | 3 | 4 | 0.0000 | 0.0000 | **rappresentante** |
| 1372 | `REL-L <- (CLEAR-G<=3, ID<=2, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | 4 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1386 | `REL-L <- (LANES<=0.3, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | 3 | 1 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #1372 ha 4 attributi LHS contro 3 di #1353, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LENGTH, soglia 30 | #512 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=3, PURPOSE<=3, SPAN<=3) [RHS<=30]` | #511 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #903 `CLEAR-G <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #753, #768, #772, #781, #784, #785, #790, #792, #795, #798, #805, #808, #816, #820, #836, #846, #848, #856, #862, #867, #868, #869, #871, #880, #894, #895 | condizione ridondante × 26 |
| RHS=CLEAR-G, soglia 0 | #794 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, TYPE<=3) [RHS<=0]` | #764, #802, #840, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #882 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #926 `T-OR-D <- (ID<=1, LANES<=0.3, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #930, #949, #997, #1018, #1019, #1040, #1051 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #1074 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=3]` | #1066, #1082, #1083, #1098 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1070 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30) [RHS<=3]` | #1101 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1089 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=3]` | #1086 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1135, #1162, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1109 `MATERIAL <- (ID<=1, LENGTH<=30, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #1131, #1173, #1192 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1121 `MATERIAL <- (LENGTH<=20, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1116, #1140, #1156, #1201 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1151 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1185, #1208, #1214 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1227 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1180, #1224 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1236 `SPAN <- (ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=3) [RHS<=0]` | #1335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1319 `SPAN <- (ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=2, PURPOSE<=3, T-OR-D<=3) [RHS<=0]` | #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1381 `REL-L <- (ERECTED<=3, LOCATION<=1) [RHS<=2]` | #1348, #1351, #1369, #1391, #1393, #1401, #1404, #1413, #1414 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1353 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | #1367, #1372, #1386 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1354 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1368 `REL-L <- (LENGTH<=20, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | #1363, #1375 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1365 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1370, #1385 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1366 `REL-L <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1371 `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1382 `REL-L <- (ERECTED<=0, LOCATION<=3) [RHS<=2]` | #1403 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1412 `REL-L <- (ERECTED<=3, SPAN<=3, TYPE<=3) [RHS<=2]` | #1392, #1407 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1485 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #1417, #1418, #1430, #1435, #1438, #1452, #1453, #1454, #1462, #1465, #1469, #1475, #1476, #1477, #1481, #1483 | condizione ridondante × 16 |
| RHS=REL-L, soglia 1 | #1473 `REL-L <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=1]` | #1432 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1456 `REL-L <- (CLEAR-G<=3, ERECTED<=0, RIVER<=1, TYPE<=3) [RHS<=1]` | #1447, #1499 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1607 `REL-L <- (ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #1506, #1518, #1535, #1539, #1542, #1555, #1571, #1573, #1603, #1604, #1614, #1617, #1618, #1641 | condizione ridondante × 14 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611, #1612 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1627 `REL-L <- (ERECTED<=0, LANES<=0.3, LOCATION<=2, MATERIAL<=3) [RHS<=0]` | #1547 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1622 `REL-L <- (CLEAR-G<=3, ID<=1, LENGTH<=30, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #1642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 20 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 21 |

Copertura: Cov(A→B) = 68.42%, Cov(B→A) = 61.90%; il minimo è 61.90%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1704 regole riduce il termine quadratico di circa **1.2 volte** ((1830/1704)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1648 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_1/soglia_3/rfd_potate_bridges_14_1_soglia_3.csv`
