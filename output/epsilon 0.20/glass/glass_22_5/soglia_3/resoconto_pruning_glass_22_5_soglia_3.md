# Potatura semantica delle RFD — glass_22_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_22_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1319 |
| RFD rimosse | 192 |
| Riduzione | 12.7% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1319 |
| Cluster con più di una RFD | 97 |
| Cluster da una sola RFD | 1222 |
| RFD con donor set vuoto (non fuse) | 996 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.31x |

## Lettura del risultato

La riduzione è 12.7% (192 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 97 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Type, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1472 | `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | 3 | 10 | 0.4000 | 0.0000 | **rappresentante** |
| 1491 | `Type <- (Ca<=2, ID<=1, K<=0.3, Mg<=0.3) [RHS<=0]` | 4 | 10 | 0.4000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1491 ha 4 attributi LHS contro 3 di #1472, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #1460 `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1456 | `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | 3 | 9 | 0.3667 | 0.1000 | sbilanciata (somma distanze 0.3667 contro 0.2429) |
| 1460 | `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]` | 3 | 10 | 0.2429 | 0.0000 | **rappresentante** |
| 1505 | `Type <- (ID<=3, Na<=0.2, Si<=0.3) [RHS<=0]` | 3 | 6 | 0.4524 | 0.1429 | sbilanciata (somma distanze 0.4524 contro 0.2429) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1460 ha la somma di distanze minima (0.2429). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1505 (0.4524). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #31 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #54, #67 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #86 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #151 `Al <- (Ca<=2, ID<=3, Na<=0, Si<=0.1) [RHS<=0.3]` | #145, #147, #154, #156, #160, #161, #163, #165, #166, #168, #171 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #146 `Al <- (ID<=2, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #158, #164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #181 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #192, #201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.1 | #222 `Al <- (Ca<=2, ID<=1, Na<=0, Si<=0.1) [RHS<=0.1]` | #227, #228 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #506 `Ca <- (Mg<=0.3, Si<=0, Type<=2) [RHS<=3]` | #534, #566, #571, #576 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #591 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #516 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #560 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #528 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #530 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #537 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=3]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #542 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=3]` | #543, #584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #557 `Ca <- (K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=3]` | #572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #598 `Ca <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #604, #613 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #611 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.3) [RHS<=2]` | #623, #715 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #644 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #619, #625, #626, #629, #638, #684 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #630 `Ca <- (Ba<=1, K<=0.3, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=2]` | #632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #647 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3, Type<=1) [RHS<=2]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #661 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #674 `Ca <- (Al<=0.3, Na<=0.3, Si<=0, Type<=2) [RHS<=2]` | #694, #695, #704, #718 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #724 `Ca <- (Al<=0, Ba<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #741, #862 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #735 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #737 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #749 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #785, #794, #795, #797, #804, #820, #830, #872, #887 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #750 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #840 `Ca <- (Al<=0.3, Mg<=0.3, Si<=0, Type<=1) [RHS<=1]` | #787, #863 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #828 `Ca <- (K<=0.2, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #789, #790, #822 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #808 `Ca <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #847 `Ca <- (Ba<=1, ID<=1, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1036, #1040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1046 `Ba <- (ID<=3, Si<=0.2) [RHS<=2]` | #1090 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #1066, #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1070 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #1085, #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1073 `Ba <- (K<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1075, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1077 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.3) [RHS<=2]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1088 `Ba <- (Al<=0.3, Ca<=2, K<=0) [RHS<=2]` | #1084, #1107 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1092 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3) [RHS<=2]` | #1095 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1119 `Ba <- (Al<=0.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #1198 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1123 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #1159 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1136 `Ba <- (Al<=0.3, Na<=0, Type<=0) [RHS<=1]` | #1157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1138 `Ba <- (K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1172 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1139 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #1168, #1173, #1175 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #1147 `Ba <- (Al<=0, Ca<=1, Mg<=0.3) [RHS<=1]` | #1165, #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1155 `Ba <- (K<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1160 `Ba <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1158 `Ba <- (Ca<=0, Na<=0.3, Type<=3) [RHS<=1]` | #1161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1163 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #1205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1171 `Ba <- (Al<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1179 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1218 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #1221, #1227, #1228, #1238, #1239, #1242, #1253, #1257, #1275, #1277, #1278, #1279, #1301, #1304 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1220 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1222 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #1284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1273 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.3, Na<=0) [RHS<=0]` | #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1307 `Fe <- (Al<=0.3) [RHS<=1]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1365 `Fe <- (K<=0.1, Na<=0.3, Type<=2) [RHS<=0]` | #1318 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1337 `Fe <- (K<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #1319, #1372 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1321 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1326 `Fe <- (Mg<=0.3, Si<=0.3) [RHS<=0]` | #1323, #1344, #1345, #1346, #1352, #1362 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #1324 `Fe <- (Mg<=0.3, Na<=0) [RHS<=0]` | #1369 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1350 `Fe <- (Na<=0.3, Si<=0.1) [RHS<=0]` | #1339 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1347 `Fe <- (ID<=3, K<=0.3) [RHS<=0]` | #1353, #1360 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #1349 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #1370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1354 `Fe <- (Al<=0.2, Ca<=0, Type<=1) [RHS<=0]` | #1361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1426 `Type <- (Al<=0, Mg<=0.2, Si<=0.1) [RHS<=2]` | #1389, #1393, #1403, #1404, #1416, #1420, #1427 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1439 `Type <- (Ba<=1, ID<=3, Na<=0.3) [RHS<=1]` | #1432, #1451, #1452 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1445 `Type <- (Al<=0.3, ID<=3) [RHS<=1]` | #1442 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1461 `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]` | #1455, #1501 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1460 `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]` | #1456, #1500, #1505 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1457 `Type <- (ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1468, #1469, #1470 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1462, #1466, #1481, #1503, #1506 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #1479 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #1459, #1467, #1502 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #1476 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #1463, #1482, #1488 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1483, #1491, #1496 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #1473 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #1477, #1489 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475, #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1493 `Type <- (Ca<=1, ID<=3, K<=0, Mg<=0.2) [RHS<=0]` | #1498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1494 `Type <- (Al<=0.3, ID<=2, K<=0) [RHS<=0]` | #1499 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1040 | `Ba <- (Fe<=3) [RHS<=3]` | 630 |
| 1042 | `Ba <- (Type<=3) [RHS<=3]` | 362 |

Copertura: Cov(A→B) = 58.82%, Cov(B→A) = 100.00%; il minimo è 58.82%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1319 regole riduce il termine quadratico di circa **1.3 volte** ((1511/1319)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 996 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_5/soglia_3/rfd_potate_glass_22_5_soglia_3.csv`
