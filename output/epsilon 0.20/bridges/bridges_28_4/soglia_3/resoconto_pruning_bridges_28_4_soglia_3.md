# Potatura semantica delle RFD — bridges_28_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_28_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1648 |
| RFD rimosse | 182 |
| Riduzione | 9.9% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1648 |
| Cluster con più di una RFD | 46 |
| Cluster da una sola RFD | 1602 |
| RFD con donor set vuoto (non fuse) | 1552 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.23x |

## Lettura del risultato

La riduzione è 9.9% (182 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 46 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #1060 `T-OR-D <- (LENGTH<=10, LOCATION<=3, PURPOSE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 976 | `T-OR-D <- (LENGTH<=10, LOCATION<=3, PURPOSE<=3, RIVER<=3) [RHS<=0]` | 4 | 8 | 0.2500 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1060 | `T-OR-D <- (LENGTH<=10, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | 3 | 8 | 0.2500 | 0.0000 | **rappresentante** |

La regola #976 ha 4 attributi LHS contro 3 di #1060, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 3 regole; rappresentante scelta: #917 `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 917 | `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | 4 | 8 | 0.3111 | 0.0000 | **rappresentante** |
| 960 | `T-OR-D <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=1) [RHS<=0]` | 4 | 10 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.3111) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #917 ha la somma di distanze minima (0.3111). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #960 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #390 `PURPOSE <- (LANES<=0.3, LOCATION<=0, MATERIAL<=3) [RHS<=0]` | #442, #471, #495 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #404, #510 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #432, #461, #494, #498 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #727 `LANES <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #638, #655, #734, #739, #747 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #766 `CLEAR-G <- (LENGTH<=30, LOCATION<=2, TYPE<=3) [RHS<=0]` | #752, #765, #788, #789, #803, #804, #811, #813, #814, #826, #827, #839, #841, #842, #845, #853, #876 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #795 `CLEAR-G <- (LANES<=0.3, LENGTH<=0, MATERIAL<=3) [RHS<=0]` | #753, #772, #805, #837, #890 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #907 `T-OR-D <- (CLEAR-G<=3, ID<=1, LENGTH<=10) [RHS<=0]` | #904, #914, #925, #975, #988, #1054 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #906 `T-OR-D <- (LANES<=0.3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #1048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #913 `T-OR-D <- (LANES<=0.3, LENGTH<=10, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #911, #1035 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1003 `T-OR-D <- (ERECTED<=3, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #916, #927, #928, #937, #942, #968, #970, #972, #978, #982, #994, #995, #996, #997, #999, #1018, #1019, #1022, #1028, #1040, #1044, #1051 | condizione ridondante × 22 |
| RHS=T-OR-D, soglia 0 | #917 `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #960, #1002 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #944 `T-OR-D <- (LANES<=0.3, LENGTH<=30, LOCATION<=2, SPAN<=3) [RHS<=0]` | #918, #969 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #921 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=2, SPAN<=3) [RHS<=0]` | #991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #922 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #931 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #943, #950, #951, #952, #955, #967, #971, #993, #1032, #1036, #1037, #1039, #1045, #1063 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #933 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #956 `T-OR-D <- (LENGTH<=30, PURPOSE<=3, RIVER<=1, TYPE<=3) [RHS<=0]` | #936 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #946 `T-OR-D <- (ID<=1, LENGTH<=30, REL-L<=1) [RHS<=0]` | #1024 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1027 `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | #954, #1034 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #957 `T-OR-D <- (LENGTH<=20, PURPOSE<=3, REL-L<=1, RIVER<=3) [RHS<=0]` | #964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #963 `T-OR-D <- (LENGTH<=10, MATERIAL<=3, PURPOSE<=3, RIVER<=1) [RHS<=0]` | #1026 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1060 `T-OR-D <- (LENGTH<=10, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #976, #990, #1053 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #977 `T-OR-D <- (ERECTED<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1030 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #979 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=3) [RHS<=0]` | #1016 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #983, #1050 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #984 `T-OR-D <- (LENGTH<=30, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #1049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #998 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #1001, #1014 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1047 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=3) [RHS<=0]` | #1017, #1059 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1079 `MATERIAL <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=3]` | #1088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1081 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1092 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1084 `MATERIAL <- (ERECTED<=3, ID<=1, LOCATION<=1, PURPOSE<=3) [RHS<=3]` | #1089, #1090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #1085 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, SPAN<=3) [RHS<=3]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1086 `MATERIAL <- (ID<=1, LOCATION<=2, PURPOSE<=3, REL-L<=0, SPAN<=3) [RHS<=3]` | #1091 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1152 `MATERIAL <- (ERECTED<=3, LOCATION<=2, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1105, #1106, #1120, #1143, #1145, #1153, #1217 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1124 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #1125, #1154, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1135 `MATERIAL <- (ERECTED<=0, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1127, #1139, #1160, #1162, #1196, #1197, #1206 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1131 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=20, PURPOSE<=3) [RHS<=0]` | #1178 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1147 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=3) [RHS<=0]` | #1200 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1216 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #1150, #1168, #1180, #1181 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #1240 `SPAN <- (ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #1234, #1245, #1246, #1247, #1248, #1251, #1253, #1256, #1257, #1258, #1262, #1267, #1269, #1273, #1274, #1277, #1282, #1283, #1291, #1292, #1298, #1302, #1303, #1306, #1307, #1309, #1310, #1313, #1315, #1323, #1324, #1326, #1329, #1330, #1336, #1337, #1338, #1340 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 17 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 22 |

Copertura: Cov(A→B) = 76.47%, Cov(B→A) = 61.90%; il minimo è 61.90%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1648 regole riduce il termine quadratico di circa **1.2 volte** ((1830/1648)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1552 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_4/soglia_3/rfd_potate_bridges_28_4_soglia_3.csv`
