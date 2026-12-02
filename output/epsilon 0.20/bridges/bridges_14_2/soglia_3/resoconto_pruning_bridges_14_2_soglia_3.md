# Potatura semantica delle RFD — bridges_14_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_14_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1748 |
| RFD rimosse | 82 |
| Riduzione | 4.5% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1748 |
| Cluster con più di una RFD | 21 |
| Cluster da una sola RFD | 1727 |
| RFD con donor set vuoto (non fuse) | 1701 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.10x |

## Lettura del risultato

La riduzione è 4.5% (82 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 21 cluster fusi la copertura reciproca minima è 1.0000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=1. Cluster di 10 regole; rappresentante scelta: #1475 `REL-L <- (ERECTED<=3, LOCATION<=1, TYPE<=3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1438 | `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=1]` | 5 | 2 | 0.0000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 1475 | `REL-L <- (ERECTED<=3, LOCATION<=1, TYPE<=3) [RHS<=1]` | 3 | 2 | 0.0000 | 0.0000 | **rappresentante** |

La regola #1438 ha 5 attributi LHS contro 3 di #1475, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #390 `PURPOSE <- (LANES<=0.3, LOCATION<=0, MATERIAL<=3) [RHS<=0]` | #442, #471, #495 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #432, #461, #494, #498 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #977 `T-OR-D <- (ERECTED<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #929, #949, #970, #971, #1018, #1019, #1025, #1030, #1046, #1051 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #1087 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, SPAN<=3) [RHS<=3]` | #1085 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1341 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #1235, #1301 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1321 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #1237, #1239, #1275, #1279, #1286, #1290 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1346, #1353, #1363, #1365, #1368, #1372, #1375, #1385, #1387 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #1414 `REL-L <- (ERECTED<=0, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1351, #1413 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1376 `REL-L <- (LENGTH<=30, MATERIAL<=3, TYPE<=3) [RHS<=2]` | #1367, #1389 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1381 `REL-L <- (ERECTED<=3, LOCATION<=1) [RHS<=2]` | #1369, #1403, #1407 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1370 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1380 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1382 `REL-L <- (ERECTED<=0, LOCATION<=3) [RHS<=2]` | #1393 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1417 `REL-L <- (CLEAR-G<=3, ERECTED<=0, ID<=2, TYPE<=3) [RHS<=1]` | #1434, #1455, #1456, #1461, #1464, #1469, #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #1485 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #1420, #1421, #1430, #1435, #1452, #1453, #1454, #1460, #1463, #1465, #1470, #1476, #1477, #1497 | condizione ridondante × 14 |
| RHS=REL-L, soglia 1 | #1475 `REL-L <- (ERECTED<=3, LOCATION<=1, TYPE<=3) [RHS<=1]` | #1438, #1447, #1459, #1462, #1467, #1471, #1478, #1483, #1502 | condizione ridondante × 9 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611, #1612 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 34 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 40 |

Copertura: Cov(A→B) = 75.00%, Cov(B→A) = 60.00%; il minimo è 60.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1748 regole riduce il termine quadratico di circa **1.1 volte** ((1830/1748)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1701 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_2/soglia_3/rfd_potate_bridges_14_2_soglia_3.csv`
