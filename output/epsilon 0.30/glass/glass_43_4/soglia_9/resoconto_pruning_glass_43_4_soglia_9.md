# Potatura semantica delle RFD — glass_43_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_43_4.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 6549 |
| RFD rimosse | 5099 |
| Riduzione | 43.8% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 6549 |
| Cluster con più di una RFD | 1200 |
| Cluster da una sola RFD | 5349 |
| RFD con donor set vuoto (non fuse) | 4899 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.16x |

## Lettura del risultato

La riduzione è 43.8% (5099 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1200 cluster fusi la copertura reciproca minima è 0.7006, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 4 regole; rappresentante scelta: #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10076 | `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | 3 | 133 | 0.1566 | 0.0000 | **rappresentante** |
| 10078 | `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | 3 | 139 | 0.1650 | 0.0432 | sbilanciata (somma distanze 0.1650 contro 0.1566) |
| 10142 | `Ba <- (K<=0.9, Na<=0.7, Si<=0.5, Type<=5) [RHS<=2]` | 4 | 131 | 0.1589 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #10142 ha 4 attributi LHS contro 3 di #10076, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 20 regole; rappresentante scelta: #6963 `Ca <- (Al<=0.9, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6859 | `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=4]` | 4 | 215 | 4.0556 | 0.2101 | sbilanciata (somma distanze 4.0556 contro 1.2528) |
| 6961 | `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=4]` | 4 | 241 | 2.1958 | 0.1020 | sbilanciata (somma distanze 2.1958 contro 1.2528) |
| 6963 | `Ca <- (Al<=0.9, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=4]` | 4 | 259 | 1.2528 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #6963 ha la somma di distanze minima (1.2528). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #6859 (4.0556). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #42, #44, #45 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #65, #67 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #69 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #79, #91 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #421 `Mg <- (Al<=0.9, Ca<=0, K<=0.2, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #254, #256, #257, #259, #261, #281, #287, #339, #340, #342, #343, #348, #425, #429, #467, #468, #483, #484 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.9 | #266 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #292, #317, #327 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #270 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #309, #318, #328 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #315 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #277 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #282 `Mg <- (Al<=0.2, Ca<=1, K<=0.1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #290 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #454 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #301, #312, #313, #385, #386 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #302 `Mg <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #382, #383, #384 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #451 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #307, #380, #480 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #311, #381, #390, #400, #477 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #481 `Mg <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #371 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #407 `Mg <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #435 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #592 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #493, #549, #588, #594, #609, #615, #671, #672 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #614, #650, #652 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #512 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #528, #545, #546 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #513 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #529, #547, #610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #541 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #516, #542, #642 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #523 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #651 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #667 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682, #720, #746, #758, #780 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.7 | #683 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1) [RHS<=0.7]` | #708 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #727, #754, #788 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #705 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0, Na<=0.3) [RHS<=0.7]` | #713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #750 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #721 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773, #774, #783, #791, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.7 | #782 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #828 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #946 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #883, #930 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #884, #971, #986, #1009, #1012, #1018 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #888 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #931 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #890 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #922, #984 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #891 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1) [RHS<=0.5]` | #893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #916 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #925 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #929 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.7, Si<=0.5) [RHS<=0.5]` | #932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1078 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1051, #1079 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1071 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1063, #1072, #1085 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1092 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #1148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1111 `Mg <- (ID<=2, K<=0, Si<=0.1) [RHS<=0.3]` | #1118, #1157, #1158, #1164 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1162 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #1117, #1150, #1154, #1179, #1180 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.3 | #1182 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #1119, #1159, #1160, #1175 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #1188 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1127, #1128, #1146 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #1151 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1155, #1166 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #1257 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #1189, #1190, #1191 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #1243 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #1229, #1230, #1241, #1242, #1246, #1267 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1350, #1365, #1367, #1383, #1384, #1464, #1483, #1511, #1526, #1538, #1540, #1620, #1640, #1659 | condizione ridondante × 14 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1479, #1527, #1637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1376, #1379, #1467, #1468, #1471, #1481, #1482, #1529, #1544, #1569, #1638 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1524, #1586, #1587 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1356, #1521, #1584 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1357, #1507, #1519 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1360, #1522 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1593 `Al <- (ID<=9, Mg<=0.2, Na<=0) [RHS<=0.9]` | #1361, #1663 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1405, #1430, #1455, #1491, #1498, #1559, #1568, #1648, #1654 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1366 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1375, #1426 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1386, #1400, #1421, #1493, #1502, #1604 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1369 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #1393, #1399, #1420, #1424, #1496, #1547, #1607 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1401, #1608 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372, #1436, #1489, #1610, #1657 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1469 `Al <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374, #1485, #1535 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1466 `Al <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1377, #1472, #1474, #1570 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1518 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #1378, #1465 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1389 `Al <- (Ca<=0, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=0.9]` | #1394, #1673 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1589, #1635 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1665 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1406, #1414, #1441, #1509, #1623 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1408, #1409, #1442, #1443, #1501, #1578, #1624, #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1410 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #1411, #1418, #1626, #1627, #1629 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1412, #1444, #1572, #1628, #1651, #1652 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1427, #1571 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1434 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #1548, #1575, #1598 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1612 `Al <- (ID<=7, K<=0.9, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #1439, #1658 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1453 `Al <- (Ca<=1, K<=0, Mg<=0.9, Si<=0.2) [RHS<=0.9]` | #1503 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1461 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #1590, #1636 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1542 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1470, #1486 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1473, #1484, #1585 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1476 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1615 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1506 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #1477, #1508 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1480 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1487 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1528, #1536, #1541 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1603 `Al <- (Ca<=1, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1505 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1512, #1677, #1678 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1553, #1554, #1557 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1539 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=0.9]` | #1531, #1565 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545, #1674 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1552, #1577 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1562 `Al <- (Ca<=1, ID<=9, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #1564, #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1588, #1649, #1670 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1594 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1611, #1613, #1671 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1614 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1679 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.8]` | #1823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1737 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #1680, #1681, #1682, #1760, #1773, #1788 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1695 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #1687, #1844 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1692, #1698, #1700, #1701, #1717, #1729, #1770, #1783, #1796, #1801, #1810, #1926 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1808 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1694, #1697, #1716 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1702, #1763, #1811, #1848, #1870 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1704 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #1732, #1887, #1888, #1905, #1907 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1891 `Al <- (ID<=7, K<=0.9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1705, #1714, #1715, #1722, #1723, #1733, #1735, #1736, #1762, #1790, #1791, #1894, #1895, #1897, #1912 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1896 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1712, #1724, #1734, #1792 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1881 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #1718, #1721, #1774, #1775, #1776, #1804, #1816, #1836, #1838, #1839, #1840, #1841, #1864, #1866, #1867, #1885 | condizione ridondante × 16 |
| RHS=Al, soglia 0.8 | #1720 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #1834 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1766 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #1725, #1831, #1925 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1728 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1853, #1916, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1742 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1842, #1900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1751 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #1803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1752 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1929, #1932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1764 `Al <- (Ba<=0, ID<=9, K<=0.3, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #1857 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1771 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #1777, #1787, #1789, #1835, #1861 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799, #1800 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1820 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #1852, #1915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1845, #1854, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1843 `Al <- (K<=0.3, Mg<=0.9, Si<=0, Type<=0) [RHS<=0.8]` | #1827, #1830 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1886, #1898, #1906 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1908 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #1934, #1935, #1937, #2006, #2028, #2034 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2012 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.7]` | #1945, #2016, #2023, #2041 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #1949, #2032, #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1954 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #1989, #2014, #2122, #2149, #2223 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #1955, #2054, #2081, #2142, #2148, #2169, #2194, #2206 | condizione ridondante × 8 |
| RHS=Al, soglia 0.7 | #1963 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1972, #1973, #1982, #2038, #2159, #2164, #2189, #2196, #2203 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2135 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #1964, #2114, #2147, #2168, #2191, #2192 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1969 `Al <- (Ca<=2, ID<=4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2163, #2195 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2108 `Al <- (ID<=9, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1992 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #1993, #2020, #2086, #2161 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2153 `Al <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1994, #2022, #2121 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2052, #2058, #2097, #2140, #2141, #2156, #2205, #2227 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2002 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #2222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2099 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2015 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2133 `Al <- (Ba<=0, ID<=9, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #2064, #2134, #2145, #2146, #2217, #2218 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2109, #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2103, #2107, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #2101, #2210 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2083, #2085, #2094, #2105, #2224, #2229 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #2100 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #2155 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2104 `Al <- (ID<=9, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #2157, #2158 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2160 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2331 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2234, #2332, #2340 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2448 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #2235, #2291, #2294, #2333, #2335, #2341 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2239 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2254, #2259, #2286, #2287, #2390, #2409, #2497, #2512 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #2370 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #2256, #2258, #2288 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2310, #2399, #2420, #2436, #2524, #2542 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2266, #2437, #2474, #2525, #2541 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2402 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2267, #2268, #2404, #2456, #2481, #2482 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2280 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2271, #2460, #2467, #2484, #2489, #2510 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2315, #2316, #2328, #2348, #2443, #2501, #2504 | condizione ridondante × 7 |
| RHS=Al, soglia 0.6 | #2297 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #2475, #2502, #2538 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2493 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2307, #2388 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2483 `Al <- (Ba<=0, ID<=6, Mg<=0, Na<=0.5, Si<=0.5) [RHS<=0.6]` | #2345, #2439, #2505, #2514 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2486 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2346, #2440, #2491, #2496 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2511 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #2347, #2353, #2389, #2442, #2494 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #2356 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #2354, #2391, #2529 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2408 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2407, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2633 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #2549, #2647 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2631 `Al <- (Ba<=0, Mg<=0.7, Na<=0.1, Si<=0, Type<=0) [RHS<=0.5]` | #2550 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2577, #2609 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2590, #2651, #2717, #2722, #2738, #2740 | condizione ridondante × 6 |
| RHS=Al, soglia 0.5 | #2580 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Si<=0.1) [RHS<=0.5]` | #2624, #2702, #2783 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2581 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #2662, #2769 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2586 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #2739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2587 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #2732, #2744 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2674 `Al <- (Ba<=0, Ca<=2, ID<=1, Na<=0.9, Si<=0.1) [RHS<=0.5]` | #2675, #2743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2705 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Mg<=0.1, Si<=0.4) [RHS<=0.5]` | #2781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3100, #3107, #3149, #3206, #3222, #3263, #3267 | condizione ridondante × 7 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3178, #3184, #3190 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3106 `Si <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.9]` | #3125, #3179, #3212, #3218, #3339, #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3292 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3112, #3123, #3124, #3269 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #3170 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3141, #3204, #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3145, #3174, #3211, #3257, #3264 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208, #3209 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3352 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #3589, #3600 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3354, #3366, #3501, #3533, #3621, #3632, #3634 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3355, #3431 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3371, #3375, #3607, #3610 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3388, #3395, #3429, #3430, #3462, #3465, #3468, #3469, #3499, #3508, #3618, #3627, #3629, #3631 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3391, #3392, #3393, #3394, #3396, #3399, #3400, #3404, #3453, #3483, #3491, #3530, #3550, #3555, #3559, #3591, #3596 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3480, #3489, #3490, #3548, #3563, #3592 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3456 `Si <- (Ba<=0, Ca<=1, ID<=2, K<=0.2, Na<=0.2) [RHS<=0.8]` | #3485, #3549, #3553, #3556 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3672 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #3673, #3681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3755 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #3756, #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3792, #3804, #3829 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3793 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.2, Na<=0.3) [RHS<=0.5]` | #3816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3965 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #3930, #3951, #3952, #3953, #3955, #3956, #3966, #3967, #3969, #3975, #3976, #3977, #3978, #3986, #3987, #3989, #3990, #3991, #3992, #3993, #3994 | condizione ridondante × 19; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3932, #3971, #3983, #3985, #4001, #4023 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #3933 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=3) [RHS<=0.9]` | #3935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3937, #3938, #3939, #3940, #3942, #3946, #3950, #3958, #3979, #3998, #3999, #4018, #4020, #4029 | condizione ridondante × 15 |
| RHS=K, soglia 0.9 | #4000 `K <- (Ca<=1, Na<=0.9, Si<=0.5, Type<=4) [RHS<=0.9]` | #3941, #3949, #3960, #4003, #4004, #4005, #4007, #4010, #4011, #4012, #4017, #4019 | sbilanciata × 12 |
| RHS=K, soglia 0.9 | #3984 `K <- (Al<=0.5, Ca<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3944, #3945 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3982 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #3947, #3961, #4025, #4028 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #4008 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #3948, #4013 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3964 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #3954, #3959, #3974, #4002, #4009, #4014 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3957 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #4022, #4027 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3962 `K <- (Ca<=0, Si<=0.9) [RHS<=0.9]` | #3968, #3981, #3996 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3963 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #3997 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3988 `K <- (Al<=0.5, Ca<=0, Mg<=0.7) [RHS<=0.9]` | #4015, #4016 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #4024 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #4026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4032 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #4280 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4033 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #4106 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4035, #4055, #4107, #4116, #4186, #4199, #4200, #4243 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4050, #4124, #4125, #4161 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4037, #4047, #4057, #4104, #4114, #4120, #4148, #4160, #4162, #4189 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4038, #4165, #4166, #4232, #4240, #4250, #4262 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4187 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #4039, #4052, #4112, #4118, #4119, #4121, #4154, #4159, #4188, #4190, #4227 | sbilanciata × 9; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4158 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #4040, #4049, #4108 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4086 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #4041, #4087, #4088, #4218, #4220, #4246, #4259 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4198 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4043, #4171, #4197, #4270 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4092, #4093, #4103, #4129, #4136, #4153, #4211, #4245, #4284 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4045, #4084, #4135, #4207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4076, #4208, #4236, #4237, #4239 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4169 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #4048, #4053, #4247 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4059, #4099, #4233, #4235, #4254, #4255, #4273 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4054, #4098, #4170 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4229 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #4058, #4079, #4080, #4083, #4172 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4082, #4113, #4115, #4157, #4167, #4173, #4176, #4178, #4179, #4192, #4206, #4224, #4225, #4226, #4228 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4062, #4117, #4147, #4155, #4163, #4175, #4181, #4182, #4183 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4102 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4064, #4100, #4141, #4142, #4244, #4278, #4281 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4065, #4101, #4130, #4202, #4275 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4138, #4174 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4068, #4069, #4095, #4139, #4193, #4251, #4260, #4274 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #4091 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #4070, #4269 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4223, #4266 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072, #4204 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4248 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4085 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.8]` | #4122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4090, #4140, #4144, #4151, #4210, #4212, #4219, #4267, #4268 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #4111 `K <- (Ca<=1, ID<=7, Si<=0.9) [RHS<=0.8]` | #4257 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4132, #4234 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4127 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #4133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4128 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #4216, #4256, #4263 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4156 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4238 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.8]` | #4164, #4168, #4231, #4249 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4185 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4180, #4184 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4209 `K <- (Al<=0.5, Ca<=0, Mg<=0.5) [RHS<=0.8]` | #4252, #4253 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4265 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4285, #4391, #4448, #4452 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4286, #4288, #4572 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4330, #4435 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4445 `K <- (Ca<=1, ID<=9, Si<=0.1) [RHS<=0.7]` | #4290, #4291, #4292, #4293, #4298, #4364, #4411, #4412, #4413, #4414, #4416, #4426, #4427, #4500, #4501, #4513, #4516, #4519, #4520, #4521, #4553, #4598, #4653, #4654 | condizione ridondante × 23; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4504, #4697, #4725 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4297, #4318, #4381, #4658, #4659, #4682, #4698, #4711, #4712 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4495 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4299, #4344, #4349, #4404, #4433, #4439, #4474, #4496, #4561, #4562, #4564, #4569, #4600, #4638, #4646, #4660, #4674, #4692 | condizione ridondante × 9; sbilanciata × 9 |
| RHS=K, soglia 0.7 | #4673 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4300, #4395, #4434, #4630, #4636 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4301, #4350, #4397, #4407, #4438, #4566, #4571, #4647, #4663, #4693 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4302, #4317, #4319, #4470, #4577 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4545 `K <- (Al<=0.3, Ca<=1, ID<=9, Si<=0.4) [RHS<=0.7]` | #4303, #4622 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4304, #4336, #4429, #4469, #4514, #4655, #4657 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4374, #4376, #4457, #4602 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4589, #4633, #4637 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4307 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #4456 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4308, #4329, #4432, #4455, #4479, #4494, #4563, #4568, #4581, #4603, #4699 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4326, #4337, #4388, #4473, #4502, #4586, #4612 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4316 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4320, #4343, #4362, #4401, #4461, #4481, #4634, #4642, #4644, #4649, #4667, #4668, #4680, #4681, #4695, #4722, #4735 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4321, #4325, #4370, #4421, #4526, #4528, #4559, #4606, #4631, #4640, #4656, #4676, #4702, #4704, #4714 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4360 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #4323, #4335, #4361, #4373, #4375, #4396, #4555, #4583, #4584, #4585, #4588, #4628, #4705, #4720, #4732 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4333 `K <- (Ba<=0, Fe<=0, ID<=5, Mg<=0.9, Si<=0.9) [RHS<=0.7]` | #4334, #4442, #4443 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4685 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #4339, #4340, #4625, #4686, #4690 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4372, #4617, #4626, #4687, #4689 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4351, #4573 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4346 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4366, #4499, #4524, #4529, #4557, #4567, #4570, #4575 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4352, #4365, #4390, #4523, #4565, #4574, #4576, #4607, #4664, #4716 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4547 `K <- (Ca<=0, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4348, #4402, #4498, #4609, #4700, #4701, #4719 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4354 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4385, #4462, #4488 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4487 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #4355, #4534, #4538 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4539 `K <- (Ba<=0, ID<=2, Si<=0.9, Type<=0) [RHS<=0.7]` | #4356, #4533, #4706 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4398, #4399, #4436, #4471, #4611, #4635, #4672, #4677 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4678 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4400, #4403, #4554 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4446, #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4643 `K <- (Al<=0.9, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4378, #4601, #4629, #4641 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4604 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4368, #4369, #4377 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4371, #4466, #4475, #4476, #4477, #4478, #4480, #4484, #4661, #4662, #4665, #4666 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4541 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=0.9) [RHS<=0.7]` | #4383, #4384, #4621 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4550, #4707 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4729 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #4387, #4505, #4613, #4724 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4444 `K <- (Ba<=0, Fe<=0, ID<=4, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4389, #4517 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4406 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4437, #4460, #4594, #4717 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4415 `K <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4431, #4579, #4615 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4419, #4459, #4483 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4424 `K <- (Ca<=1, ID<=6, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4508, #4509, #4590, #4650 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4652 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #4430, #4506, #4507, #4578, #4616 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4441 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4449 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #4453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4450 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #4454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4463 `K <- (Al<=0.9, Ba<=0, ID<=1) [RHS<=0.7]` | #4624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4465 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4491 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4558 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4497, #4525, #4591, #4592, #4593, #4595, #4596, #4639, #4670 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4727 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #4503 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4510, #4512, #4651 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4515 `K <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4597 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #4532, #4537, #4544 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4540, #4623 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4608 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #4632, #4694, #4718, #4734 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4691 `K <- (Al<=0.4, Ba<=0, Ca<=2, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4627 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5162 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4736, #4896, #4898, #5242, #5249 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5497 `K <- (Ca<=2, ID<=2, Na<=0.4) [RHS<=0.6]` | #4737, #5111, #5285, #5495 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4738 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #4757, #4760, #4806, #4841, #4908, #4969, #4995, #5123 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #4739 `K <- (Al<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #4910, #4915, #5106, #5114, #5115, #5117, #5165, #5289, #5302, #5405, #5413 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #4840, #4928, #5300 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4742, #4820, #4824, #4951, #5006, #5393 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5452 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5007, #5159, #5183, #5184, #5187, #5190, #5191, #5349 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #4775 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4744, #4869, #5369 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4918 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #4745, #4747, #4748, #4920, #5048, #5050, #5051, #5086, #5217, #5220, #5221, #5229, #5238, #5370, #5415, #5430 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4749 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4922, #5049 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #4750, #4752, #4921, #5053, #5054, #5089, #5224, #5225, #5228, #5371, #5372, #5411, #5428, #5429 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5386 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4751, #4800, #5052, #5087, #5097, #5226, #5283, #5341, #5426 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5384 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #4753, #4776, #5090, #5091 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #4754, #4756, #4974, #4998, #4999, #5014, #5101, #5105, #5118, #5122, #5129, #5215, #5338, #5476, #5477 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5132 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4755, #4768, #5489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4758, #4761, #4765, #4766, #4842, #4930, #4975, #5055, #5099 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4759, #4838, #4966, #4968, #4993, #5088, #5127, #5212, #5214, #5227, #5294, #5336, #5427 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5388 `K <- (Ca<=1, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #4762, #4764, #4778, #5098, #5102, #5216, #5218 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4767 `K <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4770 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.9) [RHS<=0.6]` | #4791, #4817, #4818, #4821, #5247, #5315, #5316, #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5239 `K <- (Ca<=1, Mg<=0.9, Na<=0) [RHS<=0.6]` | #4773, #4827, #4829, #4952, #5145, #5332, #5351, #5451 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5148 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4774, #5397 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4779 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #4777, #5131, #5385, #5416, #5486 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #4878 `K <- (Ba<=0, ID<=9, Si<=0) [RHS<=0.6]` | #4780, #4881, #4907, #5013, #5138, #5418, #5423, #5425 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5000, #5016, #5276, #5390, #5488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4809, #4810, #4845, #4847, #4852, #4868, #4891, #4894, #4900, #4904, #4960, #5033, #5196, #5257, #5311, #5314, #5320, #5323, #5324, #5368, #5379, #5401, #5420, #5421, #5449, #5450, #5468, #5471 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #4783 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4786, #5350 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #5170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4785 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #4859, #4961, #5025, #5077, #5188, #5453, #5470 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #4983, #5473 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #4958, #5031, #5352 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4953, #5009, #5262, #5458 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4863, #4885, #5019, #5250, #5267, #5304, #5305, #5306, #5342 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5396 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4794, #5022, #5173, #5237, #5251, #5272 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4939, #4964, #5012, #5499 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4799, #4925, #4965, #5219, #5230, #5282, #5291, #5292, #5293, #5335, #5478 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #4801, #4830, #4924, #4989, #5107 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4803 `K <- (Ca<=1, ID<=6, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #4835, #4927, #4994, #5125, #5134, #5231, #5482, #5492 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #5233 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4919 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.9) [RHS<=0.6]` | #4807, #4917, #5108, #5168, #5403 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4808 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #4945, #5079, #5194, #5260 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5268 `K <- (Al<=0.9, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4865, #4886, #5360 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5208 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #4816, #4948, #4956, #5003, #5200, #5357, #5461 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4823, #4950, #5005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4825 `K <- (Ba<=0, Fe<=0, ID<=5, Mg<=0.9, Si<=0.3) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4826 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #4834, #4926, #4990, #4996, #5073, #5075, #5133, #5169, #5232, #5325, #5483, #5485 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4828, #4855, #5149, #5457 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4831, #4832, #4833, #5104 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4836 `K <- (Al<=0.2, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4936 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #4837, #4909, #4970, #5116, #5126 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4843 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #5202, #5333 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4848 `K <- (Ca<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #4849, #4867, #5248, #5252, #5392, #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4861, #5081, #5142, #5171, #5193, #5273, #5431 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4854, #4887, #5082, #5144, #5174, #5203, #5204, #5205, #5206, #5358, #5443 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5281 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #4853, #4866, #4933, #4935, #5021, #5084, #5146, #5172, #5236, #5270, #5395, #5432 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5042, #5043, #5182, #5345, #5346, #5442, #5445 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #4954, #5030, #5062, #5326, #5353, #5444 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5177, #5436, #5438, #5463 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4897 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #4862, #5018, #5271, #5307 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4870 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #4914, #5375 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4871 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #4913, #5284, #5408 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5015, #5266 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4981, #5366 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4889 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.6]` | #5041, #5269, #5359 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4890 `K <- (Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5446 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #4892, #5181, #5192, #5441 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #4893, #5010, #5036, #5037, #5039, #5040, #5045, #5046, #5061, #5063, #5064, #5066, #5067, #5185, #5343, #5348, #5361, #5364, #5365 | condizione ridondante × 19 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #4895, #5044, #5060, #5068, #5141, #5347, #5362, #5363 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254, #5264 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5245 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #4902, #4949, #4962, #5065, #5070, #5072, #5143, #5158, #5258, #5277, #5312, #5318, #5321, #5378, #5381, #5456 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5029 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #4976, #5023, #5071 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5484 `K <- (Ba<=1, ID<=3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4911, #5136, #5491 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5234, #5412 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4931 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4942 `K <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.6]` | #5490 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4955 `K <- (Al<=0.2, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4982, #5058 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4988 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4967, #5001, #5092, #5213, #5223, #5295, #5337 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4971, #4972, #4973, #5119, #5120, #5121 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5253 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #4977, #5419 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5460 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #4978, #5433 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4985 `K <- (Ca<=1, ID<=5, Na<=0.9, Si<=0.3) [RHS<=0.6]` | #5140, #5339, #5340, #5356, #5417, #5479 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5331 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #5008, #5255 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5195 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #5038, #5179, #5344, #5439, #5465 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #5164, #5279 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #5083, #5197 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5095 `K <- (Ba<=1, ID<=3, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=0.6]` | #5287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5100 `K <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5265, #5481 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5155 `K <- (Ba<=1, Mg<=0.2, Na<=0.4, Si<=0) [RHS<=0.6]` | #5156, #5256, #5310, #5313, #5319, #5377, #5380, #5422, #5467, #5469, #5475 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5160 `K <- (Ca<=2, Mg<=0.9, Si<=0) [RHS<=0.6]` | #5400, #5424 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5161 `K <- (Ca<=0, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5201, #5240, #5280, #5448 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5459 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5178 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5297 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9, Na<=0.3) [RHS<=0.6]` | #5211, #5222, #5296 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5261, #5263 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5404, #5410 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5464 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5500 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #5546, #5747 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5525, #5557, #5558, #5590, #5597, #5600, #5626, #5633, #5693, #5706, #5723, #5732, #5740 | condizione ridondante × 13 |
| RHS=K, soglia 0.5 | #5502 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #5510, #5559, #5592, #5608, #5724, #5741 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #5503 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #5606, #5660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5562 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.5]` | #5505, #5507, #5540, #5541, #5574, #5576, #5577, #5593, #5604, #5605, #5612, #5613, #5623, #5625, #5686, #5687, #5729, #5730, #5731, #5752, #5753 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.5 | #5537 `K <- (Al<=0.1, Ba<=0, ID<=8, Mg<=0.9, Na<=0.2) [RHS<=0.5]` | #5509, #5603, #5624, #5628, #5689 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5738 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5511, #5544, #5561, #5621, #5629, #5640, #5642, #5682, #5692, #5704, #5710, #5711, #5715, #5737 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=K, soglia 0.5 | #5528 `K <- (Ca<=1, ID<=8, Mg<=0.9, Na<=0) [RHS<=0.5]` | #5512, #5534, #5560, #5595, #5599, #5601, #5602, #5620, #5639, #5643, #5709, #5712, #5714, #5739, #5743 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #5536 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #5513, #5543, #5680, #5685 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5630, #5705, #5707, #5716, #5733 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5535, #5596, #5679 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5754 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #5794, #5852, #5858, #5914, #5917 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #5755 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #5756, #5817, #5833, #5909, #5913 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5765, #5804, #5915 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #5769 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5837, #5867, #5902 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #5929 `K <- (Al<=0, ID<=3, Na<=0.5) [RHS<=0.3]` | #5964, #5965, #5976, #5982, #5986, #5987, #5991, #6001, #6044, #6056, #6060 | condizione ridondante × 11 |
| RHS=K, soglia 0.3 | #5930 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #5946, #5960, #5983 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5933, #5938, #5939, #5955, #5956, #5967, #5989, #6035, #6037, #6043, #6047, #6048, #6053, #6054, #6055 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5950 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #5969, #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #6050 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.3]` | #5966 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #6061 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #6079, #6152, #6156, #6157, #6158, #6266, #6275 | condizione ridondante × 7 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6073, #6113, #6238, #6245, #6256, #6268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6166 `K <- (Ca<=2, ID<=9, Na<=0, Si<=0.3, Type<=0) [RHS<=0.2]` | #6276, #6280, #6281, #6282 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.1 | #6331 `K <- (Ca<=2, ID<=1, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #6374, #6384, #6394 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6462, #6463, #6467, #6468, #6469 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 9 | #6466 `Ca <- (Mg<=0.9, Si<=0.9) [RHS<=9]` | #6461, #6464 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #6471 `Ca <- (Na<=0.6) [RHS<=8]` | #6474 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #6477 `Ca <- (Na<=0.9, Type<=2) [RHS<=8]` | #6476, #6479, #6482, #6483 | sbilanciata × 4 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6519 `Ca <- (ID<=9, K<=0.3) [RHS<=7]` | #6484, #6485, #6486, #6487, #6489, #6507 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6532 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #6488, #6490, #6516, #6524, #6530, #6540 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #6542 `Ca <- (Al<=0.2, Mg<=0.9) [RHS<=7]` | #6491 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6492, #6523, #6528, #6539, #6541 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6494 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #6522, #6533 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6495, #6497 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6498 `Ca <- (Ba<=1, K<=0.8, Si<=0.9) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6500 `Ca <- (ID<=5) [RHS<=7]` | #6506 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6520 `Ca <- (Al<=0.2, ID<=9, K<=0.4) [RHS<=7]` | #6501 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6514 `Ca <- (Al<=0.8, Na<=0.3, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6527 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #6510 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6531 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #6511 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6517 `Ca <- (Al<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6515, #6518 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6526 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #6535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6536 `Ca <- (Al<=0.3, Na<=0.2) [RHS<=7]` | #6537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6543 `Ca <- (ID<=4, Si<=0.4) [RHS<=6]` | #6573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571, #6603 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6587 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.6) [RHS<=6]` | #6545, #6599, #6600, #6601, #6607, #6631, #6632, #6633 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547, #6549, #6565, #6572, #6593, #6609, #6623 | condizione ridondante × 7 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6550, #6604 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6551 `Ca <- (Al<=0.9, K<=0.3, Si<=0.1) [RHS<=6]` | #6552, #6556 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6567 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2) [RHS<=6]` | #6554, #6586, #6634 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6557 `Ca <- (Mg<=0.9, Na<=0.3) [RHS<=6]` | #6597 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6588 `Ca <- (ID<=9, Mg<=0.9) [RHS<=6]` | #6558, #6559, #6630 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6560, #6598, #6608, #6610, #6613, #6614, #6615, #6624 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6581 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #6561, #6569, #6605 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #6566 `Ca <- (ID<=4, Na<=0.9) [RHS<=6]` | #6574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6582 `Ca <- (Al<=0.9, ID<=9, Si<=0.4) [RHS<=6]` | #6583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6585 `Ca <- (Ba<=0, Na<=0.6, Si<=0.9) [RHS<=6]` | #6594, #6595, #6596, #6617, #6618 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6611 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.9) [RHS<=6]` | #6612, #6627, #6628 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6622 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #6626 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6636, #6695, #6734, #6770, #6804 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6689 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #6637, #6737 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638, #6807 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6796 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #6639, #6740, #6797 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640, #6808 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6738 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #6641, #6823 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6644, #6650, #6673, #6717, #6720, #6753, #6763, #6789, #6830 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #6645 `Ca <- (Al<=0.3, Na<=0.1, Si<=0.9) [RHS<=5]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646, #6676, #6721, #6793, #6833 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6647, #6657, #6686, #6694, #6710, #6712, #6769 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6809 `Ca <- (Al<=0, Si<=0.3) [RHS<=5]` | #6649 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6652 `Ca <- (Al<=0.9, Mg<=0.9, Na<=0.3) [RHS<=5]` | #6667, #6743, #6744, #6745 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6653, #6654, #6664, #6671, #6748, #6750, #6826, #6827, #6828 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6792 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #6665, #6677, #6683, #6685, #6706, #6731, #6742, #6759, #6760, #6771, #6778, #6781, #6783, #6784, #6785, #6788, #6794, #6801, #6802, #6825 | condizione ridondante × 12; sbilanciata × 8 |
| RHS=Ca, soglia 5 | #6786 `Ca <- (K<=0.9, Na<=0.6, Si<=0.2) [RHS<=5]` | #6666, #6674, #6684, #6718, #6754, #6758, #6764, #6768, #6777, #6831 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 5 | #6668 `Ca <- (ID<=9, K<=0.5, Si<=0.2) [RHS<=5]` | #6723, #6821 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6724 `Ca <- (Al<=0.6, ID<=9, Si<=0.3) [RHS<=5]` | #6669, #6824 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6705 `Ca <- (ID<=9, K<=0.1) [RHS<=5]` | #6670, #6715, #6732, #6747, #6782 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6672 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6752, #6762 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751, #6761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6680, #6681, #6755, #6756, #6765, #6766 | sbilanciata × 6 |
| RHS=Ca, soglia 5 | #6790 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #6682, #6757, #6767 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6696 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #6691 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6692, #6728, #6729, #6811 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6739, #6806 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6711 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #6714, #6779, #6787, #6832 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6713 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #6780 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6727 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #6725, #6726 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6730, #6774, #6795 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6803 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #6810 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6813, #6814, #6816 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6838 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #6835, #6845, #6856, #6872, #6904, #6936, #6957, #6966, #6967, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6839 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #6865, #6943 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6905 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #6840, #6968, #7017 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6988 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #6842 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #6870, #6969, #7002 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6844 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=4]` | #6855 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6963 `Ca <- (Al<=0.9, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6846, #6848, #6857, #6858, #6859, #6860, #6885, #6886, #6899, #6915, #6919, #6933, #6938, #6939, #6952, #6961, #6985, #6987, #7009 | sbilanciata × 11; condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6895, #6896, #6898, #6940, #6953, #6962, #6976, #6977, #6980, #7003, #7004, #7006 | condizione ridondante × 13 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6887 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #6852, #6861, #6878, #6903, #6906, #6941, #6959, #6965, #6970 | condizione ridondante × 9 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956, #6974, #7018 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6862 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #6907, #6949 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6863 `Ca <- (Al<=0.2, K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6867, #6877, #6920 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6875 `Ca <- (Al<=0.1, Ba<=0, Na<=0.9, Si<=0.5, Type<=2) [RHS<=4]` | #6866, #7013 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6869, #6883, #6910, #6911, #6913, #6975 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6992 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #6873, #6909, #6912 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6889, #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6879 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #6922, #6944, #6945, #6964 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6880 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #6960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6890 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=4]` | #6897, #7005, #7008 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6891 `Ca <- (K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6908, #6932 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6946 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.5, Type<=0) [RHS<=4]` | #6914 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6917, #6918, #6937 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923, #7012 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6924 `Ca <- (ID<=9, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6930 `Ca <- (Al<=0.1, ID<=7, Si<=0.9, Type<=0) [RHS<=4]` | #6981, #6996 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6942 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #7010 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6955, #6979, #6990, #6991 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000, #7001 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6982 `Ca <- (Al<=0.2, ID<=9, K<=0.3, Si<=0.9) [RHS<=4]` | #6997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7021 `Ca <- (Al<=0, ID<=9, Na<=0.9) [RHS<=3]` | #7192, #7352 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7022, #7075, #7316 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7026 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.8, Na<=0.2) [RHS<=3]` | #7023, #7089 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7024 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=3]` | #7027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7025 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7029, #7388 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7161 `Ca <- (K<=0.9, Mg<=0.9, Na<=0) [RHS<=3]` | #7028, #7040, #7213, #7277, #7331, #7335, #7347, #7378, #7422, #7486 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7031, #7064, #7069, #7071, #7072, #7231, #7322, #7439, #7468 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7033 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #7193, #7396 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7035 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #7054, #7461 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7036, #7324, #7339, #7417 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7037 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7146, #7147, #7202 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7038 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7220, #7340, #7344, #7418 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7077, #7081, #7083, #7127, #7169, #7360, #7365, #7371, #7476 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7042, #7070, #7160, #7271, #7274, #7336, #7376, #7380, #7423, #7424, #7425, #7471 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7045, #7046, #7047, #7094, #7095, #7167, #7170, #7173, #7174, #7175, #7177, #7194, #7227, #7253, #7254, #7255, #7264, #7278, #7280, #7297, #7298, #7299, #7408, #7410, #7474 | condizione ridondante × 16; sbilanciata × 9 |
| RHS=Ca, soglia 3 | #7412 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #7048, #7074, #7176, #7252, #7284, #7368, #7470 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7409 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7049, #7068, #7171, #7172, #7464 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7055, #7261, #7295 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7051 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #7052, #7118, #7120 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7058, #7124, #7267, #7293, #7294, #7385, #7401, #7404, #7406 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7265, #7395 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7059 `Ca <- (ID<=3, K<=0.9, Si<=0.3) [RHS<=3]` | #7125, #7292, #7383 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7122, #7269, #7287 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7061, #7346, #7361, #7370, #7445 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7107, #7108, #7211, #7218, #7326, #7328, #7333, #7334, #7375 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7096, #7354, #7381, #7390 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7119, #7142, #7235, #7236, #7239, #7273, #7288, #7289, #7290 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7066 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=3]` | #7311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7067, #7164, #7165, #7166, #7242, #7244, #7247, #7305, #7308, #7309, #7310, #7312, #7313, #7314, #7414, #7431, #7432, #7436, #7472 | condizione ridondante × 16; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7467 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #7073, #7178, #7279, #7285, #7387, #7443, #7465 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7082 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #7076, #7078, #7079, #7163, #7367 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7300 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.2, Type<=4) [RHS<=3]` | #7080, #7181, #7183, #7369, #7462 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7084 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #7086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7085 `Ca <- (Al<=0.4, K<=0, Na<=0.9, Si<=0.5) [RHS<=3]` | #7214 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7343 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #7087, #7148, #7482 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7150 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #7091 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7156 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #7092, #7430 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7420 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=0.9) [RHS<=3]` | #7093, #7168, #7325, #7329, #7330, #7359, #7479 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7097, #7145, #7215, #7315, #7441 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7098, #7478 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7100, #7184, #7384, #7392 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7216, #7217 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7263 `Ca <- (ID<=9, K<=0.3, Na<=0) [RHS<=3]` | #7103, #7460, #7487 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7134 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #7104, #7210, #7332, #7379 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209, #7327 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225, #7448 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7485 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #7113, #7223, #7272, #7338, #7350 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7259 `Ca <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7116, #7455 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7238, #7266, #7398, #7399, #7402, #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7121 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #7258, #7260 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7453 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.3) [RHS<=3]` | #7123, #7454 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7126, #7226, #7229, #7248, #7249, #7250, #7251, #7256, #7302, #7317, #7318, #7319, #7321, #7323, #7413, #7415, #7433, #7435, #7437, #7477 | condizione ridondante × 13; sbilanciata × 7 |
| RHS=Ca, soglia 3 | #7129 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #7159, #7429 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7130 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #7139, #7140, #7141, #7349 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7135 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #7137, #7212 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7138, #7203, #7204, #7450 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7201 `Ca <- (Al<=0.3, K<=0.9, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7144, #7219 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7153 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=1) [RHS<=3]` | #7149, #7257 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7151, #7221, #7363 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7158 `Ca <- (Al<=0.9, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7179, #7180, #7186, #7187, #7232, #7233, #7241, #7243, #7245, #7246, #7281, #7282, #7283, #7296, #7304, #7306, #7307, #7320, #7416, #7440, #7442, #7444, #7473, #7475 | condizione ridondante × 19; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7182, #7185, #7364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7270, #7397, #7405, #7407 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7205, #7206, #7207, #7351, #7449, #7451 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7362 `Ca <- (Al<=0.4, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7208 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7234 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7237 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7268 `Ca <- (Al<=0.2, ID<=9, Si<=0.5, Type<=0) [RHS<=3]` | #7400, #7403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7275 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7393 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7291 `Ca <- (ID<=9, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #7452 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7366 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7696, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7496 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #7495, #7906 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497, #7557, #7683, #7706, #7719, #8073, #8150 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7498 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #7947, #8152 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7499 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7607, #7608, #7609, #7959, #7960, #7961, #8056 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7911 `Ca <- (Al<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7500, #7851, #8193 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7919 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #7501, #7505, #7526, #7579, #7678, #7731, #7831, #7853, #7903, #7905, #7915, #7916, #7971, #8059, #8198, #8283, #8288, #8290 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7502, #7564 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7503 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7783 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7504, #7576, #7789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7506, #7575, #7707, #7725, #7733, #7784, #7791, #7825, #7830, #7857, #7861, #7865, #7899, #7946, #8058, #8135, #8195, #8201, #8202, #8273 | condizione ridondante × 20 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7507, #7508, #7511, #7514, #7516, #7523, #7659, #7661, #7663, #7838, #7841, #8061, #8171, #8224, #8230, #8248, #8255, #8257, #8305, #8306 | condizione ridondante × 15; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #7931 `Ca <- (ID<=9, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #7509, #7595, #7596, #7597, #7601, #7645, #7651, #7754, #7755, #7820, #7832, #7926, #7928, #7929, #7932, #8089, #8090, #8091, #8092, #8093, #8095, #8147, #8173, #8181 | condizione ridondante × 16; sbilanciata × 8 |
| RHS=Ca, soglia 2 | #7649 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7510, #7599, #8038 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7668 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7753, #8060, #8176, #8241 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7646 `Ca <- (Al<=0.1, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #7513, #8036, #8233, #8247 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8103 `Ca <- (Al<=0, ID<=9, Si<=0.1) [RHS<=2]` | #7515, #7598, #7642, #7667, #8005, #8030, #8034, #8035, #8242, #8293, #8294 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #7554 `Ca <- (ID<=9, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #7519, #7665, #8186 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7524, #7880, #8174, #8239 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7818 `Ca <- (Fe<=0, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7531, #7532, #7618 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7870 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #7533, #7634, #7658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8298 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7534, #7535 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7536, #7537, #7547, #7622, #7636, #7653, #7780, #7793, #7794, #7843, #7876, #8000, #8006, #8019, #8115, #8199, #8304 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7538, #7888, #8185, #8300 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #8001, #8009, #8010, #8042 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7914 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7542, #7631, #7869, #8216, #8285 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7543 `Ca <- (Al<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7815 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #7545, #8012 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7549 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #7801, #7918 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7551 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #7664 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7553 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=0.9) [RHS<=2]` | #8062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7558, #7671, #7805, #7974, #7981 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7814 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7560, #7563, #7703, #7977, #8007, #8076 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7976 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #7570, #7603, #8314 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7566, #7700, #7716, #7773, #8114 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7567 `Ca <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #8161 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7774 `Ca <- (Al<=0.7, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #7568, #7582, #7782, #8149, #8162 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7569, #7573, #7577, #7602, #7605, #7694, #7893, #7953, #8050, #8054, #8120, #8154, #8166, #8270 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8215 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7572, #7583, #7724, #7770, #8258 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7955 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #7574, #8159 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7580 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7677, #7688, #7689, #7735, #7737, #7759, #7958, #8074, #8158, #8308, #8313 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7586, #7587, #7589, #7606, #7610, #7612, #7614, #7615, #7672, #7684, #7686, #7734, #7736, #7740, #7764, #7765, #7855, #7864, #7942, #7948, #7967, #7968, #7970, #8118, #8121, #8122, #8126, #8131, #8165, #8170, #8203, #8208, #8209, #8262, #8271 | condizione ridondante × 33; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7588, #7685, #7739, #7742, #7766, #8123, #8206, #8266 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #8172 `Ca <- (ID<=6, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7590, #7756 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7890 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #7591, #7592, #7593, #7662, #7846, #7872, #7873, #7874, #8175, #8177, #8226, #8231, #8250, #8302, #8307 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7594, #7933, #8184 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8180 `Ca <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600, #7652, #7999 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7604, #8051, #8055, #8057 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7611, #7613, #7826, #7902, #7966, #7969 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7623 `Ca <- (Al<=0.9, K<=0.1, Na<=0, Si<=0.4, Type<=1) [RHS<=2]` | #8046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7804 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #7625, #7628, #8197 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7808 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7626, #8041 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7796 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #7632, #7800 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7633 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #7638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7670 `Ca <- (Al<=0.9, K<=0, Mg<=0.2, Na<=0.7, Si<=0.3) [RHS<=2]` | #7635, #7674, #8311 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8020 `Ca <- (K<=0, Na<=0.1, Si<=0.9, Type<=0) [RHS<=2]` | #7637 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7641 `Ca <- (Al<=0.7, ID<=9, Mg<=0, Na<=0.9) [RHS<=2]` | #7640, #7837, #7988 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7643, #7836, #7891, #7927, #7986, #8088, #8104, #8106, #8116, #8235, #8254 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7654, #7840, #7987, #8031, #8148 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #8039, #8096, #8146 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7650 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8094 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7669 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #7656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7657, #8004, #8013 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8229 `Ca <- (Al<=0.5, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #7660, #8252, #8321 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #7666, #7886, #8037, #8240 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7692 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7673, #7675, #7679, #7681, #7682, #7687, #7690, #7693, #7695, #7741, #7763, #7768, #7769, #8124 | sbilanciata × 10; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7676, #8023, #8317 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7680, #7785, #8167, #8169 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7691, #7786, #7854, #7863, #8267 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8188 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #7699, #7772, #7787, #7938, #7940, #7963 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #7701, #7705, #8112, #8113, #8130, #8200 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718, #7720, #8151 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8029, #8075, #8087, #8315 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #8276 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.9, Si<=0.3) [RHS<=2]` | #7710 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #7975, #8282 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7913 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #7717, #7727 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8220 `Ca <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7722, #7723, #7771, #7923, #7924, #8222, #8260, #8318, #8319 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8284 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #7860, #8291 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8214 `Ca <- (Al<=0.8, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=2]` | #7728 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8139 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729, #7895, #8274 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7850 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7738, #8026, #8268, #8269, #8316 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7833 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #7744, #7817 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7746, #7748, #7985 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #7749, #7750, #7751, #7760, #7761, #7762, #8107, #8109, #8110, #8117, #8119, #8127, #8128, #8132, #8133, #8134, #8137 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #7752, #7767, #8129, #8136 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7775 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #7776, #8052, #8053 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7852 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7777, #7779, #8153, #8164, #8264 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7778, #7790, #8125, #8204, #8205, #8207, #8263, #8265 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #7788, #7964, #7965, #8275, #8278, #8279 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7809 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #7806, #7945, #7951, #7973, #8156, #8160 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7807, #7944, #7952, #7954, #8078, #8157, #8163 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7828 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7829 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #8210 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8069 `Ca <- (Ba<=0, ID<=9, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #7839, #7908, #7989, #7990, #7991, #7992, #7995, #7997, #8070, #8071 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8141 `Ca <- (ID<=9, K<=0.1, Na<=0.1) [RHS<=2]` | #7844, #7845, #7878 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7867 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #8221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7868 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #8024 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #7881, #8301 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7887 `Ca <- (Al<=0.1, ID<=4, Na<=0.3, Si<=0.7) [RHS<=2]` | #7889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8065 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #7920, #7925, #8016, #8236, #8259 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7983 `Ca <- (Al<=0.9, Ba<=0, Mg<=0, Si<=0.2) [RHS<=2]` | #7921 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8237 `Ca <- (Ba<=0, K<=0.4, Mg<=0, Si<=0.1) [RHS<=2]` | #7922 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7930 `Ca <- (ID<=3, K<=0.6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8145 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8187 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #7937, #7956 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8086 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #7939, #7957, #8320 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7962 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=2]` | #7941, #8168 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7950 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.9, Si<=0.2) [RHS<=2]` | #7943, #7972 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7984 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8068 `Ca <- (Ba<=0, ID<=7, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7996, #7998 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8083 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #8027, #8028, #8082, #8084, #8309 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8032 `Ca <- (Al<=0.4, ID<=9, K<=0, Na<=0.9) [RHS<=2]` | #8246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8043 `Ca <- (Ba<=0, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #8047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8063 `Ca <- (ID<=4, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #8256 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8194 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.9, Type<=0) [RHS<=2]` | #8218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8232 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Si<=0.4) [RHS<=2]` | #8227, #8234, #8249 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8325 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8589, #8786, #8945, #8947, #9124, #9188, #9340, #9341, #9428, #9466, #9468 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9117, #9151 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9129 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8329 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #8942, #9153 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8452, #8701 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8705 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8331, #8453, #8670, #8672, #9254 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8354 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8332, #8356, #8362, #8671, #8704, #9025 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #8383, #8412, #8414, #8455, #8597, #8619, #9021, #9039, #9044, #9295 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8607 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8334, #8519, #9059 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9078 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #8335, #8509, #8518, #9390 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8336, #8364, #8429, #8431, #8494, #8511, #8513, #8595, #9018, #9045, #9062, #9064, #9242, #9384, #9392, #9393 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8337, #8338, #8456, #8459, #8596, #8623, #8625, #8667, #8685, #9002, #9019 | sbilanciata × 6; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9389 `Ca <- (Al<=0.3, ID<=9, K<=0.1, Si<=0.1) [RHS<=1]` | #8339, #8341, #8349, #8350, #8355, #8460, #8507, #8651, #8703, #8706, #8978, #8985, #8992, #9020, #9027, #9072 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9087 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #8340, #8365, #8427, #8462, #8505, #8515, #8516, #8567, #8578, #8608, #8613, #9053, #9067, #9195, #9222, #9255, #9375, #9385 | condizione ridondante × 18 |
| RHS=Ca, soglia 1 | #8342 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8353, #8592, #9013 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9292 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #8343, #8359, #8397, #8554, #8642, #8646, #8800, #8801, #8880, #8881, #8885, #8907, #8912, #8913, #8917, #8919, #8982, #8987, #9016, #9017, #9076, #9099, #9273, #9329, #9350, #9411, #9457 | condizione ridondante × 27 |
| RHS=Ca, soglia 1 | #8348 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #8344, #8346, #8352, #8358, #8360, #8361, #8604, #8983, #9042, #9043 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8345 `Ca <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=1]` | #9296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8351 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #8454, #8458, #8598, #8644, #8648, #8660 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8357 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=1]` | #8375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9380 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #8363, #8499, #8512, #9374 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8374, #8418, #8420 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8376 `Ca <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=1]` | #8416, #9024 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8415, #9040 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8378 `Ca <- (Al<=0.8, Ba<=0, ID<=7, Mg<=0, Si<=0.3) [RHS<=1]` | #8547, #9311 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8437 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8380, #8403, #8517, #9077, #9170, #9175, #9178, #9372 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8381 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8385, #8399, #8405, #8419, #8422, #9361, #9364 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9240 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #8382, #8433, #9029, #9172, #9243, #9373 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8693 `Ca <- (Al<=0.8, ID<=4, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8384, #8700 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9022 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #8386, #8417, #9026 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8387, #8980, #9261 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390, #8439, #8652, #8988, #8994, #9106 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8392, #9256, #9257 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8971 `Ca <- (Fe<=0, ID<=1, K<=0.9, Na<=0.7, Si<=0.9) [RHS<=1]` | #8393, #8970, #8972, #8975, #9084, #9085, #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9032 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8394, #8401, #8410 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9028 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #8395, #8398, #8400, #8593 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9014 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8600, #9038 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9033 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.1, Si<=0.7) [RHS<=1]` | #8402, #8508 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #8404, #8413, #8602, #9233, #9234, #9332, #9334, #9338, #9339 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #9036 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8406, #8599 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9034 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8408, #9331, #9337, #9362, #9363 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8601 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8409, #8421, #8603, #9368 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9052 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #8424, #9480 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8425 `Ca <- (Al<=0.3, Ba<=0, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #8806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8426 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #8428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8611, #9098, #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8435 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8617, #9073, #9180, #9327, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8438 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #8498, #9176 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9003 `Ca <- (ID<=6, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8441, #8442, #8979, #8997, #9004, #9088 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8443, #8643, #8645, #8647, #8653, #8977, #8984, #8986 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8627 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8444, #8635, #8663, #8711 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8640 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.8) [RHS<=1]` | #8445, #8446, #8449, #8633, #8634, #8636, #8637, #8657, #8668, #9091 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8447, #8626, #8656, #8993, #8996, #9000, #9008 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9005 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8448, #8638 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8457, #8650 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8464 `Ca <- (ID<=8, K<=0.9, Mg<=0, Si<=0.1) [RHS<=1]` | #8465, #8675, #8686, #8695 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8468 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #8696, #9230, #9320 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8469 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #8699, #9343 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8470 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=0.9) [RHS<=1]` | #9108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8473, #8481, #8491, #8492, #8714, #8867, #9055, #9220 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #8484, #9203, #9404 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8959 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #8477, #8781 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8478 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #9148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8479 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #8719, #8727, #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9419 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #8482, #8483, #8725 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8754 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #8485, #8486, #8544, #8732, #8733, #8749, #8895 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8488, #8735, #8736, #8894, #8896 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #8746, #8779, #8897, #9135, #9163, #9164, #9219, #9314, #9315, #9316, #9317, #9467, #9470, #9471 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #9381 `Ca <- (Al<=0.2, ID<=9, K<=0, Si<=0.7) [RHS<=1]` | #8495, #8682, #9009, #9386 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8504 `Ca <- (Al<=0.2, ID<=9, K<=0, Na<=0.3, Si<=0.9) [RHS<=1]` | #8496, #8503, #8506 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9065 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #8497, #9068, #9328, #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8500 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8502, #8520, #9010, #9264 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9396 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #8501, #8510, #8521, #9263 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9382 `Ca <- (Al<=0.8, ID<=1, K<=0.3, Si<=0.9) [RHS<=1]` | #8522, #8523, #8524, #8525, #8621, #8680, #9007, #9095, #9107, #9231, #9265, #9278, #9321, #9394, #9397, #9398 | condizione ridondante × 9; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8830 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527, #8530, #8814, #8815, #8820, #8828, #8853 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8809, #8821, #8839, #8855, #8864, #9123, #9207, #9209, #9302, #9349, #9408, #9409 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8534, #8535, #8826, #8852, #8854, #8865 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9213 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #8531, #8831, #9214 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8532 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=0.9, Type<=1) [RHS<=1]` | #8533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8557 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=1]` | #8536, #8543, #8808, #8835, #9205, #9346, #9417 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8858 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.5) [RHS<=1]` | #8537, #8538, #8539, #8840, #8841, #8856 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8819 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=1]` | #8540, #8541, #8545 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8863 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=1]` | #8542 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9434 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #8546, #8798, #8911, #8918 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8787 `Ca <- (Al<=0.8, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8548, #8799 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #9244, #9309, #9310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8789 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8550, #8876, #8908, #8909, #9460 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8553 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8797, #8887, #8906, #8915 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8556, #8573, #8575, #8580, #8721, #8729, #9083, #9183, #9185, #9186, #9403, #9463 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8558 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #8562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9050 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #8559, #8712, #8718, #8726, #8774, #8775, #8842, #9160, #9162, #9412, #9423, #9446 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8560 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8561, #8565, #9154, #9418 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #9080 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #8563, #8859, #9149, #9217, #9402 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8574, #8576, #8579, #8585, #8586, #9413 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #9189 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #8577, #8584, #9288 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9031 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=1]` | #8594 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9371 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8605 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8614 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #8616, #9015 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8615 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9030, #9103, #9179, #9297 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8622 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1]` | #8630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8628 `Ca <- (ID<=5, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8692 `Ca <- (Al<=0.7, ID<=4, K<=0.9, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8629, #8664, #9001 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8639, #8661, #8662, #8665, #8666, #8669, #8673, #8688, #8690, #8698, #9090 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8641, #8655 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8649 `Ca <- (Al<=0.8, ID<=4, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8658, #8674 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8654 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8676 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=0.9, Si<=0.6) [RHS<=1]` | #8683, #8702 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9378 `Ca <- (Al<=0.3, ID<=9, K<=0, Si<=0.3) [RHS<=1]` | #8677 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9383 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #8681, #9387 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8708 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0, Si<=0.4) [RHS<=1]` | #8697, #8709 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9291 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #8710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8720, #8740, #8893, #8960, #9462, #9465 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8717 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #9400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8724, #8731, #8750, #8782, #8804 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8723 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8807, #9345, #9347 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9150 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8734, #8764, #8768, #8813, #9474 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8965 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #8737, #8741, #8753, #8822, #9473 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #8738, #8812 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9416 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8745, #8747, #9406 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8771, #8772, #8805, #9204, #9215 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8751 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8845 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8756, #9147 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8957 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #8758, #8762, #8767, #9127 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9146 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8759, #8765, #8776, #9142, #9156, #9304 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8760, #8766, #9120 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9140 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8769, #8838, #9138 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8940 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #8784, #8941, #9248 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9447 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #8785, #9414, #9424, #9441 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8788 `Ca <- (Al<=0.3, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #8898, #8903 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8796, #9432, #9438 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #8803, #9122 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8810 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8834, #9210, #9211, #9212 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #8811, #9216 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8817, #9125, #9133, #9134, #9143, #9159, #9247, #9306 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8818 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8825, #8833, #8836, #8843, #8849, #8857, #8866 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8823 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8832, #8850, #8851 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8824 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #8829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9426 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #8837, #9137, #9139 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8848 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #8844, #8847 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9431 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8860, #8861 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9421 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8862, #9208, #9218, #9351 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8974 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #8868, #9166, #9452 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8869 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8870, #8892, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8890 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #8871, #8889, #8922, #8923, #8926, #8927 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8888, #8920, #8924 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8935 `Ca <- (K<=0.9, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #8874, #8875, #8936, #8937, #9399 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8878, #8902, #8910, #8921, #8928, #8929, #8931, #8932, #9476 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #8879 `Ca <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8925, #8930 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9322 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8891, #9232, #9323 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8899 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9284 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8900, #8904, #9481 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9477 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8901, #8905, #9475 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9301 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8914, #9312 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8933 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #8934, #9271, #9272, #9280 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8976 `Ca <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9105 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8990, #9097 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9012 `Ca <- (Ba<=1, ID<=6, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #9041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #9023, #9365, #9369 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9074 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #9388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9096 `Ca <- (ID<=2, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=1]` | #9391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9111 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9116, #9130 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9118 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #9131, #9132, #9155, #9249, #9307 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #9126 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #9141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9152 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9173 `Ca <- (Al<=0.5, Ba<=0, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #9226 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9177 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #9228, #9266 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9253, #9300, #9308 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9282, #9283 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9275 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9276, #9277, #9298, #9299 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9279 `Ca <- (Al<=0, K<=0.9, Mg<=0.6, Na<=0.9, Type<=0) [RHS<=1]` | #9410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9281 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #9285, #9286, #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9333 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #9335, #9336, #9357, #9358, #9359, #9360 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9405 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9348 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9479 `Ca <- (Al<=0.2, K<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9491 `Ca <- (Al<=0, ID<=9, Mg<=0.3, Na<=0.3, Si<=0.5) [RHS<=0]` | #9492, #9515, #9516, #9517, #9522, #9526, #9606, #9627, #9698, #9699, #9700, #9717, #9724, #9725, #9726, #9728, #9730, #9731, #9747, #9772, #9794, #9824, #9834, #9850, #9994 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ca, soglia 0 | #9982 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #9495, #9531, #9541, #9548, #9551, #9552, #9556, #9591, #9592, #9647, #9655, #9732, #9761, #9964, #9985 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9497 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9509, #9532, #9918, #9949, #9967, #9973 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=Ca, soglia 0 | #9498 `Ca <- (Al<=0.1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #9718 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9507 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0]` | #9590 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9563 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9523, #9542, #9565, #9579, #9620, #9690 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9970 `Ca <- (Ba<=0, ID<=8, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0]` | #9557, #9558, #9560, #9667, #9668, #9669, #9868, #9875, #9876, #9879, #9881, #9887, #9902, #9903, #9904, #9906, #9972 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9562, #9587, #9589, #9596, #9597, #9611, #9618, #9624, #9630, #9636, #9637, #9638, #9639, #9643, #9649, #9650, #9652, #9657, #9659, #9660, #9662, #9673, #9674, #9676, #9677, #9694, #9695, #9697, #9706, #9713, #9743, #9746, #9750, #9752, #9764, #9773, #9775, #9777, #9806, #9812, #9813, #9814, #9815, #9816, #9818, #9859, #9861, #9862, #9863, #9873, #9877, #9880, #9883, #9884, #9885, #9897, #9901, #9915, #9916, #9922, #9938, #9939, #9942, #9951, #9952, #9956, #9997, #9998 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ca, soglia 0 | #9696 `Ca <- (Al<=0.4, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9567, #9735 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9600 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Na<=0.7) [RHS<=0]` | #9603, #9745, #9757 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9950 `Ca <- (Al<=0.2, ID<=1, K<=0, Si<=0.9) [RHS<=0]` | #9602, #9607, #9608, #9640, #9641, #9642, #9651, #9744, #9754 | condizione ridondante × 9 |
| RHS=Ca, soglia 0 | #9609 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9622, #9678 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9656 `Ca <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #9944, #9946, #9947 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9748 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9701, #9715, #9723, #9734, #9825, #9853, #9920, #9943 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9756 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #9703, #9760 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9751 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9704, #9705, #9805, #9926, #9999 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9707 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.2, Si<=0.7) [RHS<=0]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9923 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #9708, #9857, #9858 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9709 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #9742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9936 `Ca <- (ID<=3, K<=0.5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #9710 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9711, #9712, #9870, #9872, #9874, #9937 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9720 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #9721, #9733 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9783 `Ca <- (Al<=0.2, K<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #9722, #9924, #9945, #9960 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9753 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9878, #9882, #9886 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9759 `Ca <- (Al<=0.1, ID<=2, K<=0.9, Mg<=0, Si<=0.7) [RHS<=0]` | #9774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9765 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9767, #9940 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9975 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #9779, #9791, #9976 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9785 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9995 `Ca <- (Al<=0.1, K<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0]` | #9823, #9833, #9847 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9826 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #9840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9846 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #9852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9855 `Ca <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9905 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10003 `Ba <- (Ca<=9) [RHS<=3]` | #10001, #10002, #10005, #10006, #10007, #10009 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #10066 `Ba <- (Ca<=1, ID<=9, Si<=0.9) [RHS<=2]` | #10010, #10064, #10160, #10234, #10247 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030, #10040 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10241 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #10013 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10014 `Ba <- (Al<=0, Na<=0.9, Si<=0.7) [RHS<=2]` | #10027, #10041, #10103, #10120, #10182, #10198, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10069, #10181 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10153 `Ba <- (K<=0.9, Na<=0) [RHS<=2]` | #10016, #10109, #10231 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10018 `Ba <- (ID<=9, Si<=0.2) [RHS<=2]` | #10164, #10191 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10020 `Ba <- (ID<=4, Na<=0.4) [RHS<=2]` | #10021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10223 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #10022, #10095, #10124, #10146, #10165, #10175, #10177, #10197, #10203, #10213, #10226 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10023 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #10043, #10044, #10045, #10046 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10026 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #10205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10028 `Ba <- (Al<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #10110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10033, #10034, #10036, #10074, #10090, #10094, #10207, #10211, #10212, #10214 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10056, #10071, #10087, #10089, #10091, #10107, #10140, #10183 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #10037 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #10115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10168 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.9) [RHS<=2]` | #10038, #10061, #10119, #10129, #10147, #10176, #10196 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10204 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #10042, #10058, #10082, #10088, #10100, #10117, #10118, #10123, #10125, #10128, #10130, #10131, #10170, #10171, #10172, #10186, #10227 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10244 `Ba <- (K<=0.1, Si<=0.9) [RHS<=2]` | #10048, #10059, #10158, #10173, #10199, #10200, #10201, #10206 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #10217 `Ba <- (Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10050, #10081, #10083, #10084, #10101, #10102, #10136, #10137, #10138, #10139, #10185, #10189, #10190 | condizione ridondante × 13 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051, #10219, #10239 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10052, #10068, #10113, #10127, #10132, #10141, #10151, #10220 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #10143 `Ba <- (Ca<=4, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10108, #10116, #10229 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10233 `Ba <- (Ca<=2, Na<=0.4, Si<=0.5) [RHS<=2]` | #10054, #10057, #10070, #10075, #10085, #10086, #10126, #10133 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10060, #10096, #10179 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10149 `Ba <- (K<=0.9, Si<=0.2, Type<=1) [RHS<=2]` | #10067 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10072, #10073, #10079, #10152, #10167, #10192, #10193, #10221, #10236, #10249 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10142, #10238 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10104 `Ba <- (Al<=0.1, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10105, #10106, #10180, #10184, #10188 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10121, #10216, #10237 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10144, #10157, #10232 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10194 `Ba <- (Al<=0.9, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #10208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10545 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #10253, #10254, #10325, #10452, #10460, #10520, #10604 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #10255 `Ba <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1]` | #10326, #10680 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10623 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=1]` | #10256, #10289, #10355 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292, #10369, #10371 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10258, #10288, #10319, #10393, #10444, #10553 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10260 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #10531, #10551 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10263, #10408, #10409, #10449 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10268, #10315, #10316, #10323, #10367, #10428, #10465, #10500, #10502, #10546, #10658 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10335 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #10271, #10286, #10299, #10320, #10346, #10347, #10349, #10350, #10351, #10352, #10353, #10370, #10395, #10396, #10397, #10398, #10399, #10402, #10403, #10416, #10417, #10418, #10419, #10420, #10421, #10422, #10423, #10424, #10429, #10430, #10431, #10433, #10434, #10436, #10437, #10483, #10497, #10498, #10499, #10513, #10514, #10515, #10516, #10517, #10526, #10534, #10535, #10536, #10537, #10538, #10539, #10540, #10541, #10542, #10566, #10570, #10572, #10583, #10584, #10585, #10586, #10587, #10588, #10592, #10599, #10600, #10601, #10608, #10613, #10615, #10627, #10628, #10643, #10645, #10648, #10666, #10668 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10277, #10625 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10278 `Ba <- (Al<=0.9, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10309 `Ba <- (K<=0.1, Na<=0.9, Type<=0) [RHS<=1]` | #10279, #10336, #10597, #10630, #10632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10663 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #10282, #10294, #10473, #10612, #10659 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10284, #10293, #10297, #10304, #10306, #10342, #10344, #10354, #10391, #10400, #10401, #10404, #10427, #10440, #10472, #10503, #10509, #10543, #10609, #10611 | condizione ridondante × 20 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10321, #10330, #10425, #10507, #10605 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10290, #10356 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10447 `Ba <- (Al<=0.9, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #10291, #10688 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10506 `Ba <- (Al<=0.9, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10296, #10305, #10329, #10334, #10504, #10511, #10618, #10660, #10661 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10328, #10508 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10302, #10312, #10313, #10361, #10363, #10365, #10463, #10466, #10470, #10487, #10522, #10523, #10550, #10621 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #10303 `Ba <- (Ca<=2, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10373, #10686, #10689 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10606 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10311, #10362, #10462, #10640, #10649 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10314 `Ba <- (Al<=0.8, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10366, #10457, #10458, #10459, #10464 | sbilanciata × 5 |
| RHS=Ba, soglia 1 | #10317 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #10332, #10333, #10529, #10530, #10552 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10525 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #10318, #10620, #10646 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10322, #10412, #10468, #10474, #10475, #10557, #10559, #10652, #10653, #10655 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10324 `Ba <- (Ca<=3, ID<=9, K<=0.1, Type<=0) [RHS<=1]` | #10381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10484 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #10331, #10454, #10524, #10568 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10445, #10631 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10343 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #10340, #10426 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10359 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10527 `Ba <- (Ca<=2, Mg<=0.9, Na<=0.2, Type<=0) [RHS<=1]` | #10360, #10561, #10622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10480, #10501, #10641, #10642, #10651 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10372, #10375, #10382, #10450, #10519, #10562, #10567, #10685, #10687 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10387, #10633 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493, #10554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394, #10674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10432, #10443, #10589, #10670 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10591, #10677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10451, #10521 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10442, #10532, #10616, #10626, #10644 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10446 `Ba <- (Al<=0.3, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10563 `Ba <- (ID<=8, K<=0.1, Mg<=0.9) [RHS<=1]` | #10453, #10456, #10579, #10602, #10603, #10656 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10461, #10683 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10476, #10650, #10654 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496, #10681, #10682 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10518 `Ba <- (K<=0.9, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10577 `Ba <- (ID<=1, K<=0.9, Na<=0.6) [RHS<=1]` | #10657 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10690 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #10692, #10694, #10704, #10708, #10712, #10718, #10720, #10727, #10730, #10733, #10744, #10751, #10756, #10758, #10771, #10775, #10780, #10782, #10790, #10803, #10806, #10812, #10819, #10836, #10840, #10852, #10853, #10859, #10860, #10861, #10862, #10890, #10897, #10904, #10911, #10918, #10933 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #10863 `Ba <- (Al<=0.3, ID<=2, K<=0.9, Si<=0.1) [RHS<=0]` | #10695, #10765, #10767, #10770, #10848, #10913, #10928 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10754 `Ba <- (Al<=0.3, ID<=6, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10696, #10755, #10764, #10766, #10769, #10800, #10801, #10847, #10903 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809, #10817, #10821 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10715 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #10881, #10888 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10752, #10753, #10768, #10798, #10799, #10846 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10757 `Ba <- (Al<=0.3, ID<=5, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10761 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10762, #10929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10779 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10843 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #10845, #10880, #10900, #10901, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #10916 `Ba <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10849, #10926 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10914 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #10915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10934 `Fe <- (Mg<=0.9) [RHS<=1]` | #10938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10943 `Fe <- (Type<=9) [RHS<=1]` | #10935, #10937, #10939, #10940, #10941 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #11155 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #10946, #11047, #11048, #11157 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11154 `Fe <- (Ca<=2, ID<=2, Na<=0.9) [RHS<=0]` | #10947, #11101 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11156 `Fe <- (Ca<=2, ID<=5, Na<=0.3) [RHS<=0]` | #10948, #10949, #11109, #11162 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #10951 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #11025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #10952, #11055, #11067 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10956 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #10953, #11012, #11052, #11122 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10957, #10991, #10999, #11011, #11074, #11120, #11134, #11137, #11144 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10984 `Fe <- (Al<=0.4, Mg<=0.9, Si<=0.2) [RHS<=0]` | #10955, #10969, #10976 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11140 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #10958, #11099, #11118 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11000, #11001, #11013, #11029, #11054, #11096, #11106 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977, #11135 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10970, #11136 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11097 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #10962, #10966, #10981, #11030, #11042, #11043, #11059, #11068, #11111 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11102 `Fe <- (ID<=9, Mg<=0.9, Na<=0.8) [RHS<=0]` | #10963, #10987, #11002, #11003, #11004, #11005, #11062, #11063, #11100, #11110 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #10968, #10975, #10982, #10983, #11009, #11016, #11044, #11061, #11114, #11139 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #11150 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #10972, #10997, #11010, #11121 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #10979, #11015, #11049 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11146 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #10980 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11070 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #10986, #11073, #11079, #11104, #11113, #11115, #11116, #11138, #11151 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11091 `Fe <- (ID<=7, K<=0.7, Mg<=0.9) [RHS<=0]` | #10988, #11017, #11071 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10989, #11036, #11039, #11076, #11077, #11108 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11089 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #10990, #11040 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11075 `Fe <- (ID<=9, K<=0.1) [RHS<=0]` | #10993, #10994, #10995, #11064, #11066, #11093, #11094, #11095, #11141 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11083 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #10996, #11045, #11046, #11129 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11163 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #11006, #11160 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11007 `Fe <- (Al<=0.2, Mg<=0.9, Type<=1) [RHS<=0]` | #11041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086, #11092 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #11018, #11020, #11037, #11117 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11084 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #11019, #11051, #11082 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #11103, #11143 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #11038 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11035 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #11069, #11090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060, #11133, #11149 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #11127, #11128, #11130, #11131, #11132, #11142, #11164, #11165 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11123, #11124, #11125, #11126 | condizione ridondante × 4 |
| RHS=Type, soglia 6 | #11171 `Type <- (Ca<=9) [RHS<=6]` | #11169, #11170, #11173, #11174, #11175, #11176 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #11177 `Type <- (K<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11179, #11185, #11188 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #11180 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #11178, #11187, #11189 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11295 `Type <- (ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1]` | #11377 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11296 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #11349 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11365 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #11297, #11307, #11310, #11315, #11327, #11331, #11335, #11369 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #11367 `Type <- (Al<=0.2, ID<=4) [RHS<=1]` | #11298, #11306 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11299 `Type <- (Al<=0.9, ID<=9, Na<=0) [RHS<=1]` | #11316, #11328, #11391 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11302, #11313, #11325, #11326, #11348, #11398, #11399, #11408 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11304 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #11305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11350, #11376 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11311, #11320, #11324, #11356 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11388 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #11314, #11321, #11339, #11386 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11346, #11362, #11370, #11383, #11394, #11404 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11358, #11366 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11375 `Type <- (Al<=0.2, Ca<=2, ID<=8, Na<=0.7) [RHS<=1]` | #11330, #11354 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371, #11374 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11403 `Type <- (ID<=9, Na<=0.2, Si<=0.3) [RHS<=1]` | #11337, #11345 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11405 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #11338, #11344, #11392 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11381, #11382, #11410 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11342 `Type <- (Ca<=2, ID<=1) [RHS<=1]` | #11378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11357 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #11389, #11407 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11372 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #11395, #11397 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11384, #11400 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11379 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #11385 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11387 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #11401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11402 `Type <- (ID<=9, Na<=0.1, Si<=0.8) [RHS<=1]` | #11393 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11550, #11553, #11562 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11414 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #11551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11467 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #11416, #11419, #11554, #11557, #11563 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11417 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #11644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11418 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #11460 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11423, #11435, #11451, #11522 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11536 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #11426, #11434, #11450, #11521, #11525, #11526, #11527, #11569, #11576 | condizione ridondante × 9 |
| RHS=Type, soglia 0 | #11428 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #11436, #11442, #11523 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11538 `Type <- (ID<=2, Mg<=0.9, Na<=0.2) [RHS<=0]` | #11429, #11437, #11454, #11524, #11528, #11638 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11537 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #11443, #11512, #11530, #11602, #11603 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11452 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=0.9) [RHS<=0]` | #11453, #11605 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11456 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #11469, #11483, #11504, #11506, #11570, #11571, #11581, #11596, #11598, #11646, #11647 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11510 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #11457, #11479, #11549, #11624, #11628 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #11609 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #11459, #11461 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11592 `Type <- (Al<=0, ID<=5, K<=0.4, Si<=0.6) [RHS<=0]` | #11468, #11496, #11501, #11593, #11594, #11632 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11608 `Type <- (Al<=0, Ca<=1, ID<=6, K<=0.4) [RHS<=0]` | #11470, #11625 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11473 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #11476, #11548, #11627 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11503 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #11580, #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11567 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #11507, #11558, #11591, #11607, #11617 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11516 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #11604 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11535 `Type <- (ID<=1, Mg<=0.9, Na<=0.7) [RHS<=0]` | #11633, #11639 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10936 | `Fe <- (Na<=0.9) [RHS<=1]` | 878 |
| 10943 | `Fe <- (Type<=9) [RHS<=1]` | 1421 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 61.90%; il minimo è 61.90%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 6549 regole riduce il termine quadratico di circa **3.2 volte** ((11648/6549)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4899 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/epsilon 0.30/glass/glass_43_4/soglia_9/rfd_potate_glass_43_4_soglia_9.csv`
