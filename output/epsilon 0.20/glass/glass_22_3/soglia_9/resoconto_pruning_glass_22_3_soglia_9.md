# Potatura semantica delle RFD — glass_22_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_22_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 7260 |
| RFD rimosse | 4388 |
| Riduzione | 37.7% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 7260 |
| Cluster con più di una RFD | 1316 |
| Cluster da una sola RFD | 5944 |
| RFD con donor set vuoto (non fuse) | 5212 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.57x |

## Lettura del risultato

La riduzione è 37.7% (4388 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1316 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 6 regole; rappresentante scelta: #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7687 | `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | 5 | 155 | 0.2246 | 0.0000 | **rappresentante** |
| 7692 | `Ca <- (Al<=0.8, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | 5 | 150 | 0.3222 | 0.0323 | sbilanciata (somma distanze 0.3222 contro 0.2246) |
| 7768 | `Ca <- (Al<=0.9, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=5) [RHS<=2]` | 6 | 154 | 0.2255 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #7768 ha 6 attributi LHS contro 5 di #7687, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.8. Cluster di 19 regole; rappresentante scelta: #4041 `K <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=0.8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4041 | `K <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | 4 | 13 | 0.3846 | 0.0000 | **rappresentante** |
| 4070 | `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | 4 | 12 | 1.3205 | 0.0769 | sbilanciata (somma distanze 1.3205 contro 0.3846) |
| 4265 | `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | 4 | 11 | 2.8077 | 0.1538 | sbilanciata (somma distanze 2.8077 contro 0.3846) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4041 ha la somma di distanze minima (0.3846). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4265 (2.8077). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #15, #16, #17, #18, #21, #23, #25, #37, #38, #42, #44, #45, #61, #62 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #51 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #33 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #64, #65, #66, #67, #69, #79, #91, #95 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #125 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #110, #118 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #168 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #141, #142, #143, #144, #145, #146, #160, #161 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.9 | #245 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #239, #321, #333 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #241 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #315 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #368 `Mg <- (Al<=0.8, Ca<=0, ID<=9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #254, #256, #257, #258, #272, #287, #320, #370, #394, #486 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #274, #275, #310, #316, #487, #489 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #435 `Mg <- (Al<=0.1, Ca<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #285 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #288 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=0) [RHS<=0.9]` | #331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #293 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #290, #314 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #453 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #302 `Mg <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #371, #382 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #480 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #307, #311, #380 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #400 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #313 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #324 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #325, #327, #469, #470, #473 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #475 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #381, #476, #477, #481 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #388 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #383, #384 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #385 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #493 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #594, #615, #672 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #504 `Mg <- (Al<=0.4, K<=0, Na<=0.1, Si<=0) [RHS<=0.8]` | #498, #505, #507, #509, #540, #557, #559, #590, #645, #647, #657, #660, #662 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.8 | #542 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #516, #524, #642, #667, #668 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #551 `Mg <- (Al<=0.5, ID<=1, Si<=0.2) [RHS<=0.8]` | #517, #518, #519, #532, #533, #553, #555, #580, #584, #586, #595, #597, #598, #599, #600, #601, #603, #604, #605, #607, #643, #671 | condizione ridondante × 22 |
| RHS=Mg, soglia 0.8 | #614 `Mg <- (ID<=1, K<=0, Na<=0.9, Si<=0.9) [RHS<=0.8]` | #546 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #592 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #549, #588, #609 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #794 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #680, #691, #692, #694, #698, #700, #728, #730, #740, #741, #744, #755, #756, #757 | condizione ridondante × 14 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #683 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1) [RHS<=0.7]` | #712 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #721, #727, #750, #785, #786, #788, #789, #799 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #720 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #708, #772, #791 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #746 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #758, #780 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #761 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #753, #754 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #773 `Mg <- (Al<=0.1, ID<=1, K<=0.1, Si<=0.9) [RHS<=0.7]` | #774, #782 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #783 `Mg <- (Al<=0.2, ID<=1, Na<=0.9, Si<=0.6) [RHS<=0.7]` | #793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #875 `Mg <- (Ca<=0, ID<=7, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #806, #808, #829, #830, #832, #833 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #884 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #915, #971, #986 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1027 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #899, #904, #933, #934, #935, #937, #938, #939, #948, #960, #962, #970, #973, #975, #976, #977, #979, #980, #981, #982, #983, #997, #1001, #1006, #1033 | condizione ridondante × 25 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #916, #927, #1011, #1018 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #928, #1021 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #944 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #930, #932, #946, #984 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1012 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #1048 `Mg <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.3) [RHS<=0.4]` | #1036, #1038, #1049, #1051, #1079, #1082 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #1107 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #1091, #1098, #1109, #1117, #1132, #1133, #1154, #1173, #1185 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #1182 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #1110, #1119, #1128, #1175, #1178, #1188 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.2 | #1208 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #1190, #1191, #1203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1464, #1526, #1620, #1640 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1479, #1527, #1637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1379, #1467, #1468, #1481, #1529, #1638 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1355 `Al <- (ID<=9, K<=0.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #1356, #1477, #1478, #1484, #1584, #1586 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1660 `Al <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.9]` | #1358, #1359, #1458, #1463, #1530, #1533, #1534, #1550, #1563, #1573, #1630, #1639, #1641, #1643, #1645 | condizione ridondante × 15 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360, #1508 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1498, #1559, #1568, #1648, #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1553 `Al <- (ID<=9, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #1365, #1367, #1538, #1557, #1562, #1564 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1528 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426, #1486, #1536 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1369, #1393, #1399, #1400, #1424, #1493, #1547, #1607 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374, #1377, #1570 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1471 `Al <- (ID<=7, K<=0.9, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1376, #1427, #1476, #1482, #1537, #1544, #1569, #1571, #1615 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #1378 `Al <- (ID<=2, K<=0.4, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1465 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382, #1432, #1561, #1621 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1383, #1483, #1554, #1622 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1384, #1511 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1387 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1411, #1417, #1627 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1390, #1397, #1589, #1609, #1634 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1398 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #1404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514, #1665 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1405 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #1430, #1455, #1491 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1406, #1414, #1441, #1509, #1623, #1652 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1433 `Al <- (Ca<=1, ID<=9, K<=0, Si<=0.3) [RHS<=0.9]` | #1459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1588, #1592, #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1610 `Al <- (ID<=7, K<=0.9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1436, #1612, #1657 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1439 `Al <- (Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1489, #1658 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1453 `Al <- (Ca<=1, K<=0, Mg<=0.9, Si<=0.2) [RHS<=0.9]` | #1503, #1674 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1466 `Al <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1472, #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1469 `Al <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1470 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1487, #1541, #1542 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1473, #1523, #1525, #1585, #1587 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1500 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #1655 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1603 `Al <- (Ca<=1, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1505 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1521, #1524 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507, #1596 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1512, #1611, #1613 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1531 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1539, #1565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1540 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.9, Si<=0.2) [RHS<=0.9]` | #1566, #1659 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1581 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1646, #1677, #1678 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1594 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1614 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1929 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1679 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1693 `Al <- (Ca<=0, ID<=9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1707, #1708, #1731, #1779, #1819, #1862 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1808 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1694, #1697, #1716 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1702, #1704, #1732, #1763, #1811, #1820, #1847, #1848, #1852, #1870, #1873, #1886, #1887, #1888, #1898, #1905, #1906, #1907, #1915 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1715, #1722, #1735, #1790, #1891, #1908, #1912 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1795, #1799, #1892, #1910 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1724, #1734, #1792 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1723, #1733, #1736, #1761, #1762, #1791 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1812, #1849 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1742 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1842, #1843, #1900 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1882 `Al <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.2, Na<=0.7, Si<=0.1) [RHS<=0.8]` | #1744 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1764, #1845, #1854, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1804, #1830 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1831 `Al <- (Ca<=1, K<=0, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #1834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1909 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #1857 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1858, #1894, #1895, #1897, #1911 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1945, #2012, #2023, #2083, #2085, #2157, #2158, #2224, #2229 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #1947 `Al <- (Ca<=0, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #1961, #1968, #2029, #2070, #2128, #2171, #2228 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #1954, #1964, #1989, #2014, #2100, #2101, #2122, #2141, #2149, #2155, #2191, #2210, #2223 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1957 `Al <- (Ba<=0, ID<=2, K<=0.3, Na<=0.2) [RHS<=0.7]` | #2071, #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1965, #1971, #1981, #1992, #1994, #2022, #2037, #2165, #2167, #2187, #2193, #2202 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #2196 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1963, #1982, #2038, #2039, #2143, #2190 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #2112 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #1969, #2163 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1972 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #2159, #2189 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2105 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #1973, #2164, #2203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2041 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #1995, #2052, #2058, #2061, #2097, #2114, #2135, #2140, #2147, #2156, #2168, #2192, #2205, #2221, #2227 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111, #2150, #2166, #2201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2013 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #2197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2016 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2017, #2103, #2107, #2200, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2108 `Al <- (ID<=9, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2018, #2086 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2109, #2195, #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2188 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #2121, #2144 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2254, #2259, #2286, #2409, #2512 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2256, #2258, #2288, #2370, #2408 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2297, #2310, #2314, #2399, #2420, #2436, #2475, #2502, #2524, #2538, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2263 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #2305, #2393, #2421, #2433, #2466 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2402 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2267, #2456, #2481, #2511 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #2404 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #2268, #2391, #2482, #2501 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489, #2493, #2494 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #2272 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #2346, #2440, #2486, #2491, #2496 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2287 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #2280, #2467, #2484, #2510 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2315, #2316, #2328 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2472, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2313 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #2306, #2394, #2434 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2390 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #2307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2327 `Al <- (Ba<=0, Ca<=0, ID<=6, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2386, #2441 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2347 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.6]` | #2442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2348 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446, #2513 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2389 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2354 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #2356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2407, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2504 `Al <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2443 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2492 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2577, #2587, #2609, #2732, #2744 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2590, #2722, #2738, #2740 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #2681 `Al <- (ID<=2, K<=0.9, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2586, #2739, #2763, #2765, #2784 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2692 `Al <- (ID<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=0.5]` | #2625, #2706, #2731, #2782 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2649, #2698, #2709, #2742, #2748, #2749, #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2651 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #2717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2737 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #2705, #2781 | condizione ridondante × 2 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2882, #2906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2794 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2868, #2883, #2907, #2911, #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2867 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #2872, #2874, #2935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2949 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3292 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3100, #3112, #3123, #3124, #3170, #3174, #3267, #3269, #3339 | condizione ridondante × 9 |
| RHS=Si, soglia 0.9 | #3101 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #3109, #3111, #3113, #3115, #3117, #3120, #3148, #3178, #3180, #3183, #3184, #3213, #3214, #3216, #3217, #3249, #3259, #3262 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3106, #3107, #3108, #3119, #3122, #3125, #3137, #3161, #3221, #3257, #3263, #3340 | condizione ridondante × 12 |
| RHS=Si, soglia 0.9 | #3110 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #3118, #3260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3114 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3136 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #3210, #3254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3206 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3145, #3149 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3205 `Si <- (Al<=0.8, ID<=9, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3147 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3168 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3240, #3250, #3307 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3211, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3192, #3226, #3261, #3264, #3296 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3204 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3270, #3321 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3237 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3229 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3239 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #3274, #3330 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3244 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3278, #3291 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3366, #3392, #3393, #3394, #3395, #3403, #3431, #3480, #3489, #3501, #3549, #3553, #3621, #3632 | condizione ridondante × 15 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3362, #3369, #3370, #3375, #3417, #3538 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #3364 `Si <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0) [RHS<=0.8]` | #3374, #3439, #3539, #3602 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607, #3610 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3388, #3429, #3430, #3462, #3465, #3468, #3469, #3618, #3627, #3629 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3399 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #3555, #3559, #3596 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3400 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #3556 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3492 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3422, #3428, #3432, #3440, #3463, #3466, #3506, #3508, #3611 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3631 `Si <- (Al<=0.1, Ca<=1, ID<=1, Na<=0.5) [RHS<=0.8]` | #3453, #3591 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3456, #3483, #3490, #3530, #3548, #3550, #3563, #3592, #3597, #3625 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Si, soglia 0.8 | #3495 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #3457, #3470, #3511 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #3708 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #3682, #3691 | condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #3797 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #3808, #3809, #3812, #3815, #3817 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.9 | #3965 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #3930, #3952, #3969, #3976, #3978, #3987, #3991, #3994 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #4024 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3932, #3971, #4026 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3998 `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]` | #3936, #3942, #3950, #3958, #3979, #4020, #4029 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3937, #3938, #3939, #3940, #3999, #4018 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #4000 `K <- (Ca<=1, Na<=0.9, Si<=0.5, Type<=4) [RHS<=0.9]` | #3941, #3949, #3960, #4003, #4004, #4005, #4007, #4008, #4013, #4017, #4019 | sbilanciata × 11 |
| RHS=K, soglia 0.9 | #3959 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #3946, #3986, #4002, #4014 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #3982, #4025, #4028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3951, #3954, #3955, #3963, #3964, #3967, #3974, #3975, #3990, #3997, #4009 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #3956 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #3953, #3977, #3989, #3992, #3993 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3957 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #4006, #4022, #4027 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #4021 `K <- (Ca<=1, Si<=0.5, Type<=0) [RHS<=0.9]` | #3983, #3985, #3995, #4001, #4023 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #4010 `K <- (Al<=0.9, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #4011, #4012 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4032, #4282 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4034 `K <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #4033, #4036, #4050, #4106, #4124, #4125, #4161 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4035 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #4116, #4186, #4199, #4200 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4037, #4047, #4057, #4104, #4114, #4120, #4148, #4160, #4162, #4189 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4165 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4038, #4166, #4177, #4232, #4250 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4147 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.9) [RHS<=0.8]` | #4039, #4062, #4099, #4112, #4121, #4190 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4119 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.8]` | #4040, #4108, #4118, #4154, #4159, #4187, #4188 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4041 `K <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4070, #4086, #4088, #4090, #4091, #4092, #4093, #4136, #4151, #4153, #4211, #4212, #4218, #4219, #4220, #4245, #4246, #4265 | condizione ridondante × 10; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #4270 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4043, #4171 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4110 `K <- (Ca<=1, ID<=9, Si<=0.5) [RHS<=0.8]` | #4044, #4103, #4129, #4259, #4283, #4284 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4045, #4084, #4135, #4207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4076, #4208, #4236, #4237, #4239 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4247 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.9) [RHS<=0.8]` | #4048, #4053, #4169 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4184 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #4049, #4052, #4158, #4227 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4059, #4233, #4235, #4254, #4255, #4273 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4054, #4170 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4055, #4107 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4058 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #4079, #4083, #4085, #4172 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4082, #4095, #4115, #4117, #4157, #4163, #4167, #4173, #4175, #4176, #4178, #4179, #4181, #4183, #4192, #4206, #4225, #4228 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4142, #4278 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4065 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4101, #4156, #4202, #4275, #4276 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4068, #4069, #4139, #4193, #4251, #4260, #4274 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4266 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072, #4204 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4128, #4205, #4279 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4164, #4168, #4231, #4238, #4249 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4140 `K <- (Al<=0.4, Ca<=1, ID<=9, Si<=0.9) [RHS<=0.8]` | #4087, #4144, #4210, #4268, #4269 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4130, #4243 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4281 `K <- (Ba<=1, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4102, #4141, #4244 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4111, #4257 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4113, #4155, #4180, #4182, #4185, #4224, #4226 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4127 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #4133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4240, #4262 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4267 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #4152 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4197 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4285 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #4333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4286 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #4334, #4572 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4435 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4290, #4292, #4412, #4413, #4414, #4426, #4519, #4520, #4521, #4553 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4500 `K <- (Ba<=1, ID<=9, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #4291, #4513, #4653 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4501 `K <- (Ba<=1, ID<=9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #4293, #4416, #4515, #4516, #4654 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4354, #4385, #4462, #4488, #4504 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4383, #4384, #4430, #4506, #4507, #4508, #4512, #4578, #4616, #4621, #4650, #4652, #4659, #4712 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4337 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.7]` | #4297, #4326, #4355, #4388, #4473, #4487, #4502, #4534, #4538, #4612, #4658, #4711, #4725 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4298, #4451, #4532, #4597, #4598 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4561 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4299, #4439, #4562, #4564, #4600, #4660, #4674 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4308 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #4300, #4455, #4563, #4568, #4581, #4603 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4529 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4301, #4438, #4566, #4571, #4663 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4302, #4303, #4304, #4317, #4319, #4336, #4386, #4431, #4514, #4550, #4577, #4622, #4623, #4655 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4374, #4376, #4602 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4633 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4586, #4697 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4381 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #4316, #4318, #4549 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4320, #4342, #4393, #4401, #4461, #4481, #4608, #4632, #4634, #4642, #4644, #4649, #4667, #4668, #4680, #4681, #4694, #4695, #4703, #4718, #4722, #4734, #4735 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4321, #4325, #4370, #4421, #4526, #4559, #4606, #4631, #4656, #4714 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4339 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #4340, #4625, #4685, #4686, #4690 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4343 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #4362, #4527 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4646 `K <- (Ca<=1, Na<=0.9, Si<=0.3, Type<=4) [RHS<=0.7]` | #4344, #4349, #4404, #4433, #4474, #4495, #4496, #4638, #4692 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4347, #4351, #4352, #4664, #4716 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4346 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4350, #4397, #4407, #4647, #4693 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4356, #4387, #4463, #4505, #4533, #4539, #4624, #4706, #4724 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4399, #4471, #4611, #4635, #4672, #4677 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4678 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4365 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=2) [RHS<=0.7]` | #4390, #4565, #4573, #4574, #4576, #4607 | sbilanciata × 6 |
| RHS=K, soglia 0.7 | #4557 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4366, #4570, #4575 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4629 `K <- (Al<=0.6, Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4369, #4378, #4601, #4604 | sbilanciata × 5 |
| RHS=K, soglia 0.7 | #4368 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4377, #4457 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4371, #4465, #4466, #4475, #4477, #4478, #4480, #4661, #4662, #4665, #4666 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #4691 `K <- (Al<=0.4, Ba<=0, Ca<=2, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4372, #4617, #4626, #4627 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4389, #4444, #4449, #4452, #4453, #4517 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4391 `K <- (Al<=0.9, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #4443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4395, #4673 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4733 `K <- (Al<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4406, #4437, #4460, #4594, #4717 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4410 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=0.9) [RHS<=0.7]` | #4450, #4454 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4707 `K <- (Al<=0.2, Ca<=1, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4415, #4543 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4419, #4459, #4483 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4682 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #4424, #4541, #4698 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4429, #4469, #4545, #4657 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4432, #4479, #4494, #4699 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4679 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.4) [RHS<=0.7]` | #4434, #4560, #4630 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4441 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4446 `K <- (Ca<=1, ID<=1, Si<=0.9) [RHS<=0.7]` | #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4476 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #4464 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4482, #4715 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4484 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #4528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4491 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4497 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4537 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #4503 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4509 `K <- (Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4590 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4523, #4567 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4558 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4525, #4592, #4593, #4595, #4675 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4535 `K <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4536, #4599 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4589 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4670 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #4591 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4640 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #5497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #4942, #5490 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4742, #4820, #4822, #4824, #5004, #5006 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5159 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #4774, #5148, #5190, #5191, #5349 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4775 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4744, #4840, #4869, #4871, #4913, #4928, #5284, #5285, #5369 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4920 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.6]` | #4745, #4746, #4747, #4748, #4749, #4916, #4918, #4922, #5086, #5103, #5220, #5221, #5229, #5238, #5370 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4921 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #4750, #4752, #4753, #4776, #5089, #5090, #5224, #5225, #5228, #5372 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4914 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #4751, #4807, #4917, #4919, #5087, #5168, #5219, #5222, #5226, #5230, #5291, #5292, #5293, #5335, #5341, #5403 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4999 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4754, #4974, #5118 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4760 `K <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4757, #4841, #4969, #5296 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4761 `K <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4758, #4765, #4766, #4768, #4842, #4930, #4975, #5055, #5100 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4993 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4759, #4968, #5211, #5214 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5388 `K <- (Ca<=1, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #4762, #4764, #5215, #5216, #5218 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4767 `K <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #4770, #4791, #5247, #5279, #5315, #5316, #5391 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5057 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #4771, #4792 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4777 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #5339, #5340, #5417 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4779 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #4964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5000, #5016, #5276, #5390, #5488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4809, #4810, #4846, #4847, #4852, #4868, #4884, #4891, #4894, #4900, #4902, #4904, #4949, #4960, #4962, #5024, #5033, #5065, #5070, #5072, #5076, #5143, #5155, #5156, #5158, #5160, #5196, #5245, #5256, #5257, #5258, #5259, #5277, #5310, #5311, #5312, #5313, #5314, #5317, #5318, #5319, #5320, #5321, #5323, #5324, #5368, #5376, #5377, #5378, #5379, #5380, #5381, #5400, #5401, #5418, #5420, #5421, #5422, #5423, #5424, #5425, #5449, #5450, #5456, #5467, #5468, #5469, #5471, #5475 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #4983, #5473 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #5464, #5472 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4953, #5008, #5009, #5255, #5262, #5331, #5458 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4811, #4885, #4886, #5019, #5267, #5268, #5304, #5305, #5306, #5342 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #4794 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #5022, #5173, #5237, #5272 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4989 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4799, #4800, #4801, #5107, #5416 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4803 `K <- (Ca<=1, ID<=6, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #4994, #5125 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #5134, #5492 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4806 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4908, #4911, #4995, #5123, #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4950, #5330 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5334 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #4823, #5005 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4825 `K <- (Ba<=0, Fe<=0, ID<=5, Mg<=0.9, Si<=0.3) [RHS<=0.6]` | #5499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #4830, #4924 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4831, #4832, #4833, #4870, #4925, #5097, #5104, #5282, #5283, #5478 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #4927, #5231, #5482 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4836 `K <- (Al<=0.2, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4909, #4936, #5116, #5126 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #4838 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #5286 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4845 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #4899, #5151, #5246, #5474 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4854 `K <- (Ca<=1, Mg<=0, Na<=0.9, Si<=0.5) [RHS<=0.6]` | #4851, #5358, #5443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4855, #5444, #5457, #5459 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4857 `K <- (Ca<=2, Mg<=0.9, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4954, #5030, #5062, #5326 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4893, #5039, #5040, #5061, #5365, #5367 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4861, #5081, #5431 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5250 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4863, #4864 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4865 `K <- (Al<=0.9, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #5360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5084 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4866, #5083, #5395, #5432 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #4963 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5085, #5266 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5007, #5183, #5184, #5186, #5187, #5189 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #4887, #5174, #5203, #5204, #5205, #5206 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4979, #4981, #5045, #5067, #5366 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4890 `K <- (Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4892 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #5440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #4895, #5060, #5362, #5363 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5018 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #4897, #5271, #5307 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254, #5264 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5071 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4912 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #5095 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4931 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4932, #5012 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5172 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #4933, #4935, #5021, #5236, #5270 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4951 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4955, #4982, #5058, #5436 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5031, #5192, #5352, #5446 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5386 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4965, #4984, #5052, #5108, #5426 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #4967, #4988, #5212, #5213, #5427 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5119 `K <- (Al<=0.8, ID<=8, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4971, #4972, #4973, #5120, #5121 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976, #5029 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4977 `K <- (Al<=0.8, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.6]` | #4980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5460 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #4978, #5433 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5356 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4985, #5385 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5129, #5476 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5088 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #5001, #5092, #5223, #5227, #5294, #5295, #5336, #5337 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5010, #5037, #5046, #5064, #5177, #5185, #5348, #5438 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5074 `K <- (Ba<=1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5027, #5149, #5178 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5032 `K <- (Al<=0.8, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.6]` | #5462, #5466 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5036, #5066, #5180, #5328, #5343, #5361, #5364, #5437 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5038, #5042, #5043, #5179, #5182, #5344, #5345, #5346, #5439, #5442 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5181 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5044, #5347, #5441 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5415 `K <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.2) [RHS<=0.6]` | #5048, #5049, #5050, #5051, #5217, #5430 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5053, #5054, #5371, #5384, #5411, #5428, #5429 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5068 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #5141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5309 `K <- (Ba<=1, Fe<=0, ID<=2, Na<=0.2) [RHS<=0.6]` | #5096 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5098 `K <- (Ba<=1, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5122 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5101, #5105, #5338 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5495 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #5111 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5127 `K <- (Al<=0.5, ID<=4, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5136, #5491 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5130 `K <- (Al<=0.1, ID<=5, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5139, #5265, #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5131 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #5486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5140 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5142 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5193 `K <- (Al<=0.3, Ba<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5171, #5197, #5273 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5195 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #5269 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5234 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #5297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5281 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #5251, #5396 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5261, #5263 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5353 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #5408 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5404, #5410 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5452 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5397 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5525, #5547, #5557, #5590, #5597, #5600, #5633, #5706, #5732 | condizione ridondante × 9 |
| RHS=K, soglia 0.5 | #5503 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #5606, #5660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5504 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #5723, #5742 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5509 `K <- (Al<=0.1, ID<=8, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #5510, #5537, #5603, #5624, #5628, #5689 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #5640 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5511, #5544, #5621, #5692, #5738 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5513, #5529, #5543, #5629, #5642, #5704 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5733 `K <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5630, #5685, #5705, #5715, #5716, #5737 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5591 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #5516, #5674 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5522 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #5579, #5580, #5583, #5615, #5676, #5701, #5703, #5722 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5561 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #5535, #5596, #5679, #5682, #5710 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5707 `K <- (Ba<=0, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5536, #5680, #5711 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5552 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #5566, #5569, #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5558 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #5626, #5693, #5740 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5559 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #5592, #5608, #5724, #5741 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5670 `K <- (Al<=0.1, Ca<=1, ID<=9, Mg<=0) [RHS<=0.5]` | #5571 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5616 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #5650, #5668 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5754 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #5794, #5852, #5858, #5914, #5917 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #5821 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #5759, #5767, #5872, #5874 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5804, #5915 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #5939 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5933, #5956, #5967, #5989, #6048, #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5937 `K <- (Al<=0.7, ID<=9, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #6036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5938 `K <- (Al<=0.7, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #6035, #6047, #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #5945 `K <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.3]` | #5954 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5949 `K <- (Al<=0.1, Ba<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5966, #6050 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5955, #6037, #6043, #6055 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #6020 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #6005, #6006, #6007 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #6090 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6069, #6112, #6125, #6129, #6135 | condizione ridondante × 5 |
| RHS=K, soglia 0.2 | #6071 `K <- (Al<=0.3, ID<=9, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #6078, #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6072 `K <- (Al<=0.8, ID<=9, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6073, #6113, #6238, #6245, #6256, #6262, #6268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #6076 `K <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #6110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6236 `K <- (Ba<=1, ID<=8, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #6132 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6468, #6469 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #6461 `Ca <- (Ba<=0, Si<=0.9) [RHS<=9]` | #6464, #6466 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #6471 `Ca <- (Na<=0.6) [RHS<=8]` | #6474, #6477, #6479 | condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #6472 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6482 `Ca <- (Al<=0.6, Mg<=0.9) [RHS<=8]` | #6483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6485, #6486, #6487 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #6540 `Ca <- (Na<=0.9, Si<=0.9, Type<=2) [RHS<=7]` | #6488, #6496, #6497, #6515, #6516, #6530 | sbilanciata × 6 |
| RHS=Ca, soglia 7 | #6489 `Ca <- (ID<=9, Si<=0.9) [RHS<=7]` | #6519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6492 `Ca <- (Mg<=0.9, Na<=0.6) [RHS<=7]` | #6490 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6494 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #6522, #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6518 `Ca <- (K<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6498, #6517 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6520 `Ca <- (Al<=0.2, ID<=9, K<=0.4) [RHS<=7]` | #6501 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6531 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #6508, #6511 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6527 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #6510 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6528, #6539, #6541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #6523 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #6524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6526 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #6535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6529 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6587, #6601, #6631 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6548 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #6564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6565, #6572, #6609, #6623 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6550 `Ca <- (Al<=0.7, K<=0.1, Si<=0.9) [RHS<=6]` | #6610, #6624 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6551 `Ca <- (Al<=0.9, K<=0.3, Si<=0.1) [RHS<=6]` | #6552, #6556 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6554, #6567, #6634 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6559 `Ca <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=6]` | #6558, #6630 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6614 `Ca <- (K<=0.5, Na<=0.9, Si<=0.9) [RHS<=6]` | #6560, #6607, #6608, #6613, #6615 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6581 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #6561, #6569, #6605 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6574 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #6621 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6598 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6585 `Ca <- (Ba<=0, Na<=0.6, Si<=0.9) [RHS<=6]` | #6595, #6596, #6617, #6618 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6628 `Ca <- (Al<=0.4, K<=0.4, Si<=0.9, Type<=4) [RHS<=6]` | #6599, #6611 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6600, #6633 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6612 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.9) [RHS<=6]` | #6627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6636 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #6695, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6637 `Ca <- (Al<=0.9, ID<=4, Na<=0.4) [RHS<=5]` | #6737, #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638, #6807 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6639 `Ca <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=5]` | #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6640 `Ca <- (Al<=0.1, ID<=9, Na<=0.9) [RHS<=5]` | #6808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6738 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #6641, #6823 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6830 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #6644, #6650, #6673, #6717, #6720, #6753, #6763, #6789 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6647, #6686, #6694, #6769 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6658, #6659, #6661, #6662, #6698, #6701, #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667, #6745 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6653, #6826, #6828 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6654 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.9, Type<=3) [RHS<=5]` | #6760, #6801, #6827 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6778, #6781, #6792 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6786 `Ca <- (K<=0.9, Na<=0.6, Si<=0.2) [RHS<=5]` | #6666, #6674, #6684, #6764, #6768, #6777, #6831 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6668 `Ca <- (ID<=9, K<=0.5, Si<=0.2) [RHS<=5]` | #6723, #6821 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6724 `Ca <- (Al<=0.6, ID<=9, Si<=0.3) [RHS<=5]` | #6669, #6824 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6705 `Ca <- (ID<=9, K<=0.1) [RHS<=5]` | #6670, #6747 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6783 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.9, Type<=2) [RHS<=5]` | #6671, #6750, #6785, #6802 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6752, #6762 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6677 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #6683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751, #6761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6755, #6765 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6756, #6766 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6790 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #6682 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6685, #6794 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6696 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #6691 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6692 `Ca <- (Al<=0.5, K<=0.1, Na<=0.9, Type<=0) [RHS<=5]` | #6728 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6806 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6721, #6793 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6711 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #6719, #6787, #6832 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6754, #6758 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6725 `Ca <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=5]` | #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6742 `Ca <- (K<=0.2, Mg<=0.9, Type<=3) [RHS<=5]` | #6771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6774, #6795 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6757 `Ca <- (Al<=0.5, Ba<=0, Na<=0.9, Si<=0.3) [RHS<=5]` | #6767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6784 `Ca <- (Mg<=0.4, Na<=0.6, Si<=0.9, Type<=4) [RHS<=5]` | #6825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6816 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6811 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6813 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #6814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6845 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0) [RHS<=4]` | #6835, #6856, #6872, #6966 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6837, #6880, #6884, #6901, #6902, #6960, #6971, #6993, #6994, #6999, #7014 | condizione ridondante × 11 |
| RHS=Ca, soglia 4 | #6838 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #6904, #6967, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #6905 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #6840, #6968, #7017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6963 `Ca <- (Al<=0.9, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6846, #6848, #6857, #6858, #6859, #6860, #6885, #6886, #6896, #6899, #6919, #6933, #6938, #6939, #6985, #6987, #7009 | condizione ridondante × 9; sbilanciata × 8 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6976, #6977 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #6906 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.1) [RHS<=4]` | #6852, #6861, #6959, #6965, #6970 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6853 `Ca <- (Ba<=2, Mg<=0.9, Na<=0.3, Type<=2) [RHS<=4]` | #7002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6949 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.4, Type<=1) [RHS<=4]` | #6862, #6907 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7013 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #6866 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913, #6975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6988 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #6876 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6877 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=4]` | #6920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6878 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.1) [RHS<=4]` | #6903, #6941 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6883 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6889 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.9) [RHS<=4]` | #6930, #6981 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6890 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=4]` | #6897 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6891 `Ca <- (K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6954, #6979, #6990 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6892 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=4]` | #6980 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #6895, #7006 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6898, #6962 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6946 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.5, Type<=0) [RHS<=4]` | #6914 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6924 `Ca <- (ID<=9, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6937 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6926 `Ca <- (ID<=4, K<=0.3, Na<=0.3) [RHS<=4]` | #6927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6936 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #6957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6942 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #7010 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6953, #6991 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000, #7001 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6982 `Ca <- (Al<=0.2, ID<=9, K<=0.3, Si<=0.9) [RHS<=4]` | #6997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #7008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7021 `Ca <- (Al<=0, ID<=9, Na<=0.9) [RHS<=3]` | #7192, #7352 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7023 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7025, #7031, #7064, #7071, #7231, #7322, #7388, #7439, #7468 | sbilanciata × 6; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7027 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #7030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7029, #7315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7033 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #7193, #7396 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7034 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #7043, #7063, #7096, #7099, #7110, #7190, #7196, #7197, #7199, #7337, #7341, #7354, #7356, #7357, #7358, #7373, #7377, #7381, #7419, #7426, #7427, #7459, #7483 | condizione ridondante × 23 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7161, #7331, #7335, #7378, #7422 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7274, #7324, #7376, #7424, #7425 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7423 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7045, #7046, #7094, #7095, #7167 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047, #7170, #7280, #7298 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7412 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #7048, #7176, #7252, #7368 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7049 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7052 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #7051, #7118, #7120 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7054 `Ca <- (ID<=1, K<=0.4, Si<=0.9) [RHS<=3]` | #7461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7055 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #7295 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7058, #7293, #7294, #7404 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7265, #7395 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7059 `Ca <- (ID<=3, K<=0.9, Si<=0.3) [RHS<=3]` | #7125, #7292, #7383 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7269 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7139 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #7061, #7140, #7149, #7445 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7375 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7142, #7235 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7067, #7165, #7472 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7464 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=3]` | #7068, #7171, #7173, #7180, #7186, #7254, #7409 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7069 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #7072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7467 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #7073 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7470 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #7074 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7075 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #7316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7076 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #7082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7078 `Ca <- (Al<=0.7, Ba<=0, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7163 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7079 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7080, #7183, #7300 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7365 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7081, #7083, #7127, #7169, #7360, #7371, #7476 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7084 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #7086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7085 `Ca <- (Al<=0.4, K<=0, Na<=0.9, Si<=0.5) [RHS<=3]` | #7214 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7087 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #7343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7157 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Si<=0.5) [RHS<=3]` | #7092 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7093, #7168, #7420, #7479 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7135 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #7098, #7137, #7212 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7100, #7184, #7392 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7217 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7104 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #7379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7107, #7211, #7218 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223, #7338, #7350 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7115, #7397 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7259 `Ca <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7116 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7238 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7117, #7398, #7399, #7456 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7288 `Ca <- (ID<=9, K<=0.2, Na<=0.8, Si<=0.9) [RHS<=3]` | #7119, #7289, #7290 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7121 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #7260 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7122 `Ca <- (ID<=9, Na<=0.9, Si<=0.2, Type<=0) [RHS<=3]` | #7287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7123 `Ca <- (ID<=9, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7452 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7229 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #7126, #7256 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7129 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #7429 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7134 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #7210, #7362 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7138 `Ca <- (Al<=0.1, K<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7204 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7141 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #7349 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7201 `Ca <- (Al<=0.3, K<=0.9, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7144, #7219 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7147 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7150 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #7220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7155 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.7) [RHS<=3]` | #7266, #7402 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7156 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #7430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7158 `Ca <- (Al<=0.9, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7271, #7336, #7380, #7471 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7166, #7242, #7247, #7305, #7309, #7310, #7414, #7432, #7436 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7253 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=3]` | #7174, #7175, #7194, #7227, #7255, #7264, #7278 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7408 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7177, #7297 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7465 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=3]` | #7178 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7179, #7281, #7282 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7182, #7185, #7364, #7384 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7221, #7363 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7346, #7361, #7370 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7203 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7206 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7248, #7249, #7250, #7317, #7318, #7319 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7302 `Ca <- (K<=0.2, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7230, #7415, #7437, #7477 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7233 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=3]` | #7299, #7416, #7440, #7444, #7474 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7237 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7241, #7296, #7304, #7306, #7320, #7442 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7307 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=3]` | #7243, #7246, #7475 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308, #7312, #7313, #7314 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7251 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.7, Type<=2) [RHS<=3]` | #7323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7385 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7267, #7401, #7406 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7403 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Si<=0.5) [RHS<=3]` | #7268, #7400 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7270 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #7405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7279 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #7285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7473 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.9, Si<=0.6, Type<=3) [RHS<=3]` | #7283 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7478 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7433 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=3]` | #7321, #7413, #7435 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7325 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #7329, #7330 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7334 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=3]` | #7332, #7333 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7443 `Ca <- (Al<=0.9, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7387, #7389 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7449 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7453 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.3) [RHS<=3]` | #7454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7496 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #7906, #7956, #7957 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7499, #7785 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7500 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #8193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7501 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0) [RHS<=2]` | #7579, #7678, #7831, #7853, #7903, #8059, #8198, #8288 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7502, #7564 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7503 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7783 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7504 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7576, #7789, #7848 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7506 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7575, #7784, #7791, #8058, #8135 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7645 `Ca <- (Al<=0.5, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7509, #7596, #7651, #8147 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7646 `Ca <- (Al<=0.1, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #7510, #7599, #8233 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7511 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.3) [RHS<=2]` | #7516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7668 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7656, #7669, #7753, #7877, #8060, #8176, #8241 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8247 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Si<=0.7) [RHS<=2]` | #7513, #8036 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8171 `Ca <- (ID<=9, K<=0.1, Na<=0.9, Si<=0.3) [RHS<=2]` | #7514, #7661, #7663, #8061, #8248 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #7744 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7519 `Ca <- (Ba<=1, ID<=9, Mg<=0, Si<=0.3) [RHS<=2]` | #8086 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7565 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #7521, #7522, #7528, #7530, #7552, #7559, #7561, #7578, #7584, #7616, #7620, #7621, #7624, #7629, #7697, #7709, #7712, #7713, #7714, #7715, #7732, #7747, #7758, #7792, #7795, #7798, #7799, #7803, #7811, #7812, #7816, #7819, #7821, #7834, #7847, #7871, #7875, #7883, #7885, #7896, #7897, #7907, #7935, #7936, #7978, #8011, #8015, #8016, #8018, #8048, #8049, #8065, #8072, #8077, #8079, #8080, #8081, #8085, #8097, #8102, #8138, #8144, #8178, #8179, #8219, #8223, #8272, #8280, #8281, #8286, #8287, #8289, #8292, #8303, #8312 | condizione ridondante × 69; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #7523 `Ca <- (Al<=0.8, Ba<=1, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7838, #8257 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7591 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7531, #7532, #7657, #8024 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7870 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #7533, #7634, #7658, #8014 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8298 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7534, #7535 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7538 `Ca <- (Ba<=1, ID<=2, Mg<=0.9, Na<=0.2) [RHS<=2]` | #8300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7696 `Ca <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=2]` | #7539, #7746, #7985 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #8001, #8042 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7914 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7543 `Ca <- (Al<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7545 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #8012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7547, #7731, #7780, #7915, #7916, #7971, #8115, #8199, #8283, #8290 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7551 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #8032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7553 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=0.9) [RHS<=2]` | #7655, #8062, #8253 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7554 `Ca <- (ID<=9, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #7665, #8186, #8320 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7557 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #8073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7558, #7974 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7814 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7560, #7563, #7703, #8007, #8076, #8216 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7976 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #8078, #8314 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7700 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7566, #7716 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7567 `Ca <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7582 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #7568, #7774, #8149, #8162 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7570 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8258 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7572, #7583 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7953 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577, #7602, #7605, #7694 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7737, #7958 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7586, #7587, #7606, #7672, #7736, #7764, #7948 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7685 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7588, #7604, #7766 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7614 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7589, #7610, #7612, #7615, #7684, #7740, #7765, #7967, #7968, #7970, #8165 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7590 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7664, #7756 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8177 `Ca <- (ID<=9, K<=0.9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7592, #7593, #7873, #7890, #8175 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7933 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7594, #8094 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #7597, #7601, #7820, #8181 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8103 `Ca <- (Al<=0, ID<=9, Si<=0.1) [RHS<=2]` | #7598, #7642, #8005, #8030, #8034, #8035, #8242 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #8180 `Ca <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7959 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7608, #7609, #7679, #7681, #7682, #7690, #7763, #7961 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7611, #7675 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7613, #7966, #7969 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7633 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #7635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7640 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.9) [RHS<=2]` | #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7643, #7891, #7927, #8088 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7840, #7987, #8031 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #8096, #8146 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7649 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7654 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7652, #8148 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7659, #8224, #8305, #8306 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8229 `Ca <- (Al<=0.5, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #7660, #7888, #8185, #8252, #8321 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7662, #8307 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7666 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #7886, #7887, #8066, #8240 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #7674 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7670, #8311 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7676, #7850 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #7735, #7759 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7680 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #7960, #8167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7683 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7706, #7719, #8150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7686 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7734, #7942, #8170 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7692, #7695, #7741, #7768, #7769 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8313 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #7689, #8074, #8158, #8308 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7854 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #7691 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8188 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #7699, #7938 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #7701, #7705, #7760, #7761, #8117, #8127, #8128, #8137, #8200 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7857 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7707, #8195 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #8282 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #7720, #8151 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7723 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7722 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8215 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7724, #7770 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7899 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #7725 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8284 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #8291 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7895 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729, #8139, #8274 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7733, #7865, #8201, #8202 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7738 `Ca <- (Al<=0.9, Ba<=1, K<=0, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #8026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7739 `Ca <- (Al<=0.4, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7748 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=2]` | #7836, #7986, #8116 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #7749, #7750, #7751, #7762, #8119, #8133 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7767 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7754 `Ca <- (ID<=9, K<=0.1, Na<=0.8, Si<=0.9, Type<=0) [RHS<=2]` | #7755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8222 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7771, #7923, #7924, #8220, #8260, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #8161 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8114 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773, #8190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7775 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #7778, #8053 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8052 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #7776, #8125, #8204, #8207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7852 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7777, #7779, #8153, #8264 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7963 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7787, #7940 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #7788, #7965, #8278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7790, #8205, #8263, #8265 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7796 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #7800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7805 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #8156 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7809 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #7806, #7945, #8160 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #8157, #8163 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7813 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #7939 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7817, #7833, #7880, #8174, #8228, #8239 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7830 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7825, #7861 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7826, #8267 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8121, #8123, #8203, #8206, #8262, #8266 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7828 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #8054 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7829 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #8210 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7832, #7931, #7932, #8089, #8092, #8093, #8095 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8104 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #7835 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7989 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7839, #7997 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7841 `Ca <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #8255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7889 `Ca <- (Al<=0.1, ID<=9, Na<=0.1, Si<=0.7) [RHS<=2]` | #7842 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7878 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7845, #8297 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8302 `Ca <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=2]` | #7846 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7911 `Ca <- (Al<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7851 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7855, #8118, #8122, #8126, #8131, #8209 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #8050, #8120, #8270 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7864 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8208, #8271 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7869 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #8285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8231 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7874 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8069 `Ca <- (Ba<=0, ID<=9, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #7908, #8070, #8071 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7926 `Ca <- (ID<=9, K<=0.9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7929, #8090 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7930 `Ca <- (ID<=3, K<=0.6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8187 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #7937 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7972 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=2]` | #7943, #7950 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7944 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.9, Si<=0.1) [RHS<=2]` | #7954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7947 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #8152 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7951 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #7973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7955 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #7952, #8159 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964, #8276 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7990 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7996 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8009 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #8010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8023 `Ca <- (K<=0, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #8316, #8317 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8083 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #8027, #8084 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8082 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8028, #8309 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029, #8075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8055 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #8057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8056 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #8124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8106 `Ca <- (Al<=0.5, ID<=1, Si<=0.9) [RHS<=2]` | #8235 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8112, #8113, #8130, #8134 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #8129, #8136 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8154 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=4) [RHS<=2]` | #8166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #8184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8232 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Si<=0.4) [RHS<=2]` | #8227, #8234 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8268 `Ca <- (Al<=0.9, Ba<=1, K<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8325 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8939 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9151 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9129 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8331 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #8453 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #8500, #8502, #9010, #9264 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8607 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8334, #8519, #9059 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8471 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #8336, #8687, #9230, #9377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8685 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8337, #8456, #8667 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8706 `Ca <- (Al<=0.4, ID<=9, K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=1]` | #8339, #8341, #8349, #8651, #8703, #8978, #8985, #9027 | sbilanciata × 6; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9087 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #8340, #8515, #8516, #8608, #8613, #9067, #9195, #9222, #9255, #9375, #9385 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #8342 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8348 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #8344, #8346, #8352, #8360, #8361, #8983 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8616 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #8345, #8388, #8389, #8391, #8622, #8681, #9259, #9260, #9262, #9296 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8459, #8625, #9002 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8350 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #8460 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8351 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #8454, #8458, #8688, #8690 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8354 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #9025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9072 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #8355 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8356 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.3) [RHS<=1]` | #8689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8357 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=1]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9062 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #8364, #8494, #8513, #9011, #9013, #9015, #9384 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9092 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #8368, #8373, #8466, #8467, #8476, #8480, #8489, #8552, #8581, #8582, #8679, #8684, #8730, #8742, #8743, #8744, #8752, #8778, #8780, #8791, #8793, #8795, #8874, #8935, #8937, #8955, #8958, #8962, #8964, #8966, #9064, #9081, #9113, #9121, #9128, #9158, #9184, #9229, #9245, #9251, #9270, #9287, #9289, #9318, #9319, #9354, #9356, #9366, #9367, #9376, #9435, #9436, #9437, #9443, #9444, #9450, #9459, #9464, #9472, #9478 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8374 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8381, #8399, #8405, #8422 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8376 `Ca <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=1]` | #8416 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8415 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8380 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8403, #9170, #9178, #9179 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8382 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=0.9, Si<=0.9) [RHS<=1]` | #9373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8383 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8414, #9039 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #9026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8387, #8649, #8980, #8988 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9106 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8390, #9100, #9104 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9256 `Ca <- (Al<=0.9, ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #8392, #9257 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9398 `Ca <- (Al<=0.7, ID<=1, K<=0.9, Si<=0.4) [RHS<=1]` | #8393, #8524, #8972, #8975, #9085 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8395 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9014 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8410 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8398 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9032 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8401, #9031 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9070 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #8402, #9012, #9033 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9036 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8406, #8409 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8413 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8417 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=1]` | #8419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8418, #8420, #9364 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8426 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #8428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9456 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #8433, #8870, #9029, #9172, #9180, #9278 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8435, #8869, #8892, #9167, #9243 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8437 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8517, #9077 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8997 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #8441, #8442, #8979, #9003, #9004, #9088 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8443, #8645, #8647, #8977 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8663 `Ca <- (Al<=0.9, ID<=9, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8444, #8635 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8657 `Ca <- (Al<=0.9, ID<=8, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=1]` | #8445, #8633, #8636 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8446 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8448 `Ca <- (ID<=9, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8637 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=1]` | #8449, #8634, #8640, #9091 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9021 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #8455, #8597 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8464 `Ca <- (ID<=8, K<=0.9, Mg<=0, Si<=0.1) [RHS<=1]` | #8686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8465 `Ca <- (ID<=7, K<=0.9, Mg<=0, Si<=0.2) [RHS<=1]` | #8675 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8468 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #8614, #8696, #9320 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8469 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #8699, #9343, #9388 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9291 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #8470, #8707, #9108 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8473, #8481, #8714, #8867, #9466 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #8484, #9203, #9404, #9420 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9185 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #8475, #8477, #9401 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8479 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #9206 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8486 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8485, #8544, #8749, #8754, #8760 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8488, #8735, #8736, #8894, #8896 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #8746, #8897, #8963, #9125, #9133, #9134, #9143, #9219, #9247, #9306, #9467, #9471 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9055 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #8491, #8492, #9188, #9468 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8628 `Ca <- (ID<=5, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8495, #8503, #8694, #8702 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9378 `Ca <- (Al<=0.3, ID<=9, K<=0, Si<=0.3) [RHS<=1]` | #8496 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8615 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #8497, #9101, #9328 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9396 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #8501, #8509, #8520, #8521 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8504 `Ca <- (Al<=0.2, ID<=9, K<=0, Na<=0.3, Si<=0.9) [RHS<=1]` | #8506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8510 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8511, #8595, #9018, #9393 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9073 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #8522, #8525, #8617, #8621, #8680, #8970, #8971, #9007, #9084, #9095, #9107, #9231, #9265, #9321, #9327, #9382, #9394, #9451 | condizione ridondante × 10; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8611 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8523, #9098 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527, #8530, #8820, #8830, #8853 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8821, #8839, #8855, #9123, #9302 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8826 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8816, #8854, #8865 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9213 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #8531, #8831, #9214 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8532 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=0.9, Type<=1) [RHS<=1]` | #8533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8534 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.5, Na<=0.7, Si<=0.8, Type<=1) [RHS<=1]` | #8535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9346 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=1]` | #8536, #9348 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8537, #8539, #8852, #8858 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8841 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8538, #8840 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8545 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.8, Type<=1) [RHS<=1]` | #8540, #8541 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8546, #8590, #8631, #9189 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8548 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8787, #8799 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #9244, #9309, #9310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8797 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8553, #8887 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8556 `Ca <- (Ba<=1, K<=0, Mg<=0.9, Na<=0.2, Si<=0.1) [RHS<=1]` | #9083 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8558 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #8818, #8825, #8833, #9407 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8559 `Ca <- (Ba<=0, K<=0.3, Mg<=0.9, Na<=0, Si<=0.6) [RHS<=1]` | #8718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8560 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8561, #8836, #8843, #8849, #8857, #9157, #9418 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8562 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8866 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9236 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #8566, #8695, #8790, #8792, #8794, #8873, #8875, #8936, #9196, #9250, #9353, #9355, #9399, #9461 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #9052 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #8572, #8586 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8574 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #8585, #9413 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8576 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #8575, #8579 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8577 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #8584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8580, #8721, #8729, #9463 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9019 `Ca <- (Ba<=1, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8596 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8601 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8599, #9368 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8602 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9334, #9357, #9358 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9043 `Ca <- (Ba<=1, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #8604 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8619, #9103, #9295, #9297 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8627 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8711 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8692 `Ca <- (Al<=0.7, ID<=4, K<=0.9, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8629, #9001 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9383 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #8630 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9254 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8639, #8670, #9090 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8994 `Ca <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8641, #8652, #8655, #8981 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8986 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8643, #8653, #8984 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8976 `Ca <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8644, #8648 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8650 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8654 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9000 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8656, #8996 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9261 `Ca <- (Al<=0.6, ID<=3, K<=0.5, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8658, #9266 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8661 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8705 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8662, #8666, #8673 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8701 `Ca <- (Al<=0.5, ID<=5, K<=0.2, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8664 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8669 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8676 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=0.9, Si<=0.6) [RHS<=1]` | #8677, #8683 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9381 `Ca <- (Al<=0.2, ID<=9, K<=0, Si<=0.7) [RHS<=1]` | #8682 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8693 `Ca <- (Al<=0.8, ID<=4, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8709 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #9483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9275 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8710, #9276, #9277, #9298, #9299 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8740, #8893, #9462, #9465 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8719 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8782, #8804 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #9419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8731 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8733 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #8732, #8766, #8895 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8734 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8741 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #8737, #8753, #9473 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8747 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8751, #9146 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #8812 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8756, #9147 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8757 `Ca <- (Al<=0.5, K<=0.9, Mg<=0, Na<=0.7, Si<=0.2) [RHS<=1]` | #8884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8957 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #8758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8959 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #8762, #8767, #8781, #9127, #9183 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8768 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8764, #9150 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9050 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #8774, #8775, #8885, #8913, #8917, #8919, #9162, #9273, #9411, #9412 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8777 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #8899, #8930 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9159, #9163, #9314 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9447 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #8785, #9139 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9428 `Ca <- (Al<=0, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8786, #9124 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8796 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9434 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #8798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #8803, #9122 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9204 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.3, Type<=3) [RHS<=1]` | #8805, #9215 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8808 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8835, #9205 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9405 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8810, #8834, #9210, #9211, #9212 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #8811, #9216 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8814 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8817 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #8822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8832 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #8823, #8851 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8842 `Ca <- (Al<=0.6, Ba<=0, K<=0.3, Mg<=0.9, Na<=0, Si<=0.9) [RHS<=1]` | #9350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8844 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9421 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8862, #9208, #9218, #9351 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8927 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8908, #8909, #9460 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8878 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8928 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8879 `Ca <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8883, #8911, #8918 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8925 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8924 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8890, #8922, #8926 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9097 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8891, #8990, #9096, #9105, #9322 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8898 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #8903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9284 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8900, #8904 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8901 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8929 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8902, #8921, #8923 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8906 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9475 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8910, #8931, #9476 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8914 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #9301, #9312 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9271 `Ca <- (K<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #8933, #8934, #9272, #9280, #9482 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8940 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #8941, #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8965 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #9470 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #8974, #9365, #9452 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8993, #8999 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9005 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #9006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9030 `Ca <- (Ba<=1, ID<=3, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #9041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9044 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #9177, #9228 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9057 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #9194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9111 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9116, #9130, #9220 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9118 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #9131, #9132, #9155, #9249, #9307 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #9438 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9135 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9152 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9164 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #9315, #9316, #9317 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9207 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #9209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9232 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #9323, #9391 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #9233, #9234 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9253 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9252, #9308 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9283 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9340 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #9279, #9341 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9281 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #9285, #9286, #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9332 `Ca <- (Ba<=0, ID<=9, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #9339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9336 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #9333, #9335 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9403 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9345, #9347 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9408 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #9349, #9409 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9359 `Ca <- (Al<=0.9, Ba<=0, ID<=9, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.8) [RHS<=1]` | #9360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #9416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #9424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9477 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9479 `Ca <- (Al<=0.2, K<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9491 `Ca <- (Al<=0, ID<=9, Mg<=0.3, Na<=0.3, Si<=0.5) [RHS<=0]` | #9515, #9516, #9517, #9522, #9526, #9606, #9627, #9700, #9717, #9724, #9728, #9730, #9731, #9747, #9772 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #9492 `Ca <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #9698, #9699, #9725, #9726 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #9985 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #9493, #9495, #9497, #9509, #9531, #9532, #9541, #9548, #9552, #9556, #9591, #9592, #9732, #9736, #9761, #9855, #9878, #9905, #9918, #9949, #9967, #9973 | condizione ridondante × 22 |
| RHS=Ca, soglia 0 | #9536 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #9496, #9499, #9500, #9502, #9518, #9519, #9520, #9594, #9644, #9653, #9654, #9656, #9704, #9705, #9706, #9716, #9722, #9743, #9751, #9753, #9765, #9821, #9822, #9907, #9912, #9916, #9919, #9921, #9925, #9927, #9941, #9942, #9944, #9946, #9947, #9948, #9961, #9962, #9966, #9969 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9600 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9562 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #9602, #9744 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9563 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9565, #9566, #9609, #9622, #9681, #9682 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9696 `Ca <- (Al<=0.4, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9567, #9735 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9587 `Ca <- (Al<=0.4, ID<=1, K<=0, Na<=0.2) [RHS<=0]` | #9595, #9607, #9608, #9630, #9636, #9639, #9640, #9641, #9649, #9650, #9651, #9657, #9695, #9752, #9754, #9812, #9815, #9922 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9813 `Ca <- (ID<=2, K<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #9603, #9618, #9637, #9638, #9660, #9662, #9697, #9745, #9746, #9774 | condizione ridondante × 10 |
| RHS=Ca, soglia 0 | #9611 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #9710, #9713 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9624 `Ca <- (Al<=0.3, ID<=3, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0]` | #9643, #9652, #9659, #9936, #9938, #9939 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #9748 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9701, #9715, #9723, #9734, #9827, #9842, #9854, #9920, #9943 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9934 `Ca <- (ID<=1, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #9703 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9923 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #9709 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9712, #9937 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9720 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #9721, #9733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9757 `Ca <- (Al<=0.2, ID<=2, K<=0, Mg<=0.1, Si<=0.9) [RHS<=0]` | #9766, #9767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9783 `Ca <- (Al<=0.2, K<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #9785, #9826, #9847, #9849, #9995 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9797 `Ca <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.2, Type<=1) [RHS<=0]` | #9840 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9823 `Ca <- (Al<=0.1, K<=0, Mg<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0]` | #9833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9825 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #9846, #9852, #9853 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9870 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #9872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9877 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #9895, #9897 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9926 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #9940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10003 `Ba <- (Ca<=9) [RHS<=3]` | #10001, #10005, #10006, #10007, #10009 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10156 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #10012, #10080, #10111, #10162, #10187, #10218 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #10241 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #10013 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10242 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #10014 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10069, #10181 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10203 `Ba <- (Al<=0.1, K<=0.7, Na<=0.9) [RHS<=2]` | #10022, #10124 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10207 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #10023 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10026 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #10205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10110 `Ba <- (Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #10028, #10208 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10031 `Ba <- (Al<=0, Si<=0.9, Type<=1) [RHS<=2]` | #10041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10033 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #10036, #10212 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10073, #10090, #10167, #10192, #10193, #10221, #10249 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10039 `Ba <- (Ca<=1, K<=0.8, Na<=0.9, Si<=0.3) [RHS<=2]` | #10035, #10087, #10091, #10107 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10042 `Ba <- (Al<=0.2, K<=0.9, Na<=0.9, Si<=0.8, Type<=4) [RHS<=2]` | #10082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10043 `Ba <- (Al<=0.3, K<=0.9, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #10046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10045 `Ba <- (Al<=0.4, K<=0.7, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #10081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10048, #10059, #10158, #10173, #10200, #10201, #10206 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10049, #10094, #10211, #10214 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10050 `Ba <- (Ca<=2, K<=0.7, Si<=0.7, Type<=4) [RHS<=2]` | #10101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10220 `Ba <- (K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10067, #10068, #10113, #10149 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10143 `Ba <- (Ca<=4, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10116 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10057 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #10133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10223 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #10061, #10146, #10147, #10165, #10168, #10175, #10177, #10195, #10196, #10197, #10226 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10119 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0.9) [RHS<=2]` | #10062, #10095, #10213, #10248 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10063 `Ba <- (Al<=0, Mg<=0.9, Type<=1) [RHS<=2]` | #10222, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10064 `Ba <- (Ca<=2, ID<=9, Si<=0.7) [RHS<=2]` | #10066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10070 `Ba <- (Al<=0.3, Ca<=1, K<=0.9, Na<=0.9, Si<=0.5) [RHS<=2]` | #10086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10085, #10142 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10140 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10078 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #10238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10079 `Ba <- (K<=0.2, Na<=0.9, Si<=0.9) [RHS<=2]` | #10236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10138 `Ba <- (K<=0.9, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #10083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10190 `Ba <- (Ca<=2, Na<=0.6, Si<=0.9, Type<=4) [RHS<=2]` | #10084 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10172 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=0.9) [RHS<=2]` | #10088, #10186 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10228 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #10092, #10210 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10096 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10097 `Ba <- (Al<=0.9, K<=0.7, Si<=0.9, Type<=1) [RHS<=2]` | #10185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10216 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #10099 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10125 `Ba <- (Al<=0.2, K<=0.7, Na<=0.9, Si<=0.9) [RHS<=2]` | #10100, #10171 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10102 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10105 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #10184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10219 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10106, #10180, #10188, #10230 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10204 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #10123, #10170 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10128 `Ba <- (Al<=0.2, K<=0.9, Na<=0.7, Si<=0.7) [RHS<=2]` | #10130, #10131 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10132, #10141, #10151 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10217 `Ba <- (Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10136, #10189 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10137 `Ba <- (K<=0.9, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #10139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10144, #10157 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10160 `Ba <- (Al<=0.9, ID<=9, Si<=0.9) [RHS<=2]` | #10247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10209 `Ba <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=2]` | #10227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10237 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10607 `Ba <- (Ca<=1, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10256, #10518 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292, #10371 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10264, #10383, #10384, #10390, #10392, #10405, #10413, #10414, #10548, #10573, #10639, #10671 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10268 `Ba <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10316, #10487 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280, #10562, #10567 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10277, #10625 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10528 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10597, #10630, #10632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10663 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #10282, #10659 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10284, #10391, #10400, #10404, #10427, #10440, #10543, #10611 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10291, #10330, #10340, #10425, #10688 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10515 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #10286, #10346, #10347, #10348, #10349, #10350, #10352, #10353, #10416, #10417, #10418, #10419, #10420, #10421, #10422, #10423, #10424, #10436, #10497, #10526, #10535, #10537, #10540, #10541, #10542, #10600, #10610, #10615, #10668, #10669 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10288 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #10393, #10444 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10382 `Ba <- (K<=0.4, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10289, #10290, #10303, #10372, #10373, #10375, #10685, #10686, #10687, #10689 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #10293 `Ba <- (Ca<=2, K<=0.9, Na<=0.4, Si<=0.4) [RHS<=1]` | #10503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10294 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #10473, #10612 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10432, #10506 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10509 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10297, #10304, #10306, #10472 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10328, #10508 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10601 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #10299, #10570, #10572, #10666 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10621, #10652, #10653, #10655 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10511 `Ba <- (Al<=0.9, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #10305, #10504 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10311, #10362, #10462, #10555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10312 `Ba <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10313, #10466 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10366 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #10314, #10457, #10459, #10464 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10367 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.9) [RHS<=1]` | #10315, #10465, #10500, #10522, #10658 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10317, #10529, #10552 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10507 `Ba <- (Al<=0.9, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=1]` | #10321, #10447 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10365 `Ba <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=1]` | #10322, #10361, #10412 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10323 `Ba <- (Al<=0.9, ID<=9, K<=0.9, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10428, #10546 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10579 `Ba <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=1]` | #10324, #10453, #10602, #10656 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10325 `Ba <- (Al<=0.1, ID<=4, Na<=0.9, Type<=0) [RHS<=1]` | #10460, #10520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10326, #10458, #10461, #10683 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10329 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=1]` | #10334, #10618, #10660, #10661 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10332 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #10333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10342, #10354 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10605 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #10343, #10426 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10344 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #10401 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10512 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #10345, #10442, #10581 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10623 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=1]` | #10355 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10359 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10360 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10363 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10463, #10470, #10502 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10469 `Ba <- (Al<=0.8, ID<=7, Na<=0.6, Si<=0.3) [RHS<=1]` | #10364, #10471 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10387 `Ba <- (Al<=0.8, Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10380, #10633 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493, #10554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10388 `Ba <- (Al<=0.7, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #10606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10409, #10449 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10521 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10441 `Ba <- (Al<=0, Ca<=2, Mg<=0.9, Si<=0.5) [RHS<=1]` | #10637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10492 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #10448 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10450, #10519 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10631, #10657 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10603 `Ba <- (Ca<=1, ID<=9, K<=0.1) [RHS<=1]` | #10456, #10563 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10559 `Ba <- (Al<=0.3, ID<=9, Si<=0.9) [RHS<=1]` | #10468, #10475 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10476 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=0.9) [RHS<=1]` | #10474, #10480 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496, #10681, #10682 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10641 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #10501, #10651 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10523, #10550 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10527 `Ba <- (Ca<=2, Mg<=0.9, Na<=0.2, Type<=0) [RHS<=1]` | #10561, #10622 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10532, #10616, #10626 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10557 `Ba <- (Al<=0.6, ID<=9, Si<=0.3) [RHS<=1]` | #10560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10640 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10690 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #10692, #10762 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10694, #10708, #10812, #10859, #10918 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10863 `Ba <- (Al<=0.3, ID<=2, K<=0.9, Si<=0.1) [RHS<=0]` | #10695, #10752, #10753, #10765, #10767, #10768, #10770, #10798, #10799, #10846, #10848, #10913, #10915, #10928 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10696 `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10754, #10755, #10757, #10764, #10766, #10769, #10800, #10801, #10802, #10847, #10903 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10704 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #10849, #10860, #10861, #10916, #10926 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #10807 `Ba <- (Al<=0, Ca<=1, K<=0.2, Mg<=0.9) [RHS<=0]` | #10707, #10809 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10712 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #10840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10718 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #10727, #10775, #10780, #10790 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #10720 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #10781, #10782, #10818, #10819, #10836 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10897 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #10730, #10890, #10933 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10733 `Ba <- (Al<=0.1, ID<=9, K<=0.7, Na<=0.1) [RHS<=0]` | #10803 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10739 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Type<=0) [RHS<=0]` | #10924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10896 `Ba <- (Al<=0, ID<=9, K<=0.3) [RHS<=0]` | #10750, #10856, #10858, #10891, #10892 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #10904 `Ba <- (Al<=0.1, ID<=9, Na<=0.1, Si<=0.6) [RHS<=0]` | #10751, #10758, #10853 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10862 `Ba <- (Al<=0.1, ID<=9, K<=0, Si<=0.5) [RHS<=0]` | #10756, #10761, #10771, #10929 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #10817 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.9, Si<=0.8) [RHS<=0]` | #10821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11169 `Type <- (Al<=0.9) [RHS<=6]` | #11172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11174 `Type <- (RI<=0.9) [RHS<=6]` | #11171, #11173, #11175, #11176 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #11178 `Type <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=5]` | #11180, #11181, #11189, #11192, #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 4 | #11203 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #11195, #11196, #11199, #11205, #11208, #11213 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #11245 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #11225, #11226 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #11286 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #11227, #11230, #11242, #11252, #11253, #11254, #11275, #11276, #11277, #11279, #11280, #11287 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11387 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #11294, #11295, #11302, #11313, #11314, #11317, #11321, #11337, #11339, #11345, #11348, #11388, #11393, #11398, #11399, #11401, #11402 | sbilanciata × 8; condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11297 `Type <- (Al<=0.9, ID<=3, Na<=0.9) [RHS<=1]` | #11369, #11389, #11407 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11330, #11349, #11351, #11354, #11372, #11395, #11397 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11361, #11396 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11301 `Type <- (Al<=0.9, ID<=7, Na<=0.5) [RHS<=1]` | #11312, #11325, #11326, #11386, #11403, #11408 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 1 | #11303 `Type <- (Al<=0.1, ID<=6, Na<=0.9) [RHS<=1]` | #11307, #11360, #11368 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11304 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #11305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11367 `Type <- (Al<=0.2, ID<=4) [RHS<=1]` | #11306, #11375 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11350, #11376 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11357 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #11310, #11315, #11327, #11335 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11320 `Type <- (ID<=2, Si<=0.9) [RHS<=1]` | #11311, #11331, #11356, #11379, #11385 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11334, #11338, #11344, #11346, #11362, #11370, #11373, #11384, #11400 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11342, #11358, #11366, #11378 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371, #11374, #11377, #11409 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11353, #11381, #11382, #11410 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11404 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #11383, #11392, #11394, #11405 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11535, #11553, #11562, #11591, #11607, #11617, #11633, #11639 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11417 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #11422, #11441, #11448, #11462, #11473, #11474, #11480, #11490, #11499, #11521, #11524, #11526, #11542, #11543, #11546, #11548, #11555, #11575, #11577, #11600, #11601, #11602, #11603, #11604, #11631, #11642 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11636 `Type <- (Ca<=1, ID<=5, Na<=0.1) [RHS<=0]` | #11420, #11421, #11471, #11472, #11478, #11481, #11491, #11492, #11497, #11500, #11502, #11532, #11539, #11599 | condizione ridondante × 14 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11423, #11435, #11444, #11451, #11522 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11428 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #11457, #11508, #11510, #11523, #11628 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11516 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #11429, #11437, #11454, #11477, #11479, #11525, #11528, #11545, #11559, #11574, #11597, #11643, #11644 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11436 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #11442, #11443 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11511 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #11445, #11458, #11484, #11485, #11589, #11615 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Type, soglia 0 | #11446 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #11495 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11447 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.9) [RHS<=0]` | #11452, #11549, #11605, #11621, #11624 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11509 `Type <- (Ca<=1, ID<=5, K<=0, Mg<=0.1) [RHS<=0]` | #11449, #11486, #11489, #11616, #11618, #11622, #11623 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11512 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #11453 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11463 `Type <- (Al<=0, ID<=9, K<=0, Na<=0.3) [RHS<=0]` | #11464, #11465, #11487, #11488, #11493, #11494, #11496, #11498, #11501, #11533, #11541, #11544, #11547, #11593, #11595, #11619, #11620, #11632 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #11476 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #11482 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11550 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #11507, #11558, #11567 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11540 `Type <- (Al<=0.8, ID<=9, K<=0, Mg<=0, Si<=0.4) [RHS<=0]` | #11534 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11537 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #11552, #11566, #11613, #11626 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10002 | `Ba <- (Na<=0.9) [RHS<=3]` | 561 |
| 10006 | `Ba <- (RI<=0.9) [RHS<=3]` | 840 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 67.43%; il minimo è 67.43%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 7260 regole riduce il termine quadratico di circa **2.6 volte** ((11648/7260)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5212 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_3/soglia_9/rfd_potate_glass_22_3_soglia_9.csv`
