# Potatura semantica delle RFD — bridges_42_1, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_42_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1538 |
| RFD rimosse | 292 |
| Riduzione | 16.0% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1538 |
| Cluster con più di una RFD | 74 |
| Cluster da una sola RFD | 1464 |
| RFD con donor set vuoto (non fuse) | 1427 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.42x |

## Lettura del risultato

La riduzione è 16.0% (292 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 74 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 15 regole; rappresentante scelta: #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 765 | `CLEAR-G <- (LENGTH<=30, MATERIAL<=3, REL-L<=1, RIVER<=3, TYPE<=3) [RHS<=0]` | 5 | 3 | 0.0000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 826 | `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | 3 | 3 | 0.0000 | 0.0000 | **rappresentante** |

La regola #765 ha 5 attributi LHS contro 3 di #826, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #1049 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, LOCATION<=2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 944 | `T-OR-D <- (LANES<=0.3, LENGTH<=30, LOCATION<=2, SPAN<=3) [RHS<=0]` | 4 | 5 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |
| 1049 | `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, LOCATION<=2) [RHS<=0]` | 4 | 2 | 0.0000 | 0.0000 | **rappresentante** |
| 1052 | `T-OR-D <- (LENGTH<=30, LOCATION<=3, REL-L<=1, SPAN<=3) [RHS<=0]` | 4 | 5 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1049 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1052 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #250 `LOCATION <- (LANES<=0.3, LENGTH<=0, REL-L<=0, TYPE<=3) [RHS<=3]` | #247, #255, #258, #261, #262, #265, #266, #267, #269, #280, #282 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=LOCATION, soglia 3 | #259 `LOCATION <- (LENGTH<=0, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=3]` | #271, #274, #279 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #277 `LOCATION <- (CLEAR-G<=3, ID<=1, LANES<=0.3, LENGTH<=20, PURPOSE<=3) [RHS<=3]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #291 `LOCATION <- (CLEAR-G<=3, ID<=1, LENGTH<=0, PURPOSE<=3, REL-L<=0) [RHS<=2]` | #301, #313, #328, #336 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #402 `PURPOSE <- (CLEAR-G<=3, ERECTED<=2, LANES<=0.3, LOCATION<=3, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #370, #424 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #391 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, SPAN<=3) [RHS<=0]` | #374, #375, #376, #379, #400, #401, #416, #420, #425, #433, #435, #453, #459, #470 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #392, #397, #485, #501, #504 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #382 `PURPOSE <- (LANES<=0.3, LENGTH<=20, MATERIAL<=2, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #383 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #398, #445, #447 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #396 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #386, #415, #457 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #450 `PURPOSE <- (LANES<=0.3, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #393, #431, #452, #460, #473, #486, #497 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #510 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #414 `PURPOSE <- (CLEAR-G<=3, ERECTED<=1, LANES<=0.3, LOCATION<=3, REL-L<=0) [RHS<=0]` | #407, #428 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #429 `PURPOSE <- (ERECTED<=1, LANES<=0.3, LOCATION<=2, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #409, #441 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #413 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #461 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | #498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #469 `PURPOSE <- (CLEAR-G<=3, ERECTED<=0, LANES<=0.3, REL-L<=0) [RHS<=0]` | #506 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #730 `LANES <- (CLEAR-G<=3, ERECTED<=1, REL-L<=0, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #633, #646, #698, #724 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #725 `LANES <- (ID<=1, LENGTH<=0, TYPE<=3) [RHS<=0]` | #635, #652, #653, #659, #684, #693, #709, #714, #720, #738 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #745 `LANES <- (LENGTH<=30, LOCATION<=0, PURPOSE<=3) [RHS<=0]` | #636, #647, #679, #686, #688, #746 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #657 `LANES <- (CLEAR-G<=3, ERECTED<=1, LOCATION<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #638, #654, #663, #666, #676, #678, #747, #751 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #743 `LANES <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #658, #664, #665, #703, #712 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #687 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #741, #748 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #705 `LANES <- (LENGTH<=0, LOCATION<=3, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #692, #733 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #710 `LANES <- (ID<=1, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #704, #721 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #771 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #752, #779, #788, #804, #806, #814, #827, #829, #839, #844, #860 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #795 `CLEAR-G <- (LANES<=0.3, LENGTH<=0, MATERIAL<=3) [RHS<=0]` | #753, #772, #805, #837, #890 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #886 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]` | #754, #783, #875 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #765, #789, #803, #813, #815, #817, #818, #841, #842, #845, #853, #874, #876, #878 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #920 `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | #905 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #932 `T-OR-D <- (ERECTED<=3, LENGTH<=30, TYPE<=3) [RHS<=0]` | #906, #933, #940, #986, #1017, #1023 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1062 `T-OR-D <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #907, #912, #939, #975, #979, #981 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #908 `T-OR-D <- (LENGTH<=0, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #957 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #1016, #1048 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #911, #945 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #913, #976, #1024, #1060 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #914 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=3) [RHS<=0]` | #988, #1000, #1054 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #915 `T-OR-D <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #936, #951, #954, #956, #1001, #1027 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #968 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #916, #982 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #917 `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1049 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, LOCATION<=2) [RHS<=0]` | #918, #944, #969, #1052 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #919 `T-OR-D <- (ERECTED<=3, LENGTH<=20, RIVER<=3) [RHS<=0]` | #922, #948, #990, #1005, #1053 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #921 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=2, SPAN<=3) [RHS<=0]` | #928, #937, #942, #955, #962, #970, #991, #994, #1006, #1018, #1022, #1028, #1044 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #923 `T-OR-D <- (LANES<=0.3, LENGTH<=30, RIVER<=3, TYPE<=3) [RHS<=0]` | #930, #950, #1034 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #927 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=3) [RHS<=0]` | #978, #995, #996, #997, #1019, #1040 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1025 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #929 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #931 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #943, #947, #967, #971, #993, #1045 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #953 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #946, #1059 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1032 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=2, SPAN<=3) [RHS<=0]` | #952, #1036, #1037, #1039 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #987 `T-OR-D <- (LENGTH<=30, LOCATION<=0) [RHS<=0]` | #959 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #960 `T-OR-D <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #983, #984, #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #961 `T-OR-D <- (CLEAR-G<=3, ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #963 `T-OR-D <- (LENGTH<=10, MATERIAL<=3, PURPOSE<=3, RIVER<=1) [RHS<=0]` | #1026 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1013 `T-OR-D <- (ERECTED<=2, LOCATION<=1, TYPE<=3) [RHS<=0]` | #965, #989, #1021, #1056 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #1011 `T-OR-D <- (ERECTED<=0, LOCATION<=3, TYPE<=3) [RHS<=0]` | #980, #1020 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1043 `T-OR-D <- (LANES<=0.3, LENGTH<=30, LOCATION<=1) [RHS<=0]` | #985 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1003 `T-OR-D <- (ERECTED<=3, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #999, #1051 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1055 `T-OR-D <- (ERECTED<=3, LENGTH<=20, LOCATION<=3) [RHS<=0]` | #1014 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1033 `T-OR-D <- (LENGTH<=30, LOCATION<=1, MATERIAL<=3, PURPOSE<=3) [RHS<=0]` | #1063 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1074 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=3]` | #1066, #1082, #1083, #1098 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1076 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=1) [RHS<=3]` | #1077, #1078, #1079, #1088, #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #1080 `MATERIAL <- (LANES<=0.3, LOCATION<=0, REL-L<=0, SPAN<=3) [RHS<=3]` | #1091, #1097, #1102 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1089 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=3]` | #1086 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1209 `MATERIAL <- (LANES<=0.3, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1113, #1157, #1159, #1217 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #1350 `REL-L <- (LENGTH<=30, LOCATION<=0) [RHS<=2]` | #1344, #1346, #1347, #1365, #1370, #1375, #1377, #1383, #1387, #1410 | condizione ridondante × 10 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1363, #1368, #1372 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #1355 `REL-L <- (ID<=1, LANES<=0.3, MATERIAL<=3, SPAN<=3, TYPE<=3) [RHS<=2]` | #1408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1364, #1367, #1373, #1378, #1385, #1405 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1380 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1400 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1482 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1667 `TYPE <- (LENGTH<=30, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1657, #1658, #1665, #1668, #1670, #1676, #1677, #1681, #1687, #1694, #1695, #1704, #1730, #1731, #1747, #1761, #1762, #1814, #1815 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=T-OR-D, soglia RHS=0) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 926 | `T-OR-D <- (ID<=1, LANES<=0.3, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | 11 |
| 960 | `T-OR-D <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=1) [RHS<=0]` | 7 |

Copertura: Cov(A→B) = 0.00%, Cov(B→A) = 0.00%; il minimo è 0.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1538 regole riduce il termine quadratico di circa **1.4 volte** ((1830/1538)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1427 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_1/soglia_3/rfd_potate_bridges_42_1_soglia_3.csv`
