# Potatura semantica delle RFD — bridges_42_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_42_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1548 |
| RFD rimosse | 282 |
| Riduzione | 15.4% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1548 |
| Cluster con più di una RFD | 49 |
| Cluster da una sola RFD | 1499 |
| RFD con donor set vuoto (non fuse) | 1449 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.40x |

## Lettura del risultato

La riduzione è 15.4% (282 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 49 cluster fusi la copertura reciproca minima è 1.0000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #396 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 386 | `PURPOSE <- (ERECTED<=2, LANES<=0.3, LOCATION<=3, REL-L<=0, T-OR-D<=3, TYPE<=3) [RHS<=0]` | 6 | 3 | 0.0000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 396 | `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | 4 | 3 | 0.0000 | 0.0000 | **rappresentante** |
| 507 | `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | 4 | 2 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #386 ha 6 attributi LHS contro 4 di #396, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #385 `PURPOSE <- (ERECTED<=3, LENGTH<=20, RIVER<=3) [RHS<=0]` | #367, #368, #369, #372, #376, #377, #379, #380, #382, #388, #389, #391, #393, #395, #403, #406, #408, #418, #419, #423, #431, #439, #440, #443, #444, #448, #449, #450, #452, #454, #458, #460, #462, #463, #466, #471, #472, #473, #474, #476, #478, #479, #481, #486, #487, #490, #492, #494, #497, #499, #510 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #394 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #370, #374, #375, #402, #416, #420, #424, #425, #435, #437, #446, #459, #470, #483, #503 | condizione ridondante × 15 |
| RHS=PURPOSE, soglia 0 | #508 `PURPOSE <- (ERECTED<=0, LENGTH<=30) [RHS<=0]` | #371, #378, #381, #383, #392, #397, #398, #411, #427, #430, #434, #445, #447, #451, #485, #501 | condizione ridondante × 16 |
| RHS=PURPOSE, soglia 0 | #396 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #386, #415, #457, #507 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #455 `PURPOSE <- (LANES<=0.3, LENGTH<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #400, #410, #426, #433, #453, #467, #475, #477, #480 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #442 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=1, REL-L<=3) [RHS<=0]` | #407, #414, #428, #429 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #441 `PURPOSE <- (ERECTED<=1, ID<=1, LANES<=0.3, LOCATION<=3, REL-L<=0) [RHS<=0]` | #409 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #500 `PURPOSE <- (ERECTED<=3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | #461, #498 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #469 `PURPOSE <- (CLEAR-G<=3, ERECTED<=0, LANES<=0.3, REL-L<=0) [RHS<=0]` | #488, #504, #506 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #749 `LANES <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #632, #660, #671, #702 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #722 `LANES <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=3, TYPE<=3) [RHS<=0]` | #633, #638, #640, #643, #645, #646, #649, #650, #654, #655, #657, #663, #666, #670, #673, #674, #675, #676, #678, #681, #691, #694, #695, #698, #700, #715, #723, #724, #726, #727, #730, #731, #732, #734, #735, #736, #737, #739, #747, #751 | condizione ridondante × 40 |
| RHS=LANES, soglia 0 | #658 `LANES <- (LENGTH<=0, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #637, #705, #711 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #652 `LANES <- (ID<=1, LENGTH<=0, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #677 `LANES <- (CLEAR-G<=3, ERECTED<=0, ID<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=0]` | #661, #685, #697 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #766 `CLEAR-G <- (LENGTH<=30, LOCATION<=2, TYPE<=3) [RHS<=0]` | #752, #765, #788, #789, #803, #804, #811, #813, #814, #815, #817, #818, #826, #827, #839, #841, #842, #845, #853, #874, #876, #878, #893 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #805 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #753, #837, #890 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #840 `CLEAR-G <- (ID<=1, LANES<=0.3, LOCATION<=1, REL-L<=0) [RHS<=0]` | #764, #843 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #795 `CLEAR-G <- (LANES<=0.3, LENGTH<=0, MATERIAL<=3) [RHS<=0]` | #772 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #800 `CLEAR-G <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #883, #897 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #802 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.3, LOCATION<=1) [RHS<=0]` | #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #869 `CLEAR-G <- (ID<=1, LENGTH<=0, MATERIAL<=3) [RHS<=0]` | #856 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #907 `T-OR-D <- (CLEAR-G<=3, ID<=1, LENGTH<=10) [RHS<=0]` | #946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #921, #922, #947, #948, #979, #1052, #1057 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #914 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=3) [RHS<=0]` | #1014, #1054 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #915 `T-OR-D <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #954, #1017, #1027, #1034 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #926 `T-OR-D <- (ID<=1, LANES<=0.3, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #930, #949, #997, #1018, #1019, #1040, #1051 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #1008 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=3) [RHS<=0]` | #927, #1010, #1031, #1032, #1036, #1037, #1038 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1080 `MATERIAL <- (LANES<=0.3, LOCATION<=0, REL-L<=0, SPAN<=3) [RHS<=3]` | #1066, #1074, #1082, #1083, #1091, #1097, #1098, #1102 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1079 `MATERIAL <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=3]` | #1088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1087 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, SPAN<=3) [RHS<=3]` | #1085, #1101 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1216 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #1129, #1150, #1168, #1180, #1181, #1218 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #1131 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=20, PURPOSE<=3) [RHS<=0]` | #1178 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1134 `MATERIAL <- (CLEAR-G<=3, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1157, #1159, #1209, #1217 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1201 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1214 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1232 `SPAN <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, T-OR-D<=3, TYPE<=3) [RHS<=0]` | #1255, #1333 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1235 `SPAN <- (ERECTED<=2, LANES<=0.3, LENGTH<=30) [RHS<=0]` | #1259, #1327 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #1288 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.3, RIVER<=3) [RHS<=0]` | #1258 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1334 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #1266, #1322 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1346 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1366 `REL-L <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1352, #1377, #1386, #1390 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1353 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | #1365, #1367, #1370, #1372, #1385, #1387, #1405 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1368 `REL-L <- (LENGTH<=20, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | #1363, #1375 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1371 `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1417, #1434, #1453, #1478 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #1490 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=3) [RHS<=1]` | #1429, #1445 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1449 `REL-L <- (LENGTH<=20, PURPOSE<=3, RIVER<=1, TYPE<=3) [RHS<=1]` | #1442, #1480 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1510 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1505, #1532, #1549, #1550, #1559, #1576, #1582, #1588, #1642, #1643 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 0 | #1652 `TYPE <- (ERECTED<=0, PURPOSE<=3, RIVER<=1, SPAN<=3, T-OR-D<=3) [RHS<=0]` | #1654 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 32 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 40 |

Copertura: Cov(A→B) = 74.19%, Cov(B→A) = 57.50%; il minimo è 57.50%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1548 regole riduce il termine quadratico di circa **1.4 volte** ((1830/1548)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1449 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_4/soglia_3/rfd_potate_bridges_42_4_soglia_3.csv`
