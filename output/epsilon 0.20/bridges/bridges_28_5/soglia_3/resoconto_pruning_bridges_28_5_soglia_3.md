# Potatura semantica delle RFD — bridges_28_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_28_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1660 |
| RFD rimosse | 170 |
| Riduzione | 9.3% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1660 |
| Cluster con più di una RFD | 30 |
| Cluster da una sola RFD | 1630 |
| RFD con donor set vuoto (non fuse) | 1607 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.22x |

## Lettura del risultato

La riduzione è 9.3% (170 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 30 cluster fusi la copertura reciproca minima è 1.0000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 8 regole; rappresentante scelta: #470 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=3, T-OR-D<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 416 | `PURPOSE <- (ERECTED<=3, LANES<=0.3, LOCATION<=3, MATERIAL<=3, REL-L<=0, SPAN<=3, T-OR-D<=3) [RHS<=0]` | 7 | 2 | 0.0000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 470 | `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=3, T-OR-D<=3) [RHS<=0]` | 5 | 2 | 0.0000 | 0.0000 | **rappresentante** |

La regola #416 ha 7 attributi LHS contro 5 di #470, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #269 `LOCATION <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, RIVER<=3) [RHS<=3]` | #270, #278 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #288 `LOCATION <- (CLEAR-G<=3, ID<=1, LENGTH<=0, REL-L<=1, RIVER<=3) [RHS<=2]` | #298, #314, #322 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #374 `PURPOSE <- (ERECTED<=2, LANES<=0.3, LOCATION<=2, REL-L<=0, SPAN<=3, T-OR-D<=3) [RHS<=0]` | #370, #371, #427, #435 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #470 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=3, T-OR-D<=3) [RHS<=0]` | #375, #402, #416, #420, #424, #425, #459 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #387, #392, #399, #445, #469, #485, #493 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #394 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #386, #396, #414, #415, #428, #437, #446, #503 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #408 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, RIVER<=3) [RHS<=0]` | #393, #423, #448, #449, #458, #460, #494, #499 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #510 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #447 `PURPOSE <- (ERECTED<=0, LANES<=0.3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #506 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #703 `LANES <- (CLEAR-G<=3, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #665 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #795 `CLEAR-G <- (LANES<=0.3, LENGTH<=0, MATERIAL<=3) [RHS<=0]` | #753, #772, #816, #848 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #754, #755, #815, #817, #818, #841, #842, #853, #858, #876, #886 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #903 `CLEAR-G <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #768, #781, #784, #785, #790, #798, #805, #846, #862, #867, #868, #869, #871, #880, #894, #895 | condizione ridondante × 16 |
| RHS=CLEAR-G, soglia 0 | #786 `CLEAR-G <- (ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #810, #823, #881, #882, #884 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #906, #912, #932, #939, #940, #946, #953, #973, #979, #981, #1015, #1023, #1047, #1048, #1062 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #968 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #916, #925, #982, #996 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #1010 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #931, #941, #952, #978, #995, #1013, #1021, #1036, #1037, #1038 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #942 `T-OR-D <- (ERECTED<=3, LOCATION<=3, PURPOSE<=3, REL-L<=1, RIVER<=3) [RHS<=0]` | #937, #943, #993, #994, #1022, #1028, #1044, #1045 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #1089 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=3]` | #1066, #1082, #1083, #1086, #1098 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #1076 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=1) [RHS<=3]` | #1077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1134 `MATERIAL <- (CLEAR-G<=3, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1240 `SPAN <- (ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #1234, #1245, #1246, #1247, #1248, #1251, #1253, #1256, #1257, #1258, #1262, #1267, #1269, #1273, #1274, #1277, #1282, #1283, #1291, #1292, #1298, #1302, #1303, #1306, #1307, #1310, #1313, #1315, #1323, #1324, #1326, #1329, #1330, #1336, #1337, #1338, #1340 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #1288 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.3, RIVER<=3) [RHS<=0]` | #1309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611, #1612 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 17 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 19 |

Copertura: Cov(A→B) = 70.59%, Cov(B→A) = 63.16%; il minimo è 63.16%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1660 regole riduce il termine quadratico di circa **1.2 volte** ((1830/1660)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1607 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_5/soglia_3/rfd_potate_bridges_28_5_soglia_3.csv`
