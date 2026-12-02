# Potatura semantica delle RFD — bridges_70_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_70_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1438 |
| RFD rimosse | 392 |
| Riduzione | 21.4% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1438 |
| Cluster con più di una RFD | 87 |
| Cluster da una sola RFD | 1351 |
| RFD con donor set vuoto (non fuse) | 1301 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.62x |

## Lettura del risultato

La riduzione è 21.4% (392 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 87 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #1027 `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 954 | `T-OR-D <- (ID<=2, LENGTH<=30, RIVER<=3, TYPE<=3) [RHS<=0]` | 4 | 5 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1027 | `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | 3 | 5 | 0.0000 | 0.0000 | **rappresentante** |

La regola #954 ha 4 attributi LHS contro 3 di #1027, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #1047 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 920 | `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | 3 | 6 | 0.7667 | 0.2000 | sbilanciata (somma distanze 0.7667 contro 0.5667) |
| 1047 | `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=3) [RHS<=0]` | 3 | 5 | 0.5667 | 0.0000 | **rappresentante** |
| 1059 | `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | 3 | 6 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.5667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1047 ha la somma di distanze minima (0.5667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #920 (0.7667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #408 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, RIVER<=3) [RHS<=0]` | #367, #393, #494 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #394 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #370, #371, #374, #375, #378, #386, #396, #402, #411, #415, #416, #420, #424, #425, #427, #430, #434, #435, #437, #446, #451, #457, #459, #470, #483, #503 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #376, #379, #510 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #380 `PURPOSE <- (ID<=1, LANES<=0.3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | #458, #499 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #397, #407, #428, #445, #469, #488, #501 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #383 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #392, #398, #414, #429, #447, #485, #504, #506 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #385 `PURPOSE <- (ERECTED<=3, LENGTH<=20, RIVER<=3) [RHS<=0]` | #481, #500 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #391 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, SPAN<=3) [RHS<=0]` | #433, #453 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #443 `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1) [RHS<=0]` | #418 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 30 | #512 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=3, PURPOSE<=3, SPAN<=3) [RHS<=30]` | #511 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #517 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=3, PURPOSE<=3, TYPE<=3) [RHS<=20]` | #513, #516, #520, #522, #524, #526, #528, #529, #531, #533, #535, #536, #538, #539, #541, #543, #544, #545, #546, #547, #548, #550, #554, #555, #556, #557, #558, #560, #562, #563, #566, #567 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=LENGTH, soglia 20 | #532 `LENGTH <- (CLEAR-G<=3, ERECTED<=2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=20]` | #514, #515, #518, #519, #521, #523, #534, #561, #564, #568, #569, #570 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 20 | #530 `LENGTH <- (CLEAR-G<=3, ERECTED<=1, LANES<=0.3, LOCATION<=1, REL-L<=0) [RHS<=20]` | #537, #540, #565 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #601 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, ID<=1, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #572, #579, #591, #592, #594, #604, #605, #606, #607, #608, #612, #613, #615, #616, #621, #623, #626, #628 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #722 `LANES <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=3, TYPE<=3) [RHS<=0]` | #633, #645, #649, #676, #698, #700, #731, #732, #736, #751 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #750 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #644, #651, #717, #742 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #704 `LANES <- (CLEAR-G<=3, ID<=1, LOCATION<=0, PURPOSE<=3, REL-L<=3, T-OR-D<=3) [RHS<=0]` | #665, #684 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #720 `LANES <- (ID<=1, LOCATION<=0, REL-L<=3, SPAN<=3, T-OR-D<=3, TYPE<=3) [RHS<=0]` | #738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #805 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #753, #837, #890 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #776 `CLEAR-G <- (LENGTH<=30, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #759, #774, #777, #780, #791, #797, #812, #825, #831, #835, #865, #888, #894 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #771 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #779, #782, #806, #819, #824, #829, #832, #834, #844, #857, #860, #864, #885, #901 | condizione ridondante × 14 |
| RHS=CLEAR-G, soglia 0 | #787 `CLEAR-G <- (LENGTH<=30, LOCATION<=1, MATERIAL<=3) [RHS<=0]` | #879 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #788 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | #803, #874, #893 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #804, #815, #817, #818, #827, #839, #841, #842, #845, #853, #876 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #895 `CLEAR-G <- (LENGTH<=0, REL-L<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #820, #862, #880 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #822 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, T-OR-D<=3) [RHS<=0]` | #838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #823 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #967 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #904, #925, #927, #928, #942, #943, #950, #951, #955, #972, #993, #994, #995, #996, #999, #1031, #1032, #1036, #1037, #1038, #1039, #1044, #1045, #1058 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #906 `T-OR-D <- (LANES<=0.3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #933, #940 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #907 `T-OR-D <- (CLEAR-G<=3, ID<=1, LENGTH<=10) [RHS<=0]` | #946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #1052 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #915 `T-OR-D <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #913, #923, #936, #976, #984, #1060 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #914 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=3) [RHS<=0]` | #1024, #1054 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #919 `T-OR-D <- (ERECTED<=3, LENGTH<=20, RIVER<=3) [RHS<=0]` | #1023, #1055, #1056 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #1047 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=3) [RHS<=0]` | #920, #957, #964, #1017, #1059 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #921, #922 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959, #1004, #1041 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #1062 `T-OR-D <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #939, #981 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #944 `T-OR-D <- (LANES<=0.3, LENGTH<=30, LOCATION<=2, SPAN<=3) [RHS<=0]` | #945, #969 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #947 `T-OR-D <- (LENGTH<=30, LOCATION<=2, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #948, #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #1027 `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | #954, #960, #998 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #956, #983, #1049, #1050 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #963 `T-OR-D <- (LENGTH<=10, MATERIAL<=3, PURPOSE<=3, RIVER<=1) [RHS<=0]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1015 `T-OR-D <- (LENGTH<=0, TYPE<=3) [RHS<=0]` | #965 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #970 `T-OR-D <- (ERECTED<=3, REL-L<=0, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #971, #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #987 `T-OR-D <- (LENGTH<=30, LOCATION<=0) [RHS<=0]` | #985, #990, #991, #1001, #1033, #1053 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #1034 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, TYPE<=3) [RHS<=0]` | #1026 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1080 `MATERIAL <- (LANES<=0.3, LOCATION<=0, REL-L<=0, SPAN<=3) [RHS<=3]` | #1066, #1074, #1082, #1083, #1091, #1097, #1098 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1067 `MATERIAL <- (ID<=1, LENGTH<=30, LOCATION<=3, REL-L<=0) [RHS<=3]` | #1072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1078 `MATERIAL <- (LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1068, #1099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1081 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1090, #1092 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1115 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1121 `MATERIAL <- (LENGTH<=20, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1116, #1136, #1140, #1156, #1164, #1177, #1202, #1218, #1223 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1117 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #1203, #1204, #1225 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1120 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, SPAN<=3) [RHS<=0]` | #1200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1124 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #1154 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1216 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #1130, #1150, #1161, #1165, #1168, #1176, #1181, #1190, #1198, #1215, #1231 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #1229 `MATERIAL <- (ERECTED<=3, LENGTH<=30, PURPOSE<=3) [RHS<=0]` | #1131, #1132, #1174, #1187 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #1134 `MATERIAL <- (CLEAR-G<=3, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1157, #1159 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1152 `MATERIAL <- (ERECTED<=3, LOCATION<=2, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1143 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1227 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1173, #1180 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1224 `MATERIAL <- (LENGTH<=20, REL-L<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1193 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1209 `MATERIAL <- (LANES<=0.3, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1217 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1341 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #1235, #1301 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1320 `SPAN <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #1236, #1237, #1238, #1239, #1244, #1254, #1261, #1266, #1275, #1276, #1279, #1280, #1281, #1284, #1286, #1287, #1290, #1293, #1294, #1300, #1304, #1308, #1311, #1312, #1316, #1318, #1319, #1321, #1322, #1331, #1332, #1334, #1335, #1339 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1288 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.3, RIVER<=3) [RHS<=0]` | #1258 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1296 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #1277, #1309, #1310 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1346 `REL-L <- (LENGTH<=10, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1360, #1370, #1405 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1347 `REL-L <- (CLEAR-G<=3, LENGTH<=10, RIVER<=3) [RHS<=2]` | #1378 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1363, #1372 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1377 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1365 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1368 `REL-L <- (LENGTH<=20, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | #1409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1371 `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #1375, #1376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1433 `REL-L <- (LENGTH<=0, MATERIAL<=3, PURPOSE<=3, TYPE<=3) [RHS<=1]` | #1432, #1473 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1482 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611, #1612 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #1801 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, PURPOSE<=3) [RHS<=0]` | #1663, #1677, #1681, #1815 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1665 `TYPE <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1781 `TYPE <- (ERECTED<=3, LENGTH<=30, REL-L<=0) [RHS<=0]` | #1686, #1706, #1717, #1719, #1783, #1784 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1768 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1692, #1720, #1724, #1742, #1765, #1775, #1791, #1798, #1804 | condizione ridondante × 9 |
| RHS=TYPE, soglia 0 | #1819 `TYPE <- (ERECTED<=3, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #1741 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #1778 `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=10, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1077 | `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3) [RHS<=3]` | 8 |
| 1088 | `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=3) [RHS<=3]` | 9 |

Copertura: Cov(A→B) = 50.00%, Cov(B→A) = 100.00%; il minimo è 50.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1438 regole riduce il termine quadratico di circa **1.6 volte** ((1830/1438)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1301 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_4/soglia_3/rfd_potate_bridges_70_4_soglia_3.csv`
