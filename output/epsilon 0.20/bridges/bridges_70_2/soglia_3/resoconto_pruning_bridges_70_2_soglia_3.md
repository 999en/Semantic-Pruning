# Potatura semantica delle RFD — bridges_70_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_70_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1597 |
| RFD rimosse | 233 |
| Riduzione | 12.7% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1597 |
| Cluster con più di una RFD | 75 |
| Cluster da una sola RFD | 1522 |
| RFD con donor set vuoto (non fuse) | 1481 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.31x |

## Lettura del risultato

La riduzione è 12.7% (233 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 75 cluster fusi la copertura reciproca minima è 0.8750, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 9 regole; rappresentante scelta: #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1363 | `REL-L <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | 4 | 7 | 0.2500 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 1411 | `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | 2 | 7 | 0.2500 | 0.0000 | **rappresentante** |

La regola #1363 ha 4 attributi LHS contro 2 di #1411, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #472 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #369, #444, #467, #490, #492 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #469, #493 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390, #405 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #387 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=0.3, MATERIAL<=3) [RHS<=0]` | #392, #399, #485, #506 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #456 `PURPOSE <- (LANES<=0.3, LOCATION<=0, T-OR-D<=3, TYPE<=3) [RHS<=0]` | #484, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #761 `CLEAR-G <- (ID<=1, LENGTH<=30, RIVER<=3, SPAN<=3) [RHS<=0]` | #754, #780, #792, #820, #836, #878 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #776 `CLEAR-G <- (LENGTH<=30, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #765, #774, #789, #790, #813, #833, #846, #860, #865, #871, #877, #880, #894 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #769 `CLEAR-G <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #793, #855, #893 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #772 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, REL-L<=1) [RHS<=0]` | #837 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #788 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | #783, #852, #863, #900 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #803, #853 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #810, #884 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #823 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #841 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #847 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, RIVER<=3, SPAN<=3) [RHS<=0]` | #875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #856 `CLEAR-G <- (ID<=1, LENGTH<=30, MATERIAL<=3, REL-L<=1) [RHS<=0]` | #876 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #886 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]` | #858 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #896 `CLEAR-G <- (ERECTED<=3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | #874 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #913 `T-OR-D <- (LANES<=0.3, LENGTH<=10, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #904, #905, #911, #922, #948, #976 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #915 `T-OR-D <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #906, #918, #928, #932, #944, #956, #969, #971, #1001, #1011, #1020, #1063 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #907, #946, #953, #1002 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #908 `T-OR-D <- (LENGTH<=0, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #916, #957, #982 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #912 `T-OR-D <- (ERECTED<=3, LENGTH<=20, SPAN<=3) [RHS<=0]` | #939, #979, #981 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #914 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=3) [RHS<=0]` | #945, #988, #1005, #1016, #1024 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #1062 `T-OR-D <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #919, #963, #1000, #1014, #1026, #1042, #1054, #1055, #1060 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #920 `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | #925, #990 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #921 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=2, SPAN<=3) [RHS<=0]` | #930, #936, #947, #965, #980, #1035 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #1027 `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | #923, #933, #954, #967, #977, #1003, #1006, #1034 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #926 `T-OR-D <- (ID<=1, LANES<=0.3, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #972, #1039, #1053 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #974 `T-OR-D <- (ERECTED<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #931, #940, #955, #961, #1013, #1021 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #1061 `T-OR-D <- (ERECTED<=1, LENGTH<=20) [RHS<=0]` | #934 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #960 `T-OR-D <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #937, #942, #943, #993, #1049 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #941 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #952, #1038 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1050 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=20, LOCATION<=3) [RHS<=0]` | #949, #996 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #962 `T-OR-D <- (CLEAR-G<=3, ERECTED<=2, LANES<=0.3, LOCATION<=1) [RHS<=0]` | #950, #951, #970, #992, #1052 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #964 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #1058 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1048 `T-OR-D <- (LANES<=0.3, LENGTH<=0) [RHS<=0]` | #968 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #995 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #978, #1040 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #983 `T-OR-D <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=0]` | #989, #994, #1044 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #1023 `T-OR-D <- (ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #984, #991, #1022, #1045 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #1043 `T-OR-D <- (LANES<=0.3, LENGTH<=30, LOCATION<=1) [RHS<=0]` | #985, #1028 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #986 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, TYPE<=3) [RHS<=0]` | #999, #1017, #1051 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #998 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1030 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1007 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1010 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #1036, #1037 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1015 `T-OR-D <- (LENGTH<=0, TYPE<=3) [RHS<=0]` | #1059 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1047 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=3) [RHS<=0]` | #1018 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1056 `T-OR-D <- (ERECTED<=3, LENGTH<=30, LOCATION<=2) [RHS<=0]` | #1033 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1083 `MATERIAL <- (LANES<=0.3, LOCATION<=2, PURPOSE<=3, REL-L<=0, RIVER<=3, SPAN<=3) [RHS<=3]` | #1066, #1091, #1098 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1069 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3, PURPOSE<=3) [RHS<=3]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1080 `MATERIAL <- (LANES<=0.3, LOCATION<=0, REL-L<=0, SPAN<=3) [RHS<=3]` | #1074, #1082, #1102 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #1076 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=1) [RHS<=3]` | #1077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1087 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, SPAN<=3) [RHS<=3]` | #1085 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1227 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1110, #1121, #1133, #1136, #1173, #1184, #1191, #1192, #1193, #1220, #1224 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #1113 `MATERIAL <- (CLEAR-G<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #1159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1131 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=20, PURPOSE<=3) [RHS<=0]` | #1132, #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1134 `MATERIAL <- (CLEAR-G<=3, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1197 `MATERIAL <- (ERECTED<=0, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #1143, #1153 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1157 `MATERIAL <- (LANES<=0.3, LOCATION<=2, PURPOSE<=3, REL-L<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #1217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1170 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1230 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #1229 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1342 `SPAN <- (ERECTED<=2, LENGTH<=10) [RHS<=0]` | #1235, #1271, #1280, #1289, #1316, #1331 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #1301 `SPAN <- (ERECTED<=2, LENGTH<=30, T-OR-D<=3) [RHS<=0]` | #1284 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1346, #1353, #1363, #1368, #1370, #1372, #1375, #1405 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #1347 `REL-L <- (CLEAR-G<=3, LENGTH<=10, RIVER<=3) [RHS<=2]` | #1360 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1412 `REL-L <- (ERECTED<=3, SPAN<=3, TYPE<=3) [RHS<=2]` | #1348, #1351, #1392, #1404 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #1365 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1385, #1387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1382 `REL-L <- (ERECTED<=0, LOCATION<=3) [RHS<=2]` | #1403, #1414 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1407 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3) [RHS<=2]` | #1401 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1447 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=1]` | #1499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1773 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #1651, #1652, #1664, #1674, #1688, #1710, #1725, #1726, #1740, #1746, #1756, #1766, #1767, #1799, #1802, #1825 | condizione ridondante × 16 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1353 | `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | 8 |
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 16 |

Copertura: Cov(A→B) = 0.00%, Cov(B→A) = 0.00%; il minimo è 0.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1597 regole riduce il termine quadratico di circa **1.3 volte** ((1830/1597)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1481 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_2/soglia_3/rfd_potate_bridges_70_2_soglia_3.csv`
