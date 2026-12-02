# Potatura semantica delle RFD — glass_107_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_107_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 6359 |
| RFD rimosse | 5289 |
| Riduzione | 45.4% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 6359 |
| Cluster con più di una RFD | 1713 |
| Cluster da una sola RFD | 4646 |
| RFD con donor set vuoto (non fuse) | 3663 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.36x |

## Lettura del risultato

La riduzione è 45.4% (5289 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1713 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 17 regole; rappresentante scelta: #6985 `Ca <- (Ba<=2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6848 | `Ca <- (Ba<=2, K<=0.9, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 5 | 460 | 1.4449 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6858 | `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | 4 | 406 | 1.9173 | 0.1442 | sbilanciata (somma distanze 1.9173 contro 1.4370) |
| 6985 | `Ca <- (Ba<=2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=4]` | 4 | 502 | 1.4370 | 0.0000 | **rappresentante** |

La regola #6848 ha 5 attributi LHS contro 4 di #6985, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 33 regole; rappresentante scelta: #10515 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10515 | `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | 3 | 12 | 0.4561 | 0.0000 | **rappresentante** |
| 10599 | `Ba <- (Ca<=0, Na<=0.6, Type<=3) [RHS<=1]` | 3 | 11 | 0.8712 | 0.0000 | sbilanciata (somma distanze 0.8712 contro 0.4561) |
| 10643 | `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | 3 | 12 | 3.4981 | 0.1000 | sbilanciata (somma distanze 3.4981 contro 0.4561) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #10515 ha la somma di distanze minima (0.4561). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #10643 (3.4981). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #15, #16, #17, #21, #32, #37, #38, #43 | condizione ridondante × 8 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #44 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #51 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #42, #45 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #61 `Na <- (Al<=0.3, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #95 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #64 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #65, #66, #67, #69, #79, #91 | condizione ridondante × 6 |
| RHS=Na, soglia 0.7 | #125 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #110, #118 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #143 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #141, #142, #144, #145, #146, #160, #161 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.6 | #166 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #153 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #189 `Na <- (Al<=0, Ba<=0, ID<=9, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #319 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #238, #250, #267, #269, #279, #284, #291, #322, #326, #355, #408, #409, #431, #432, #433, #441, #444, #450, #455, #459, #479 | condizione ridondante × 21 |
| RHS=Mg, soglia 0.9 | #268 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #247, #249 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #266 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #292 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #317 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #318 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #276 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #328 `Mg <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #283 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #435 `Mg <- (Al<=0.1, Ca<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #285 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #454 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #302 `Mg <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #371, #382 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #310 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #324, #470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #312 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #313, #386, #400 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373, #383, #487 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #443 `Mg <- (Al<=0, Ca<=2, ID<=9, K<=0) [RHS<=0.9]` | #376, #445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #481 `Mg <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #384, #488, #490, #491 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #388 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #493 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #549, #588, #592, #594, #609, #615, #651, #672, #674 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #516, #541, #542, #614, #642, #650, #652 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #511 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #515, #531 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #513 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #529, #547 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #610 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #546 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #552 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #587 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #684 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #708, #713 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #754 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #720 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #772, #773, #774, #784 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #750 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #721, #785, #799 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #723 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #745 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #727 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #788 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #746 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #758, #780 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #828 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1002 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #883, #917, #984, #992, #995 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #884, #971, #986, #1026 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #888 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #931 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #945 `Mg <- (ID<=5, K<=0.1, Na<=0) [RHS<=0.5]` | #892 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #916 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #925 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #928, #1021 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1078 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1051, #1079 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1072 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.4]` | #1063 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #1071 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1092 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #1148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1119 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1154, #1175 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1151 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1127, #1146, #1156 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1188 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1128 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1219 `Mg <- (Al<=0.4, Ba<=0, ID<=1, Na<=0.3, Si<=0.3) [RHS<=0.2]` | #1190 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1243 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #1229, #1241, #1242, #1267 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1246 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #1230 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1266 `Mg <- (Ca<=1, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.2]` | #1231 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #1299 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #1275 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1640 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1350, #1620 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1378, #1465, #1479, #1527, #1637 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1379, #1467, #1468, #1481 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1478, #1587 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1356 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=0.9]` | #1477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1593 `Al <- (ID<=9, Mg<=0.2, Na<=0) [RHS<=0.9]` | #1361, #1369, #1399, #1607, #1663 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1498, #1559, #1648, #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1553 `Al <- (ID<=9, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #1365, #1367, #1562 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1366 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1424 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1404, #1422, #1423 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1373, #1381, #1555 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1569 `Al <- (Ca<=1, ID<=9, K<=0.5, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1376, #1427 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382, #1432 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1383 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1464, #1526, #1538, #1564 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1384, #1511, #1540, #1566, #1659 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1385, #1513, #1517, #1579, #1634, #1668 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1387 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1606 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1393 `Al <- (Ca<=1, Mg<=0.9, Na<=0, Si<=0.5) [RHS<=0.9]` | #1400, #1493, #1547 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1395 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1401, #1605, #1608 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1405 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #1430, #1491 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1406 `Al <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1480, #1501 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1410 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #1626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1414, #1441, #1442, #1509, #1623, #1624 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #1418 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #1629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1425 `Al <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #1503, #1674 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1528 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1426, #1536 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1497, #1548, #1575, #1598 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1588, #1595 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1610 `Al <- (ID<=7, K<=0.9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1436, #1612, #1657 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1439 `Al <- (Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1489 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1443 `Al <- (K<=0.9, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1444, #1552, #1572, #1577, #1628 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1449 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #1457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1542 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1470, #1541 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1471 `Al <- (ID<=7, K<=0.9, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1473, #1520, #1585 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1475 `Al <- (ID<=7, K<=0.9, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1482 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1614, #1615 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1483 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1484 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #1584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1500 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #1655 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1506 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #1521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1512, #1581, #1646, #1677, #1678 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1554, #1557 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1638 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1529 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1539 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=0.9]` | #1531, #1565 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1571 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1576 `Al <- (K<=0.9, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1549, #1653 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1568 `Al <- (K<=0.4, Si<=0, Type<=0) [RHS<=0.9]` | #1589, #1609 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1592 `Al <- (ID<=2, Mg<=0.9, Na<=0.2) [RHS<=0.9]` | #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1596 `Al <- (ID<=4, K<=0.9, Na<=0.1) [RHS<=0.9]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1671 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1611, #1613 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1773 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #1681 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1685 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #1745, #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1686, #1747, #1748, #1776, #1778, #1802, #1804, #1837, #1839, #1900, #1928 | condizione ridondante × 11 |
| RHS=Al, soglia 0.8 | #1695 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #1687, #1844 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1689 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #1692, #1698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1696 `Al <- (ID<=9, K<=0, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #1690, #1699, #1846 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1700, #1717, #1770, #1801, #1810, #1855, #1913, #1926 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1793 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #1701, #1727, #1768, #1794, #1833, #1884 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #1702 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #1732, #1763, #1870, #1887, #1907 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #1703 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1704, #1739, #1811, #1847, #1848, #1886, #1888, #1898, #1905, #1906 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1705, #1722, #1723, #1733, #1735, #1762, #1790, #1791 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1792 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1891 `Al <- (ID<=7, K<=0.9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1715, #1897, #1912 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #1718 `Al <- (K<=0.9, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1721, #1775, #1816, #1827, #1838, #1840, #1841, #1843, #1866, #1868, #1885 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #1719 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #1765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1720 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #1834 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1734 `Al <- (ID<=9, K<=0.9, Mg<=0.1, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.8]` | #1724, #1736 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1728 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1725, #1769 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1729 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #1783, #1784 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1742 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1882 `Al <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.2, Na<=0.7, Si<=0.1) [RHS<=0.8]` | #1744 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1751 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #1860 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1752 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1771, #1835 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1766 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #1831 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1803 `Al <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #1861 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1820 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #1852, #1915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1854, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1932 `Al <- (Ba<=1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1823 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1853 `Al <- (ID<=1, K<=0.9, Na<=0.9, Si<=0.1) [RHS<=0.8]` | #1916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1909 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #1857 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1908 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1858, #1895 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1880 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #1925 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2028 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #1934, #1935 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1941 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #1997, #2000, #2084, #2152, #2186 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1943 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #1998, #2123 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2012 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.7]` | #1945, #2016, #2023 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1946 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1950, #1953, #2096 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #1949, #2032, #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1952 `Al <- (ID<=3, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #1958, #2151 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1954 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #1964, #2014, #2122, #2191 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2064, #2069, #2093, #2133, #2134, #2145, #2146, #2199, #2208, #2209, #2216, #2218 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1981, #1992, #1994, #2022, #2037 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #1963 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1982, #2038 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2108 `Al <- (ID<=9, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1965, #2165, #2193 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1969 `Al <- (Ca<=2, ID<=4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1971 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2153, #2167, #2187 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #2159 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1972, #2160, #2189 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1973 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2164, #2203 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1978 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #2025, #2087, #2091, #2124 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2162 `Al <- (ID<=9, K<=0.9, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1980 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2100 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #1989, #2149, #2155, #2223 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #1993 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.6, Type<=0) [RHS<=0.7]` | #2020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2015, #2060, #2111, #2166, #2201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2002 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #2050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2092 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #2024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2184 `Al <- (Ba<=1, ID<=9, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2036 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2097 `Al <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #2052, #2140, #2156 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2106, #2210 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2109, #2195, #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2107, #2200, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #2101, #2114, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2083, #2102, #2157, #2224 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2104 `Al <- (ID<=9, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #2085, #2105, #2158, #2229 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2086 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2088 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #2089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2090 `Al <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #2127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2095 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #2170 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2098 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #2225 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2099 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2150 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2188 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #2121 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2135 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #2147, #2168, #2192 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2205 `Al <- (Fe<=0, ID<=1, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.7]` | #2227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2254 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #2259, #2267, #2286, #2312, #2402, #2409, #2456, #2512, #2520 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #2370 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #2256, #2258, #2287, #2288, #2314, #2408 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2297, #2310, #2399, #2420, #2475, #2502, #2538, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2268, #2315, #2391, #2404, #2407, #2482, #2504, #2521 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489, #2494 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2274 `Al <- (Ca<=2, ID<=9, Mg<=0.9, Na<=0, Si<=0.2) [RHS<=0.6]` | #2357, #2457, #2485 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2280 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2467, #2484, #2510 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2448 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #2291, #2294, #2335 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2298 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #2373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2389 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2307, #2390 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2316 `Al <- (Ba<=0, ID<=5, K<=0.3, Na<=0.1, Si<=0.9) [RHS<=0.6]` | #2328, #2354 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2332 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #2345, #2395, #2396, #2495 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2496 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2346, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2497 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #2347, #2442, #2486 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2492 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2348, #2443, #2501, #2503 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2350 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2356 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #2529 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2481, #2519 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2403 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #2458, #2469 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2405 `Al <- (ID<=9, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.6]` | #2410, #2522 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2590, #2717, #2722, #2744 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2739 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2609, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2581 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #2588, #2652, #2656, #2700, #2719, #2741, #2755 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2586 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #2740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2587 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #2651, #2732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2680 `Al <- (ID<=9, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2602 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2742 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2649, #2709 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2682 `Al <- (ID<=9, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #2685, #2693, #2724, #2726, #2733, #2735, #2753, #2766 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2684 `Al <- (ID<=4, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #2728, #2760 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2749 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2698 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2737 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #2705, #2781 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2882, #2895, #2906 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #2794 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2883, #2907, #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #2859 `Al <- (ID<=8, K<=0.2, Na<=0.2, Si<=0) [RHS<=0.4]` | #2862, #2881, #2884, #2886, #2889, #2890, #2894, #2900, #2905 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3112 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3100, #3123, #3124, #3267, #3269 | sbilanciata × 5 |
| RHS=Si, soglia 0.9 | #3239 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #3101, #3115, #3274, #3330 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3110, #3116, #3118, #3260 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3106, #3107 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3108 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3119, #3261 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3109 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #3111, #3113, #3117, #3259 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3114 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3122 `Si <- (ID<=1, K<=0, Mg<=0, Na<=0.8) [RHS<=0.9]` | #3190 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3126 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3136, #3210 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3137 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #3192, #3226 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3174 `Si <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3145 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3215 `Si <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3147 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3180 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #3148, #3183, #3213 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3161 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #3205, #3244, #3248, #3291 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3265 `Si <- (Al<=0, ID<=5, Mg<=0.5, Na<=0.7) [RHS<=0.9]` | #3162, #3171, #3189, #3207, #3219, #3223, #3266, #3268, #3323 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3178 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0, Na<=0.3) [RHS<=0.9]` | #3217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3339 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #3179, #3218 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3204 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3206 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3222, #3264 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3237 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3229, #3241 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3295 `Si <- (ID<=5, Mg<=0, Na<=0) [RHS<=0.9]` | #3242 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3245 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=0.9]` | #3251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3257 `Si <- (Al<=0.2, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3534 `Si <- (ID<=3, K<=0.7, Na<=0) [RHS<=0.8]` | #3351, #3364, #3365, #3373, #3498, #3535 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3352 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #3362, #3372, #3417, #3538 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3366, #3632 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3355 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #3431, #3621 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607, #3610 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3536 `Si <- (ID<=9, K<=0.1, Na<=0) [RHS<=0.8]` | #3374 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3629 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #3388, #3625, #3627 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3391 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3453, #3485, #3591 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3392 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #3456, #3563 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3393, #3548 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3399 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #3394, #3530, #3550, #3553, #3555, #3559, #3596 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 0.8 | #3400 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #3556 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3454, #3483, #3489, #3592 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3491 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3405 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #3409, #3413, #3478, #3512, #3602 | condizione ridondante × 5 |
| RHS=Si, soglia 0.8 | #3500 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #3418, #3427, #3434, #3459, #3460, #3471, #3505, #3507, #3619, #3622, #3626 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3422 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #3440, #3470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3428 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #3432, #3457, #3466 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3429, #3462, #3468, #3618 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #3465 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3430, #3469 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3463 `Si <- (Al<=0.1, ID<=9, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #3511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3484 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #3558, #3584 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3492 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3542 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #3543, #3544, #3545, #3546, #3561, #3562, #3586, #3587, #3589, #3599, #3600 | a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Si, soglia 0.7 | #3636 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3638, #3642, #3684 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #3705 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0) [RHS<=0.7]` | #3640 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #3658 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #3647, #3648, #3650, #3651, #3652, #3666, #3670, #3680, #3702, #3703 | condizione ridondante × 10 |
| RHS=Si, soglia 0.7 | #3706 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3655, #3673, #3683, #3686, #3690, #3691, #3692, #3694 | condizione ridondante × 8 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3707 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3674, #3685 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #3708 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #3682 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #3715 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #3736, #3757 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3717 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #3720, #3723, #3729 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3718 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #3721, #3737, #3745, #3747 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3754 `Si <- (Al<=0.5, ID<=4, Mg<=0, Na<=0) [RHS<=0.6]` | #3726, #3731, #3744 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #3752 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #3732, #3740, #3742, #3753 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3755 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #3756, #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3792, #3793, #3804, #3816, #3829 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3787 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #3788, #3794, #3796, #3797, #3798, #3806, #3808, #3809, #3810, #3811, #3812, #3815, #3817, #3828 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #3801 `Si <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.4, Na<=0) [RHS<=0.5]` | #3805, #3819, #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.4 | #3878 `Si <- (Al<=0.2, ID<=3, Mg<=0.4, Na<=0) [RHS<=0.4]` | #3854, #3858, #3861, #3865, #3866, #3879 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3987 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.9, Type<=4) [RHS<=0.9]` | #3930, #3969, #3986 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3985 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3932, #4001 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3937, #3938, #3939, #3940, #3942, #3950, #3958, #3979, #3998, #3999, #4018, #4020, #4029 | condizione ridondante × 14 |
| RHS=K, soglia 0.9 | #3960 `K <- (Al<=0.9, Ca<=1, Mg<=0.9, Si<=0.5) [RHS<=0.9]` | #3941, #3949, #4000, #4003, #4004, #4007, #4010, #4011, #4017, #4019 | sbilanciata × 10 |
| RHS=K, soglia 0.9 | #3984 `K <- (Al<=0.5, Ca<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3944, #3945 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3967 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=0.9]` | #3946, #3965, #3966 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3982 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #3947, #4025, #4028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3951 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.9, Type<=3) [RHS<=0.9]` | #3955, #3975, #3976, #3990, #3991 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3978 `K <- (Al<=0.8, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=0.9]` | #3952, #3994 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3956 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #3953, #3989, #3992, #3993 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3964 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #3954, #3974 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3957 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #4022 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4002 `K <- (Al<=0.3, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.9]` | #3959, #4009, #4014 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #3962 `K <- (Ca<=0, Si<=0.9) [RHS<=0.9]` | #3968, #3981, #3988, #3996, #4015, #4016 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #3963 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #3997 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4024 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3971, #4026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3983, #4023 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #4005 `K <- (Al<=0.9, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4006 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4008 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #4013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4033 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #4106 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4034 `K <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #4184 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4161 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4160 `K <- (Al<=0.5, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #4037 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4038, #4165, #4177, #4232, #4250 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4039, #4112, #4121, #4147, #4190 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4092 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #4041, #4093, #4136, #4153, #4211, #4212 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4129, #4144, #4284 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4045, #4084, #4135, #4207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4047, #4057, #4114, #4120, #4148, #4162, #4189 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4247 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.9) [RHS<=0.8]` | #4048, #4053, #4169 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4049 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #4158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4124 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #4050, #4125 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4059, #4235, #4255 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4052 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #4227 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4170 `K <- (Al<=0, Ca<=1, Na<=0.9, Type<=4) [RHS<=0.8]` | #4054 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4055, #4107, #4116, #4186, #4199, #4200 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4115, #4173, #4192, #4225, #4228 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4065, #4101, #4130, #4202, #4243, #4275 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4067 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #4109, #4214, #4215, #4222, #4258, #4264 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4068, #4069, #4193, #4251, #4260, #4274 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4266 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072, #4204 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4076 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #4236, #4237, #4239 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4164, #4231 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4079 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4080, #4083, #4172 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4081, #4272 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4157 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.9) [RHS<=0.8]` | #4082, #4176, #4178, #4179, #4206 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #4086 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #4088, #4090, #4151, #4218, #4219, #4220, #4245, #4246 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4110 `K <- (Ca<=1, ID<=9, Si<=0.5) [RHS<=0.8]` | #4087, #4103, #4140, #4210, #4259, #4268 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4167 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4095, #4117, #4181 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4254 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #4099, #4233 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4102 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4141, #4142, #4244, #4281 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4111, #4257 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4113, #4155, #4224, #4226 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4118 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #4159, #4182, #4187 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4188 `K <- (Al<=0.3, Ba<=0, Ca<=6, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4119, #4154 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4127 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #4133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4128 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #4216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4139 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4262 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #4150, #4240, #4261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4156 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4163 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #4174, #4175 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4249 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4168, #4238 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4270 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4171 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4180 `K <- (Al<=0.9, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4209, #4230, #4252, #4253 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4265 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4443 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=5, Mg<=0.9) [RHS<=0.7]` | #4285, #4333, #4391 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4286, #4334, #4442, #4572 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4435 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4291, #4412, #4413, #4500, #4513, #4520, #4521, #4653 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4292, #4293, #4414, #4416, #4501, #4515, #4516, #4519, #4553, #4654 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4354, #4385, #4504, #4697 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4430, #4507, #4578, #4659, #4712 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4297 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4318, #4381, #4658, #4711 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4298, #4598 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4561 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4299, #4439, #4562, #4564, #4660 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4308 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #4300, #4455, #4563, #4568, #4581, #4603 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4529 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4301, #4524, #4567, #4663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4302 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #4319, #4577 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4303 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=0.7]` | #4622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4514 `K <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4304, #4336, #4655 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4376, #4602 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4633 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4618 `K <- (Al<=0.2, Ca<=0, ID<=9) [RHS<=0.7]` | #4310, #4311, #4312, #4313, #4315, #4322, #4392, #4423, #4447, #4490, #4531, #4542, #4580, #4708, #4723, #4731 | condizione ridondante × 16 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4337, #4586 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4316 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4317 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4608 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #4320, #4667, #4680 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4321, #4325, #4370, #4421, #4526, #4559, #4606, #4631, #4656, #4714 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4642, #4668, #4694 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4326, #4473, #4502, #4612, #4725 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4609 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #4335, #4373, #4375, #4402, #4555, #4583, #4584, #4588, #4700, #4701, #4732 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4339 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #4340, #4625, #4685, #4686, #4690 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4372, #4617, #4626, #4627, #4691 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4343 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #4362, #4644, #4735 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4344 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4349, #4433, #4474, #4646, #4692 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4345, #4351, #4352, #4664, #4716 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4346 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4547 `K <- (Ca<=0, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4348, #4498, #4719 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4350, #4397, #4407, #4647, #4693 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4620 `K <- (Al<=0.4, Ca<=0, ID<=6) [RHS<=0.7]` | #4353, #4422, #4467, #4468, #4486, #4492, #4530, #4551, #4552, #4614, #4683, #4696, #4709, #4710, #4730 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4487 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #4355, #4534, #4538 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4387, #4706 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4399, #4471, #4611, #4635, #4672, #4677 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4678 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4400, #4403, #4554 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4360 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #4396, #4705, #4720 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4624 `K <- (Ba<=0, Ca<=4, ID<=1) [RHS<=0.7]` | #4363, #4446, #4463, #4619 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4365 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=2) [RHS<=0.7]` | #4565, #4574, #4607 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4557 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4366, #4570, #4575 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4601 `K <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4369, #4378, #4604, #4629 | sbilanciata × 5 |
| RHS=K, soglia 0.7 | #4368 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4371, #4465, #4466, #4475, #4480, #4662, #4665, #4666 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4384 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.9) [RHS<=0.7]` | #4383, #4621 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4431, #4550, #4623 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4448 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #4389, #4517 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4390 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #4573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4395, #4673 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4722 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #4401, #4461, #4481, #4632, #4634, #4649 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4496 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.7]` | #4404, #4495, #4638 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4406, #4437, #4460, #4594 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4444, #4452, #4493 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4707 `K <- (Al<=0.2, Ca<=1, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4415, #4615 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4459 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4419, #4458, #4483 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4698 `K <- (Ca<=1, ID<=6, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4424, #4541, #4682 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4429, #4469, #4657 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4432, #4479, #4494, #4699 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4679 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.4) [RHS<=0.7]` | #4434, #4560, #4630 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4566 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4438, #4571 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4450 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #4454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4453 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #4491 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4462 `K <- (Al<=0.8, Ba<=0, ID<=3, Type<=0) [RHS<=0.7]` | #4488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4476 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #4464 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4477 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4478, #4661 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4484 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #4528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4497 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4539 `K <- (Ba<=0, ID<=2, Si<=0.9, Type<=0) [RHS<=0.7]` | #4505, #4533, #4724 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4652 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #4506, #4508, #4616, #4650 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4509 `K <- (Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4590 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4510, #4512, #4651 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4523 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #4576 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4558 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4525, #4591, #4592, #4593, #4595, #4675 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4597 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #4532, #4537 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4535 `K <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4540 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=0.9) [RHS<=0.7]` | #4543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4704 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4548, #4640, #4676, #4702 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4589 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4670 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #4596 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4674 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #4600 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4734 `K <- (Al<=0.5, Na<=0.4, Si<=0) [RHS<=0.7]` | #4681, #4695, #4703, #4718 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4687 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5308 `K <- (Ca<=0, Na<=0.3, Type<=0) [RHS<=0.6]` | #4736, #4896, #4898, #5242, #5249 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #4744, #4775 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4860 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #4739, #4795, #4797, #4798, #4802, #4805, #4813, #4814, #4844, #4877, #4937, #4938, #4944, #4992, #5017, #5110, #5135, #5198, #5209, #5235, #5298, #5406, #5494, #5498 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #5490 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4742, #4820, #4824, #5006 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5159 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5183, #5187, #5190, #5191, #5349 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4745 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #4747, #5086, #5238 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5221 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #4748, #5220, #5229 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5049 `K <- (Al<=0.9, Ca<=1, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4749, #4922 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4921 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #4750, #4752, #5225, #5228, #5372 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4917 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #4751, #4914, #5087, #5219, #5226, #5230, #5291, #5292, #5293, #5335, #5341 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4776 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4753, #5089, #5090, #5091 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4999 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4754, #4756, #4974, #5101, #5338 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4760 `K <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4757, #4841, #4969, #5296 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4758, #4761, #4765, #4768, #4842, #4930, #4975 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4993 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4759, #4968, #5211, #5214 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5216 `K <- (Ca<=2, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4762, #5098, #5215 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5388 `K <- (Ca<=1, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #4764, #4778, #5102, #5218 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4766 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5055, #5100 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4767 `K <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #4770, #4791, #5247, #5279, #5315, #5316, #5391 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4773 `K <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0) [RHS<=0.6]` | #4827, #4829, #5145, #5332, #5351 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4777 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #5339, #5340, #5417 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5000, #5488 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4847, #4852, #4868, #4891, #4894, #4904, #4949, #4960, #4962, #5033, #5065, #5155, #5156, #5160, #5313, #5314, #5319, #5320, #5321, #5323, #5324, #5368, #5377, #5378, #5379, #5380, #5381, #5400, #5401, #5420, #5421, #5422, #5424, #5449, #5450, #5467, #5468, #5469, #5471 | condizione ridondante × 33; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4783 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4786, #4843, #5202, #5333, #5350 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #5075, #5207, #5325 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4785 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #4859, #4952, #4961, #5025, #5188, #5239, #5451, #5470 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #5473 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #5472 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4953, #5009, #5262, #5458 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4794 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #5022, #5173, #5237, #5272 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4825, #5499 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4800 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4799, #5375 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4801 `K <- (Ca<=1, ID<=3, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4989, #5416 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #4803, #4927, #4994, #5231, #5482 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #5233 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4806 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5403 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #4807, #4919, #5108, #5168 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4808 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #5079, #5194 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4900 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #4809, #5070, #5143, #5196, #5245, #5257, #5277, #5311, #5475 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4810 `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | #4902, #5072, #5158, #5256, #5258, #5310, #5312 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5268 `K <- (Al<=0.9, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4865, #4886, #5360 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5357 `K <- (Al<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.6]` | #4816, #4948, #5461 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4818 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=0.9, Type<=0) [RHS<=0.6]` | #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4950 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4819, #4823, #4947, #4978, #5005, #5433 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4826 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #5073, #5169 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4830 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4832 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #4831, #4833, #4925, #5282 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4834 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0) [RHS<=0.6]` | #4923, #4926, #4990, #4996, #5047, #5113, #5133, #5167, #5232, #5290, #5355, #5483, #5485 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4836 `K <- (Al<=0.2, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4909, #4936, #4970, #5116, #5126 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4871 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #4840, #4913, #4928, #5284 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4845 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #5318, #5423, #5456 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4846 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #4884, #5024, #5076, #5259, #5317, #5376, #5418, #5425 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #4848 `K <- (Ca<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #4849, #4867, #5252 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5358, #5443 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5082 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #4854, #5203, #5205 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4855, #5149, #5457 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4954 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #5030, #5062, #5326 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5367 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4861, #5431 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4862 `K <- (Al<=0.9, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #4897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5250 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4863, #4864 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5083 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #4866, #5432 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4869 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #5111, #5285, #5369 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5478 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4870, #5097, #5283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5210 `K <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=0.6]` | #4872, #4873, #4874, #4910, #4943, #4986, #5002, #5078, #5112, #5166, #5199, #5288, #5299, #5303, #5493, #5496 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #5014 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #4879, #5105, #5118 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5015 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #4880, #5266 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4885 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=0) [RHS<=0.6]` | #5267, #5342 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4887 `K <- (Ba<=0, Mg<=0, Na<=0.9, Si<=0.8, Type<=2) [RHS<=0.6]` | #5174, #5204 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4981, #5366 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4890 `K <- (Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4892 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #5440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5452 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4893, #5039, #5040, #5061, #5365 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #4895, #5044, #5060, #5347, #5362, #5363 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4899 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #5151, #5246, #5474 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5254 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5071 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5029 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5131 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #4908, #5123, #5486 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4912 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #5095, #5096, #5287 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4915 `K <- (Al<=0, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.6]` | #5165, #5289, #5405, #5413 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4918 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #4920, #5370, #5415 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4932 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #5012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4935 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4933, #5172, #5270 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4945 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #5260 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4951 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5164 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #4956 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5192, #5352, #5446 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4965, #5052, #5384, #5386, #5426, #5428, #5429 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5088, #5212, #5227, #5294, #5336, #5427 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4988 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4967, #5213 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4971, #4972, #5119, #5120 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4973 `K <- (Al<=0.8, Ca<=3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976, #4977 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5459 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4983, #5178, #5444 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4985 `K <- (Ca<=1, ID<=5, Na<=0.9, Si<=0.3) [RHS<=0.6]` | #5356, #5385 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5129, #5476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5337 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5001, #5092, #5223, #5295 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5184 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5007, #5010, #5185 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5331 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #5008, #5255 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5016 `K <- (Ca<=2, ID<=1, Si<=0.2) [RHS<=0.6]` | #5276, #5390 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5018 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #5271, #5307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5019 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #5304, #5305, #5306 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5084, #5236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #5107 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #5104 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5045, #5066, #5067, #5343, #5361, #5364 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5037, #5046, #5064, #5348 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5439 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5038, #5179, #5344 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5042, #5043, #5345, #5346 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5051 `K <- (Al<=0.9, Ca<=1, ID<=9, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #5048, #5050, #5217, #5430 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5053, #5054, #5371, #5411 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5059 `K <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #5264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5068 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #5141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5453 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #5077 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5093 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5302 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #5114 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5115 `K <- (Al<=0, Ca<=1, ID<=9, Na<=0.6) [RHS<=0.6]` | #5117, #5243, #5373, #5374, #5382, #5383, #5389, #5407, #5409, #5414 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5134 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5125, #5492 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5132 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5286, #5491 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5265, #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5140 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #5206 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5462 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5154, #5466 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5240 `K <- (Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #5161, #5280, #5448 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5162 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5248, #5392, #5394 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5163 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #5244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5171 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #5273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5177 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5441 `K <- (Al<=0.5, Ca<=3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5181, #5182, #5442 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5195 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #5269 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5208 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5200 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5222 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #5224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5234 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #5297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5251 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5253 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5263 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5353 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #5408 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5404 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5436 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5500 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #5546, #5747 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5503 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #5606, #5660 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5550 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #5505, #5506, #5507, #5508, #5517, #5518, #5526, #5527, #5530, #5532, #5539, #5540, #5542, #5549, #5551, #5553, #5556, #5562, #5566, #5569, #5573, #5574, #5593, #5598, #5601, #5604, #5605, #5610, #5611, #5612, #5613, #5617, #5619, #5627, #5637, #5641, #5647, #5661, #5666, #5675, #5690, #5700, #5725, #5727, #5744, #5751 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5509 `K <- (Al<=0.1, ID<=8, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #5537, #5603, #5624, #5628, #5689 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5738 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5511, #5544, #5561, #5621, #5640, #5682, #5692, #5710 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #5528 `K <- (Ca<=1, ID<=8, Mg<=0.9, Na<=0) [RHS<=0.5]` | #5512, #5531, #5534, #5545, #5548, #5552, #5554, #5560, #5564, #5572, #5578, #5587, #5595, #5599, #5602, #5609, #5620, #5639, #5643, #5663, #5694, #5709, #5712, #5714, #5728, #5739, #5743 | a parità di distanza, si tiene la prima nell'ordine del file × 16; condizione ridondante × 11 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5513, #5535, #5536, #5543, #5596, #5679, #5680, #5685 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #5733 `K <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5630, #5634, #5705, #5716 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5516 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #5571, #5575, #5648 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5522 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #5579, #5580, #5583, #5615, #5676, #5701, #5703, #5722 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5523 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #5652, #5669, #5677, #5698, #5702, #5720 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5524 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #5538, #5541, #5555, #5577, #5687, #5688 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5525 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #5547, #5557, #5590, #5597, #5600, #5633, #5706, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5696 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #5533, #5674 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5740 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5558, #5626, #5693 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5559 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #5592, #5608, #5724, #5741 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5568 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #5699, #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5588 `K <- (Ca<=0, ID<=1, Mg<=0) [RHS<=0.5]` | #5570, #5576, #5586, #5594, #5623, #5625, #5646, #5655, #5659, #5664, #5671, #5673, #5686, #5695, #5729, #5730, #5731 | condizione ridondante × 17 |
| RHS=K, soglia 0.5 | #5589 `K <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0) [RHS<=0.5]` | #5670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5607 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #5614, #5618, #5622, #5636, #5638, #5645, #5654, #5658, #5662, #5665, #5672, #5681, #5691, #5718, #5726, #5736, #5748, #5749, #5750 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #5616 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #5650, #5668 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5737 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #5629, #5642, #5704, #5707, #5711, #5715 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #5752 `K <- (Al<=0, Ca<=1, ID<=6, Si<=0.9) [RHS<=0.5]` | #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5755 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #5760, #5763, #5770, #5772, #5774, #5777, #5781, #5783, #5786, #5791, #5796, #5799, #5802, #5807, #5811, #5817, #5822, #5826, #5833, #5841, #5859, #5873, #5878, #5885, #5887, #5896, #5906, #5909 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5756 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #5757, #5758, #5761, #5768, #5771, #5773, #5776, #5780, #5782, #5785, #5787, #5792, #5793, #5797, #5800, #5803, #5810, #5813, #5816, #5820, #5824, #5828, #5832, #5838, #5848, #5849, #5850, #5851, #5855, #5871, #5877, #5884, #5886, #5888, #5899, #5910, #5911, #5912, #5913, #5919, #5923, #5924, #5925 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #5762 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5759, #5805, #5827, #5847, #5863, #5872, #5894 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5821 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #5764, #5767, #5779, #5846, #5862, #5864 | condizione ridondante × 6 |
| RHS=K, soglia 0.4 | #5769 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5837, #5867, #5902 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #5801 `K <- (Ca<=0, ID<=1, Mg<=0, Type<=0) [RHS<=0.4]` | #5784, #5790, #5795, #5798, #5814, #5819, #5823, #5825, #5830, #5834, #5844, #5868, #5875, #5890, #5903, #5926, #5927, #5928 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5917 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #5794, #5852, #5858, #5914 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #5915 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #5804 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5808 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #5893, #5897 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5831 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #5918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5835 `K <- (Ca<=2, Na<=0, Si<=0.1, Type<=0) [RHS<=0.4]` | #5866, #5883 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5860 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.6, Si<=0.7, Type<=0) [RHS<=0.4]` | #5861, #5874, #5876 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #6034 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #5929, #5931, #5932, #5935, #5936, #5937, #5940, #5942, #5944, #5945, #5947, #5951, #5953, #5954, #5958, #5959, #5961, #5962, #5964, #5965, #5968, #5970, #5972, #5973, #5976, #5977, #5984, #5988, #5992, #6000, #6003, #6010, #6023, #6027, #6031, #6033, #6044, #6046, #6057, #6060 | condizione ridondante × 40 |
| RHS=K, soglia 0.3 | #5930 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #5946, #5960, #5983 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #5933 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5967 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5938 `K <- (Al<=0.7, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5939, #5956, #6035 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5943 `K <- (Al<=0, Ba<=0, ID<=9, Mg<=0, Type<=0) [RHS<=0.3]` | #5963, #6032 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5950 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #5969, #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #6043 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5955, #6012, #6037, #6055 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #6056 `K <- (Al<=0, ID<=4, Na<=0.5, Si<=0.9) [RHS<=0.3]` | #5974, #5978, #5985, #5986, #5990, #5993, #6001, #6004, #6017, #6026 | condizione ridondante × 10 |
| RHS=K, soglia 0.3 | #6058 `K <- (Ca<=0, ID<=1, Na<=0.1) [RHS<=0.3]` | #5975, #5982, #5987, #5991, #5998, #6002, #6009, #6011, #6014, #6025, #6036, #6042, #6045, #6051, #6059 | condizione ridondante × 15 |
| RHS=K, soglia 0.3 | #6047 `K <- (Ba<=1, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #5989, #6048, #6053, #6054 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #6020 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #6005, #6006, #6041 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6061 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #6062, #6063, #6064, #6068, #6069, #6071, #6072, #6075, #6076, #6077, #6078, #6079, #6080, #6081, #6083, #6084, #6085, #6086, #6088, #6089, #6090, #6091, #6092, #6093, #6095, #6096, #6098, #6099, #6100, #6101, #6105, #6106, #6108, #6110, #6111, #6112, #6114, #6115, #6117, #6118, #6120, #6121, #6122, #6124, #6126, #6128, #6130, #6131, #6135, #6136, #6137, #6138, #6139, #6143, #6147, #6149, #6151, #6152, #6153, #6154, #6155, #6156, #6157, #6158, #6159, #6160, #6163, #6164, #6165, #6167, #6168, #6169, #6170, #6171, #6172, #6175, #6182, #6183, #6184, #6185, #6186, #6187, #6190, #6193, #6195, #6196, #6197, #6198, #6201, #6204, #6208, #6211, #6216, #6217, #6220, #6221, #6227, #6229, #6230, #6231, #6236, #6237, #6239, #6240, #6241, #6242, #6243, #6246, #6247, #6248, #6249, #6250, #6251, #6252, #6253, #6254, #6255, #6259, #6260, #6261, #6264, #6266, #6270, #6271, #6272, #6273, #6274, #6280, #6283, #6284, #6285, #6286, #6287, #6288 | condizione ridondante × 126; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.2 | #6094 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0) [RHS<=0.2]` | #6065, #6070, #6097, #6107, #6116, #6119, #6123, #6125, #6127, #6129, #6132, #6140, #6145, #6148, #6150, #6166, #6173, #6181, #6188, #6199, #6202, #6207, #6209, #6215, #6218, #6233, #6244, #6278, #6282 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6256 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6073, #6113, #6191, #6238, #6245, #6268 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6212 `K <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.2]` | #6141, #6144, #6174, #6179, #6180, #6203, #6206, #6224, #6232 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6225 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #6276, #6281 | condizione ridondante × 2 |
| RHS=K, soglia 0.1 | #6289 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #6290, #6292, #6297, #6298, #6300, #6304, #6308, #6309, #6310, #6311, #6312, #6319, #6327, #6328, #6331, #6333, #6339, #6340, #6341, #6342, #6343, #6344, #6356, #6357, #6358, #6364, #6370, #6374, #6378, #6383, #6384, #6393, #6394, #6397, #6398, #6399, #6400, #6401, #6402 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0 | #6405 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #6406, #6408, #6409, #6410, #6414, #6415, #6416, #6418, #6420, #6422, #6428, #6434, #6435, #6438, #6439, #6441, #6443, #6449, #6451, #6452, #6453, #6454, #6456, #6457 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6468, #6469 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #6461 `Ca <- (Ba<=0, Si<=0.9) [RHS<=9]` | #6464, #6466 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #6470 `Ca <- (Al<=0.4) [RHS<=8]` | #6482, #6483 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #6477 `Ca <- (Na<=0.9, Type<=2) [RHS<=8]` | #6479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6485, #6486, #6487, #6489 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #6488 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.9) [RHS<=7]` | #6490, #6515, #6540 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #6542 `Ca <- (Al<=0.2, Mg<=0.9) [RHS<=7]` | #6491 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6492 `Ca <- (Mg<=0.9, Na<=0.6) [RHS<=7]` | #6528, #6541 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6517 `Ca <- (Al<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6496, #6497, #6516, #6518, #6530 | sbilanciata × 5 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6535 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6531 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #6511 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6522 `Ca <- (K<=0.9, Na<=0) [RHS<=7]` | #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571, #6603 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601, #6631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6565 `Ca <- (Al<=0.2, Ba<=0, Si<=0.9) [RHS<=6]` | #6549, #6572, #6609, #6623 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6550 `Ca <- (Al<=0.7, K<=0.1, Si<=0.9) [RHS<=6]` | #6604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6552 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #6551, #6556 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6634 `Ca <- (Na<=0.9, Si<=0.2, Type<=4) [RHS<=6]` | #6554, #6586 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6630 `Ca <- (ID<=9, Na<=0.9, Si<=0.9) [RHS<=6]` | #6558, #6559, #6582 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6614 `Ca <- (K<=0.5, Na<=0.9, Si<=0.9) [RHS<=6]` | #6560, #6610, #6613, #6624 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6561 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #6569, #6605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6574 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #6621 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6598 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6607 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=6]` | #6585, #6615, #6633 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6596 `Ca <- (Al<=0.9, Ba<=0, Na<=0.9, Si<=0.8) [RHS<=6]` | #6594, #6595, #6618 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6599, #6600 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6608 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=4) [RHS<=6]` | #6617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6627 `Ca <- (Al<=0.3, K<=0.5, Si<=0.9, Type<=4) [RHS<=6]` | #6611, #6612, #6628 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6689 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #6637, #6737 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6638 `Ca <- (Al<=0.4, ID<=4, Na<=0.9) [RHS<=5]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6639 `Ca <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=5]` | #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640, #6808 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6823 `Ca <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=5]` | #6641, #6738 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6789 `Ca <- (K<=0.9, Na<=0.8, Si<=0.1) [RHS<=5]` | #6644, #6673, #6763, #6830 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6658, #6661, #6662, #6672, #6687, #6698 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6649, #6734, #6770 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6650, #6717 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6652 `Ca <- (Al<=0.9, Mg<=0.9, Na<=0.3) [RHS<=5]` | #6667, #6743, #6744, #6745 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6826, #6827, #6828 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6710, #6712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6659 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #6701, #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6750 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6781 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6777 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6666, #6674, #6764 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6821 `Ca <- (ID<=9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6668, #6723 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6724 `Ca <- (Al<=0.6, ID<=9, Si<=0.3) [RHS<=5]` | #6669, #6824 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6670 `Ca <- (ID<=9, K<=0.3, Si<=0.9) [RHS<=5]` | #6715, #6747 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6752, #6762 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6676, #6833 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6677 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #6680, #6681 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751, #6761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6755 `Ca <- (Al<=0.3, Ba<=0, Na<=0.9, Si<=0.9) [RHS<=5]` | #6679, #6756 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6790 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #6682 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6792 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #6683 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6831 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #6684, #6768, #6786 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6685, #6825 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6686, #6694, #6769 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6692 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6703 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6806 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6742, #6760, #6801 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6711 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #6719 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6714 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #6779, #6787, #6832 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6754, #6758 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6720 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #6753 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6727 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #6725, #6726 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6816 `Ca <- (Al<=0.3, K<=0.2, Si<=0.9, Type<=0) [RHS<=5]` | #6728 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6757 `Ca <- (Al<=0.5, Ba<=0, Na<=0.9, Si<=0.3) [RHS<=5]` | #6767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6765 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6778 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=5]` | #6784 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6794 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #6783, #6785, #6802 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6807 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6811, #6813, #6814 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6936 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #6835, #6856, #6872, #6966 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6837 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #6960, #6994 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6839 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #6943 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6840 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #6905, #6968, #7017 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #6842 `Ca <- (Al<=0, Na<=0.9, Si<=0.4) [RHS<=4]` | #6876 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6985 `Ca <- (Ba<=2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=4]` | #6846, #6848, #6857, #6858, #6859, #6860, #6885, #6886, #6919, #6933, #6938, #6939, #6961, #6963, #6987, #7009 | sbilanciata × 9; condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6976 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6906 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.1) [RHS<=4]` | #6852, #6878, #6959 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6970 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #6861, #6965 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6862 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #6907, #6949 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867, #6877 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911, #6914, #6946 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912, #6992 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6880, #6902, #6971, #7014 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6883 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6884 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #6993 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6887 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #6903, #6941 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6930 `Ca <- (Al<=0.1, ID<=7, Si<=0.9, Type<=0) [RHS<=4]` | #6889, #6981 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #6895, #7006 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6953 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=4]` | #6896, #6980 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897, #7008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6898, #6977 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6962 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.6) [RHS<=4]` | #6899 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6901 `Ca <- (Al<=0.9, ID<=9, Si<=0) [RHS<=4]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6932 `Ca <- (Mg<=0.9, Na<=0.3, Type<=0) [RHS<=4]` | #6908 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918, #6925, #6937 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6964 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #6922 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6924 `Ca <- (ID<=9, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6942 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #7010 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6990 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6954, #6979 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000, #7001 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6982 `Ca <- (Al<=0.2, ID<=9, K<=0.3, Si<=0.9) [RHS<=4]` | #6997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7024, #7027, #7075, #7316 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7026 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.8, Na<=0.2) [RHS<=3]` | #7023, #7315, #7441 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7025 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7029, #7388 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7028 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.3, Na<=0) [RHS<=3]` | #7103, #7378 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7031 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7033 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #7055, #7193, #7295 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7035 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #7260 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7036 `Ca <- (Al<=0.3, Mg<=0.9, Na<=0.1) [RHS<=3]` | #7423, #7424, #7425 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7077, #7081, #7083, #7127, #7169, #7365, #7476 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7331 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7160, #7274, #7324, #7376, #7417 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7271, #7275 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7045, #7094, #7095, #7167 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047, #7170, #7298 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7252 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7163, #7176, #7368, #7412 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7261, #7396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7052 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #7051, #7118, #7405, #7407 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7054 `Ca <- (ID<=1, K<=0.4, Si<=0.9) [RHS<=3]` | #7461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7267, #7294, #7385, #7401, #7404, #7406 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7265, #7395 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7383 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #7059, #7125, #7270, #7292 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7122, #7269, #7287 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7362, #7375 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7196, #7199, #7341, #7357, #7358, #7377, #7381, #7419 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7142, #7235, #7273 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7066 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=3]` | #7311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7165 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #7067, #7280, #7282, #7283, #7473 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7409 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7068, #7171 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7439 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7069, #7071, #7072, #7228, #7231, #7322, #7468 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7467 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #7073 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7470 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #7074 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7082 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #7076, #7078, #7079, #7367 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7080 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7084, #7086 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7089 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7325 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #7093, #7168, #7330, #7420 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7483 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #7096, #7099, #7110 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7137 `Ca <- (Al<=0.5, K<=0, Na<=0.9, Type<=0) [RHS<=3]` | #7098, #7135, #7212 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7184, #7392 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7217 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7104 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #7379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7107 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #7108, #7208, #7210, #7211, #7218 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7272 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #7113, #7223, #7350 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7129 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #7115, #7159, #7429 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7259 `Ca <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7116, #7455 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7238, #7398, #7399, #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #7289 `Ca <- (ID<=9, K<=0.3, Na<=0.8, Si<=0.7) [RHS<=3]` | #7119, #7288, #7290, #7291 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7457 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #7120 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7123 `Ca <- (ID<=9, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7452 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7124 `Ca <- (ID<=9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #7293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7126, #7318, #7321, #7413 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7138 `Ca <- (Al<=0.1, K<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7203, #7204 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7146, #7418 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7343 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #7148 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7266 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #7155, #7402 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7156 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #7430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7158 `Ca <- (Al<=0.9, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7161 `Ca <- (K<=0.9, Mg<=0.9, Na<=0) [RHS<=3]` | #7335 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7336, #7380, #7471 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7166, #7242, #7244, #7305, #7308, #7309, #7312, #7313, #7414, #7431, #7436 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7254 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=3]` | #7173, #7174, #7278, #7306, #7323 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7253 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=3]` | #7175, #7241, #7304 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7246 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=3]` | #7177, #7243, #7247, #7307, #7310 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #7465 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=3]` | #7178, #7279, #7285 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7179, #7281 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7180 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.6, Si<=0.9, Type<=3) [RHS<=3]` | #7186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7364 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=3]` | #7182, #7185, #7303 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7300 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.2, Type<=4) [RHS<=3]` | #7183 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7397 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7194, #7227, #7264, #7296, #7299, #7474 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7363 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7197 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #7354, #7356, #7427 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7361, #7370, #7480 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7201 `Ca <- (Al<=0.3, K<=0.9, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7202 `Ca <- (Al<=0.3, K<=0.9, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7205, #7206 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7351 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7207 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7214, #7478 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7229 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #7433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7256, #7302, #7415, #7435, #7477 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7233, #7320, #7416, #7432, #7440, #7442 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7234 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236, #7237, #7386 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7249 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=3]` | #7248, #7250, #7251, #7317, #7319 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #7268 `Ca <- (Al<=0.2, ID<=9, Si<=0.5, Type<=0) [RHS<=3]` | #7400, #7403 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7408 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7297, #7475 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7464 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=3]` | #7314 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7326 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7337 `Ca <- (Al<=0.8, Na<=0.9, Si<=0, Type<=0) [RHS<=3]` | #7390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7485 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #7338 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7479 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7360 `Ca <- (Al<=0.1, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=3]` | #7371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7373 `Ca <- (K<=0, Na<=0.9, Si<=0) [RHS<=3]` | #7459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7389 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7391 `Ca <- (Ba<=0, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #7426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7449 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7458 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #7453, #7454 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7696, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #7492, #7666, #7886, #7887, #8037, #8066, #8240 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7497 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7499 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7960, #8056 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7911 `Ca <- (Al<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7500, #7560, #7563, #7703, #7814, #7851, #7977, #7982, #8076, #8193 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #7501 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0) [RHS<=2]` | #7831, #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7503, #7783 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7505 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #7579, #7971 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8195 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.1, Type<=4) [RHS<=2]` | #7506, #7830, #7857, #7861, #7899 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7508, #7523, #7659, #7661, #7663, #7838, #8224, #8257, #8305, #8306 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7509, #7645, #7832, #7931, #7932, #8095, #8147 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7649 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7510, #7599, #8038 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8176 `Ca <- (ID<=4, K<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #7512, #7668, #7753, #8060, #8241 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8036 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=0.9) [RHS<=2]` | #7513, #8247 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8171 `Ca <- (ID<=9, K<=0.1, Na<=0.9, Si<=0.3) [RHS<=2]` | #7514, #7516, #8061, #8248 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7554 `Ca <- (ID<=9, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #7519, #7665, #8186 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7520 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.9) [RHS<=2]` | #7744, #7746, #7748, #7817, #7833, #8295 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7816 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #7521, #7522, #7552, #8018, #8303 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7539 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7524 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7526 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #7678 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8048 `Ca <- (Fe<=0, ID<=9, K<=0.5, Si<=0) [RHS<=2]` | #7528, #7530, #7819, #7907, #8144 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7531 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7532, #7657 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8014 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #7533, #7634, #7658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8298 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7534, #7535 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7538, #7888, #8185, #8300 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #8001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7546 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Type<=2) [RHS<=2]` | #8012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7547 `Ca <- (Al<=0.5, K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #8199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7556 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #7978 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7557, #7564 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7805 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #7558, #7671 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7811 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.9, Si<=0) [RHS<=2]` | #7559, #7561, #7578, #7624, #7709, #7712, #7896, #7979, #8079, #8138, #8219, #8223, #8287 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7566, #7700, #7716, #7773, #7781, #8114 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7568 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #8149, #8162 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7570 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8258 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7770, #8215 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7583 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #7572, #7724 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7573, #7893, #7953, #8050, #8054, #8120, #8270 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8202 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #7575, #7791 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7576, #7789 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7694 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=2]` | #7577, #7602, #7605, #8154, #8166 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7582 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #7580, #7782 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7958 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7812 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #7584, #7629, #7715, #7897, #8011, #8080, #8280, #8281, #8286, #8289 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7615 `Ca <- (Ba<=0, K<=0.9, Mg<=0.6, Na<=0.9, Si<=0.7) [RHS<=2]` | #7586, #7587, #7606, #7614, #7740, #7948, #7967, #7968, #7970, #8165 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7604 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7588, #7739, #7742 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7610 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.7) [RHS<=2]` | #7589, #7734, #7942, #8170 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7590 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7881 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #7591 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8177 `Ca <- (ID<=9, K<=0.9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7592, #7846, #7872, #7890, #8302 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8175 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #7593, #7873 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8039 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #7594, #7596, #8181 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #7597, #7601, #7754, #7755, #7820 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #8180 `Ca <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7607, #7608, #7609, #7680, #7785, #7959, #7961, #8124, #8167 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7611, #7675 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7612 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7613, #7966, #7969 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7618 `Ca <- (Al<=0.4, K<=0, Na<=0.7, Si<=0.3, Type<=2) [RHS<=2]` | #7670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8065 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #7620, #7821, #8015, #8016 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8010 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #7626 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7635 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #7633, #7638 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7780, #7905, #8115 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7640 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.9) [RHS<=2]` | #7641, #7837, #7988 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7643, #7927, #7986, #8088, #8116 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7654, #7840, #7987, #8148 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7646 `Ca <- (Al<=0.1, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #8233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #8096, #8146 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7650 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8094 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7652 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7999 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7656, #7669, #7880, #8174, #8239 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #8229 `Ca <- (Al<=0.5, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #7660, #8321 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7662, #8231, #8307 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8032 `Ca <- (Al<=0.4, ID<=9, K<=0, Na<=0.9) [RHS<=2]` | #7664 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7684 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7672, #7686, #7764, #7765 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7674 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #8311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7676, #7850 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7689 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7677, #7688, #7735, #7759, #8158, #8308 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7682 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #7679, #7681, #7690, #7763 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7683, #7706, #7719, #8150 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7685, #7766 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7692, #7695, #7741, #7768, #7769 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7691, #7854, #8267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8188 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #7699 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7701 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7749, #7750, #7751, #7760, #7761, #7762, #8119 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #7705, #8133 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7860 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.1) [RHS<=2]` | #7707, #7725 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #7975, #8282 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7798 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #7713, #7714, #7732, #7799, #7823, #7871, #7920, #8072, #8077, #8081, #8085, #8236, #8259 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #7717 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=0.9, Type<=3) [RHS<=2]` | #7947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #7720 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7722 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7723 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8291 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #8284 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8274 `Ca <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729, #7895, #8139 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8201 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=2]` | #7733, #7784, #7825, #7865, #7946, #8058, #8135, #8273 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8208 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.9, Type<=2) [RHS<=2]` | #7736, #8209 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8268 `Ca <- (Al<=0.9, Ba<=1, K<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7738, #8026 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7767 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8222 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7771, #7923, #7924, #8220, #8260, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #7940, #8161 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7775 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #8053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7776 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.6, Type<=2) [RHS<=2]` | #8052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7777 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #7779, #8153, #8264 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8265 `Ca <- (Al<=0.5, Ba<=1, K<=0.7, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7778, #8204, #8205, #8207 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7787 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #7963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7788 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #7965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7790, #8125, #8263 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7792 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #7795, #7925, #8312 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7797 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #7822, #8017, #8021 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7809, #8156, #8160 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8206, #8266 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7828 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7985 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8106 `Ca <- (Al<=0.5, ID<=1, Si<=0.9) [RHS<=2]` | #7836, #7891, #8104, #8235, #8254 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7839 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7989, #7997 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8230 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #7841, #8255 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7842 `Ca <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=2]` | #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7878 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7845, #8297 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7936 `Ca <- (ID<=9, K<=0.3, Si<=0) [RHS<=2]` | #7847, #8178 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7852, #7864, #8118, #8122, #8126 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7915 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #7853, #7919, #8198 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #8301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7974 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #7894, #7981 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8069 `Ca <- (Ba<=0, ID<=9, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #7908, #8070, #8071 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7914 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #8285 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7983 `Ca <- (Al<=0.9, Ba<=0, Mg<=0, Si<=0.2) [RHS<=2]` | #7921, #8261 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7929 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7926, #8090 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7933, #8089, #8091, #8092, #8093 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8145 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7937 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=2]` | #7956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7939 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #8320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7943 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #7950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7944 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.9, Si<=0.1) [RHS<=2]` | #7954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7945 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #7951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7990 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7993 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #7995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8023 `Ca <- (K<=0, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #8316, #8317 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8025 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=2]` | #8210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8309 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8027, #8028, #8310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029, #8075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8040 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8203, #8271 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8057 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #8055, #8131 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8074 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #8083, #8084, #8313 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8078 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=2]` | #8314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8134 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #8129, #8136 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #8113, #8130, #8200 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #8117, #8127, #8128, #8137 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8121 `Ca <- (Al<=0.9, K<=0.2, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=2]` | #8123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8152 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8157 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.1, Type<=4) [RHS<=2]` | #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #8184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #8278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8234 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #8227, #8232 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8325 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #9153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9151 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9129 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9104 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8330, #8452 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8331 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #8453 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8351, #8362, #8454 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #8455, #8597, #8629, #9264, #9295 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9380 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #8334, #8363, #8401, #8410, #8499, #8607, #9032 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8335 `Ca <- (Al<=0.4, ID<=4, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8594, #9371 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8336, #8595, #9018 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8337, #9019 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8338 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #8456, #8459, #8596 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8339 `Ca <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #8341, #8349, #8651, #8978, #8985, #9020, #9027 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8342 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8344 `Ca <- (Al<=0.6, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #8346, #8361, #8604 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8616 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #8345, #9015, #9296 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8348 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #8352, #8358, #8360, #8983, #9041, #9042, #9043 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8350 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #8460, #8706 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8354 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #9025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8356 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.3) [RHS<=1]` | #8458, #8598 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9384 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #8364, #8511, #8513, #8687, #9393 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8366 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #8470, #8707, #8970, #8971, #8972, #8974, #9108, #9166, #9452 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #9236 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #8368, #8466, #8467, #9081, #9196, #9289, #9319 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #8370 `Ca <- (Ba<=0, ID<=7, Mg<=0, Si<=0.2) [RHS<=1]` | #9337, #9344 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8375 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8376 `Ca <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=1]` | #8416, #9024 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8415, #9040 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8380 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #8381, #9233, #9234 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9240 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #8382, #8433, #8435, #8617, #9029, #9073, #9180, #9243, #9327, #9373, #9456 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8383 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8414, #9039 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #9026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8386 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=1]` | #9022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8387, #8980, #9261 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8388 `Ca <- (ID<=4, K<=0.9, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8389 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=0.9, Type<=0) [RHS<=1]` | #9260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390, #9106 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8391 `Ca <- (ID<=5, K<=0.9, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #8628, #8694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8392 `Ca <- (ID<=9, K<=0, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #9256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8868 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.9, Si<=0.2) [RHS<=1]` | #8393, #8975, #9084, #9085, #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8601 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8394, #8600, #9368 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8395 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8398, #8400, #8593 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9014 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8409, #8421 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8399 `Ca <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.4) [RHS<=1]` | #8404, #8405 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9012 `Ca <- (Ba<=1, ID<=6, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #8402, #9033 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9170 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8403, #9175, #9178 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9036 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8406 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407, #9028 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9177 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #8412, #9031, #9044, #9179, #9228 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8417 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=1]` | #8603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8418, #8420 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9338 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8419, #8422, #8602, #9334, #9357, #9358, #9364 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8424 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8429 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #9045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9242 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #8431 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8611, #9098, #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8437 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8517, #9077 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8439 `Ca <- (ID<=5, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9003 `Ca <- (ID<=6, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8441, #8442, #8447, #8979, #8997, #9004, #9088 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8443, #8643, #8645, #8647, #8653, #8977, #8984, #8986 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8627 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8444, #8635, #8663, #8711 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8636 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8445, #8449, #8633, #8640, #8657, #9091 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8668 `Ca <- (Al<=0.9, ID<=9, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.5) [RHS<=1]` | #8446, #8634, #8637 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8448 `Ca <- (ID<=9, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8638, #9089 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8457, #8650 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8464 `Ca <- (ID<=8, K<=0.9, Mg<=0, Si<=0.1) [RHS<=1]` | #8686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8465 `Ca <- (ID<=7, K<=0.9, Mg<=0, Si<=0.2) [RHS<=1]` | #8675 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8469 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #8699, #9343 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8473, #8714, #9111 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #8484, #9203, #9404 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8475 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #8757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8937 `Ca <- (K<=0.4, Mg<=0.9, Si<=0, Type<=0) [RHS<=1]` | #8476, #8480, #8489, #8552, #8742, #8743, #8744, #8752, #8793, #8795, #8875, #8966, #9353, #9399, #9461, #9478 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8478 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #9148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8479 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #9206 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9116 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.9) [RHS<=1]` | #8481, #8491, #8492, #8867, #9130, #9220, #9410 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #8482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8485, #8754, #8760 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8486 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8544, #8749 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8735, #8894 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8736 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8488, #8896 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8490 `Ca <- (Al<=0.3, Ba<=1, K<=0.4, Mg<=0.7, Si<=0.1) [RHS<=1]` | #9219, #9467 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9062 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #8494, #9064 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9381 `Ca <- (Al<=0.2, ID<=9, K<=0, Si<=0.7) [RHS<=1]` | #8495, #8504, #8506, #8576, #8682, #9009 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8496 `Ca <- (Al<=0.3, ID<=9, K<=0, Na<=0.2, Si<=0.9) [RHS<=1]` | #8585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9068 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #8497, #9328, #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9396 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #8500, #8501, #8502, #8520, #8521, #9010 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9386 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #8503 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9387 `Ca <- (Al<=0.1, ID<=9, K<=0, Si<=0.9) [RHS<=1]` | #8505 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9390 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #8510, #8518 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9065 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #8512, #9237, #9374 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9059 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #8519 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9382 `Ca <- (Al<=0.8, ID<=1, K<=0.3, Si<=0.9) [RHS<=1]` | #8522, #8524, #8525, #9007, #9107, #9231, #9321, #9398 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #9394 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #8523, #8621, #8680, #9095, #9172, #9265, #9278, #9397 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527, #8804 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8839, #8864 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8826 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8830 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8530, #8531, #8820, #8831, #8853, #9213 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8865 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #8534 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8854 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #8535 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8806 `Ca <- (Al<=0.9, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8536 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8537, #8538, #8841 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8858 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.5) [RHS<=1]` | #8539, #8840, #8852 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8540 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8541, #8545 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8863 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=1]` | #8542 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8546 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #8798, #8911 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8548 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8787, #8799 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #9244, #9309, #9310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8797 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8553, #8887, #8906, #8915, #9301 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8556 `Ca <- (Ba<=1, K<=0, Mg<=0.9, Na<=0.2, Si<=0.1) [RHS<=1]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8558 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #8562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8574 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #8575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8580, #8721, #8729, #9463 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8584, #8631 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8599 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8615 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9101, #9176 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9030, #9078, #9103, #9297 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8619 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #9021, #9266 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8625 `Ca <- (ID<=7, K<=0.9, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8623, #9002 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8993 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8626, #8991 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9254 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8639, #8669, #8670, #8672 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8641, #8655 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8644 `Ca <- (Al<=0.9, ID<=9, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #9090 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8976 `Ca <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8648 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8988 `Ca <- (ID<=4, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8649, #8658 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8994 `Ca <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8652 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9006 `Ca <- (ID<=7, K<=0.4, Mg<=0, Na<=0.9, Si<=0.5) [RHS<=1]` | #8654, #8995, #9005 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9000 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8656, #8661, #8665, #8996 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8999 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #8660 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8662 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8666, #8671, #8673 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8692 `Ca <- (Al<=0.7, ID<=4, K<=0.9, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8664, #9001 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8685 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8667 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8676, #8677, #8683, #9257 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8688 `Ca <- (Al<=0.5, ID<=9, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8693 `Ca <- (Al<=0.8, ID<=4, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8698 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8703 `Ca <- (Al<=0.5, ID<=9, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=1]` | #8992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8709 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #9483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9275 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8710, #9276, #9277, #9298, #9299 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8740, #8893, #9462 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8719 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8733 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #8732, #8766, #8895 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8734 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #9470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8741, #8746, #8753, #8897, #9471, #9473 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8745 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8771, #8772 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8750 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #8782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8751, #9146 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8756, #9147 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8957 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #8758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8762 `Ca <- (Al<=0.7, K<=0.9, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #9127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8935 `Ca <- (K<=0.9, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #8763, #8780, #8794, #8802, #8874, #8958, #9144, #9354, #9442, #9448, #9449 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #8764 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8768, #9150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8767 `Ca <- (Al<=0.6, K<=0.9, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #8781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9316, #9317 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9447 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #8785, #9139 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8936 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #8790, #8791, #8792, #8873, #8964, #9119, #9121, #9250, #9251, #9356, #9436, #9437, #9472 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8796 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #8803, #9122 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9204 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.3, Type<=3) [RHS<=1]` | #8805, #9214 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8808 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8835, #9205 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9405 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8810, #8834, #9210, #9211, #9212 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #8811, #9216 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8812 `Ca <- (Al<=0.6, Ba<=1, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #8829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8814 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8818 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8825, #8833, #8836, #8843, #8849, #8857, #8866 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #9141 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #8819 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9123 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8821, #9302 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8965 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #8822 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8823, #8832 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #8837, #8844, #8848, #9424 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9416 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8838, #8850, #8851 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9142 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #8845 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9080 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #8859, #9149 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9218 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Si<=0.9, Type<=2) [RHS<=1]` | #8862, #9208 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8890, #8902, #8923, #8927, #8929 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8908, #8909, #9460 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8910, #8931, #9475, #9476 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8878 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8901, #8928 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8879 `Ca <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9273 `Ca <- (K<=0.1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #8882, #8885 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8925 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8924 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8921, #8922, #8926, #8932 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9322 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8891, #8990, #9097, #9105 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8892 `Ca <- (Al<=0.8, Ba<=0, Fe<=0, ID<=1, Si<=0.4) [RHS<=1]` | #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9283 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #8898, #8903, #9303 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8899 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9284 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8900, #8904 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8905 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8914 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #9312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8933 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #8934, #9271, #9272, #9280, #9482 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8940 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #8941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #9023, #9365, #9369 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9050 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #9350, #9411 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9092 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #9229, #9318, #9376 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9292 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #9099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #9125, #9133, #9134, #9143, #9247, #9306 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9431 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #9126 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9132 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.8) [RHS<=1]` | #9131, #9155, #9249, #9307, #9351, #9421 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9426 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #9137 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9164 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #9159, #9163, #9315 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9207 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #9209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9246 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #9215 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9391 `Ca <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #9232, #9323 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9253 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9286 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #9281, #9285 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9287 `Ca <- (K<=0.3, Mg<=0.9, Na<=0.3, Si<=0) [RHS<=1]` | #9444, #9450 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9320 `Ca <- (ID<=2, K<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #9377, #9383 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9332 `Ca <- (Ba<=0, ID<=9, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #9339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9336 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #9333, #9359, #9361 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9335 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9360 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9345 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #9347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9346 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=1]` | #9348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9409 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9349 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9432 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #9438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9479 `Ca <- (Al<=0.2, K<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9683 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #9489, #9533, #9610 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9495 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #9541, #9552, #9761 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9509 `Ca <- (Al<=0.8, ID<=9, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #9918, #9967 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9521 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9690 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9523, #9542, #9755, #9856, #9934 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #9525 `Ca <- (Al<=0.1, ID<=3, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0]` | #9805, #9999 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9531 `Ca <- (Al<=0.1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9591, #9592, #9647, #9655, #9732, #9736 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9532 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9886, #9949, #9973 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9988 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #9543 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9964 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9548, #9551, #9556 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9562, #9596, #9597, #9600, #9602, #9603, #9604, #9607, #9608, #9618, #9636, #9637, #9638, #9639, #9640, #9641, #9642, #9643, #9651, #9657, #9659, #9660, #9662, #9673, #9674, #9676, #9677, #9697, #9744, #9745, #9746, #9752, #9754, #9757, #9806, #9812, #9813, #9814, #9815, #9816, #9859, #9862, #9863, #9873, #9880, #9885, #9901, #9915, #9922, #9950, #9951 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 0 | #9563 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9609, #9622, #9678 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9696 `Ca <- (Al<=0.4, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9567, #9735 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9611 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #9706, #9713, #9743, #9916, #9939, #9942 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9620 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #9870 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9817 `Ca <- (ID<=1, K<=0.9, Na<=0.1, Si<=0.1) [RHS<=0]` | #9649, #9818, #9978, #9981 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9913, #9991 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9995 `Ca <- (Al<=0.1, K<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0]` | #9698, #9823, #9852 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9748 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9699, #9701, #9715, #9723, #9726, #9825, #9853 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #9756 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #9703 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9704 `Ca <- (Al<=0.6, ID<=3, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #9733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9751 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9705, #9753, #9765 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9708 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=0]` | #9709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9711, #9712, #9937 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9720 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9724 `Ca <- (Al<=0.1, ID<=9, K<=0, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #9731, #9877, #9884, #9897 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9943 `Ca <- (ID<=9, K<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #9734, #9833 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9760 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #9742 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9952 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #9764, #9773, #9956 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9767 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #9923, #9926 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9821 `Ca <- (ID<=6, K<=0, Na<=0.3, Si<=0) [RHS<=0]` | #9919, #9925, #9927, #9948, #9961, #9962 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #9838 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0, Type<=1) [RHS<=0]` | #9839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9857 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #9858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9872 `Ca <- (Ba<=0, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #9874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9878 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9905 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9938 `Ca <- (ID<=3, K<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=0]` | #9944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9982 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #9985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10006 `Ba <- (RI<=0.9) [RHS<=3]` | #10003, #10005, #10007, #10009 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030, #10040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10162 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #10012 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10241 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #10013, #10026 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10069 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10153 `Ba <- (K<=0.9, Na<=0) [RHS<=2]` | #10016, #10109, #10231 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10203 `Ba <- (Al<=0.1, K<=0.7, Na<=0.9) [RHS<=2]` | #10022, #10205 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10023 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #10045, #10046 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10222 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #10027, #10063, #10120, #10225 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10110 `Ba <- (Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #10028, #10208 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10031 `Ba <- (Al<=0, Si<=0.9, Type<=1) [RHS<=2]` | #10041, #10103, #10182 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10032 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #10181 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10033 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #10212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10073, #10090, #10097, #10167, #10189, #10192, #10193, #10249 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #10039 `Ba <- (Ca<=1, K<=0.8, Na<=0.9, Si<=0.3) [RHS<=2]` | #10035, #10091, #10107 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10036, #10049, #10084, #10094, #10190, #10211, #10214 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10171 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=0.9) [RHS<=2]` | #10042, #10088, #10100, #10125 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043, #10044 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10048, #10059, #10158, #10173, #10201 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10050 `Ba <- (Ca<=2, K<=0.7, Si<=0.7, Type<=4) [RHS<=2]` | #10101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10220 `Ba <- (K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10068, #10113 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10053 `Ba <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=2]` | #10116, #10143 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10056 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #10071, #10087 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10057 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #10085, #10133 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10186 `Ba <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10058, #10082, #10172, #10209, #10227 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10060 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10165 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.9) [RHS<=2]` | #10061, #10062, #10095, #10119, #10124, #10146, #10147, #10168, #10175, #10196, #10213, #10223, #10226, #10248 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #10064 `Ba <- (Ca<=2, ID<=9, Si<=0.7) [RHS<=2]` | #10066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10149 `Ba <- (K<=0.9, Si<=0.2, Type<=1) [RHS<=2]` | #10067 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10142, #10238 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10140 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10079 `Ba <- (K<=0.2, Na<=0.9, Si<=0.9) [RHS<=2]` | #10221, #10236 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10187 `Ba <- (Mg<=0.9, Si<=0) [RHS<=2]` | #10080, #10111, #10156, #10218 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10185 `Ba <- (Al<=0.5, Ca<=2, Si<=0.9, Type<=3) [RHS<=2]` | #10081, #10083 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10228 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #10092, #10210 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10096 `Ba <- (Al<=0.2, K<=0, Type<=2) [RHS<=2]` | #10179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10216 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #10099 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10102 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10104 `Ba <- (Al<=0.1, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10105 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #10106, #10180, #10184 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10118, #10123, #10170 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10121 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10127 `Ba <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #10132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10128 `Ba <- (Al<=0.2, K<=0.9, Na<=0.7, Si<=0.7) [RHS<=2]` | #10130, #10131 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10137 `Ba <- (K<=0.9, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #10136, #10138, #10139 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10141, #10151 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10144, #10157 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10160 `Ba <- (Al<=0.9, ID<=9, Si<=0.9) [RHS<=2]` | #10247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10177 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #10195, #10197 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10206 `Ba <- (Al<=0.4, K<=0.1, Na<=0.9) [RHS<=2]` | #10200 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10219 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10250 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #10251, #10274, #10307, #10574, #10598, #10679 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10253 `Ba <- (Al<=0.1, ID<=3, Na<=0.9) [RHS<=1]` | #10325, #10460, #10520 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10255, #10326, #10461, #10683 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10607 `Ba <- (Ca<=1, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10256, #10289, #10290, #10685 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10384, #10392 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10264 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #10383, #10390, #10413, #10573, #10639 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10265 `Ba <- (Al<=0, Na<=0, Si<=0.9) [RHS<=1]` | #10300, #10301, #10435, #10455, #10590, #10594, #10667 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10315 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10268, #10316, #10367, #10465, #10487, #10500, #10522, #10658 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280, #10518, #10562, #10567 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10515 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #10271, #10286, #10299, #10320, #10346, #10350, #10352, #10353, #10396, #10399, #10402, #10403, #10416, #10418, #10420, #10429, #10431, #10433, #10434, #10483, #10497, #10526, #10539, #10540, #10541, #10570, #10584, #10599, #10600, #10608, #10613, #10643 | condizione ridondante × 27; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10277, #10625 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10528 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10597, #10630, #10632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10663 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #10282, #10659 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10440 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.9, Si<=0.4) [RHS<=1]` | #10284, #10391 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10321, #10507, #10605 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10288, #10393, #10444 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10447 `Ba <- (Al<=0.9, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #10291, #10330, #10688 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10293 `Ba <- (Ca<=2, K<=0.9, Na<=0.4, Si<=0.4) [RHS<=1]` | #10503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10294 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #10473, #10612 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10295 `Ba <- (Ca<=1, K<=0.3, Na<=0.9, Si<=0.2) [RHS<=1]` | #10432, #10660, #10661 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10329, #10334, #10618 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10509 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10297, #10304, #10306, #10472 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10328 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10621, #10652, #10653, #10655 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10689 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10303, #10373, #10686 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10511 `Ba <- (Al<=0.9, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #10305, #10506 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10311, #10362, #10462, #10555, #10640, #10649 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10312 `Ba <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10313 `Ba <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.6) [RHS<=1]` | #10468, #10475 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10314 `Ba <- (Al<=0.8, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10366, #10457, #10459, #10464 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #10317 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #10529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10365 `Ba <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=1]` | #10322, #10361, #10412, #10550 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10323 `Ba <- (Al<=0.9, ID<=9, K<=0.9, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10428, #10546 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10603 `Ba <- (Ca<=1, ID<=9, K<=0.1) [RHS<=1]` | #10324, #10456, #10563, #10579, #10602, #10656 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10377 `Ba <- (Ca<=0, ID<=9, Si<=0.5) [RHS<=1]` | #10327, #10368, #10378, #10477, #10478, #10479, #10684 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10524 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #10331, #10454, #10484, #10568 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10332 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #10333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10335 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #10397, #10398, #10417, #10419, #10422, #10423, #10424, #10430, #10535, #10536, #10537, #10538, #10542, #10585, #10627, #10648 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10337 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #10571, #10582, #10617, #10678 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10445, #10631 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10339, #10341 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10340 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #10425, #10426 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10342 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #10354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10449 `Ba <- (Al<=0.4, K<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #10343, #10409 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10344 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #10400, #10404, #10427, #10543 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10345 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #10442, #10581 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10668 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #10347, #10348, #10395, #10421, #10436, #10615, #10669 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10513 `Ba <- (Al<=0.1, Ca<=0, Na<=0.9) [RHS<=1]` | #10349, #10437, #10534, #10566, #10592, #10645 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10514 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #10351, #10498, #10499, #10572, #10583, #10586, #10587, #10601, #10666 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10623 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=1]` | #10355 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10360 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10359 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10363 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10463, #10470, #10502 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10501, #10641, #10651 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10370 `Ba <- (Al<=0.1, Ca<=0, K<=0.2, Mg<=0.9) [RHS<=1]` | #10628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10372, #10375, #10382, #10450, #10519, #10687 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10633 `Ba <- (Al<=0.8, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10380, #10387 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10493 `Ba <- (ID<=9, K<=0.9, Si<=0.1) [RHS<=1]` | #10376, #10554 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10549 `Ba <- (K<=0, Si<=0, Type<=4) [RHS<=1]` | #10385, #10676 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10401, #10611 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10548 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #10405, #10414, #10671 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10410 `Ba <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #10441, #10505, #10637, #10672 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10451, #10521 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10492 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #10448 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10604 `Ba <- (Ca<=4, ID<=8, K<=0) [RHS<=1]` | #10452, #10657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10480 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #10476, #10642 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10485 `Ba <- (Al<=0, Mg<=0.9, Na<=0) [RHS<=1]` | #10593, #10614, #10662 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496, #10681, #10682 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10510 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.5) [RHS<=1]` | #10596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10517 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #10588 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10523 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10525 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #10620 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10552 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10532, #10626, #10644 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10595 `Ba <- (Al<=0.2, Ca<=0, K<=0.5, Si<=0.2) [RHS<=1]` | #10610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10691 `Ba <- (Al<=0, ID<=9, Na<=0.5) [RHS<=0]` | #10731, #10732, #10748, #10749, #10750, #10772, #10854, #10855, #10856, #10864, #10898, #10923, #10925 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10693 `Ba <- (Al<=0.3, ID<=2, Na<=0) [RHS<=0]` | #10698, #10706, #10728, #10729, #10738, #10747, #10763, #10804, #10805, #10810, #10811, #10822, #10823, #10889, #10905, #10906, #10908, #10909, #10910, #10912, #10917, #10919 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10913 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #10694, #10695, #10708, #10765, #10767, #10770, #10848, #10849, #10859, #10863, #10928 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #10696 `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10755, #10801, #10903 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10699 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #10885 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10868 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #10700, #10702, #10703, #10704, #10705, #10718, #10719, #10722, #10723, #10724, #10725, #10726, #10734, #10735, #10736, #10737, #10740, #10741, #10742, #10743, #10745, #10746, #10756, #10759, #10760, #10771, #10775, #10778, #10780, #10787, #10788, #10789, #10790, #10792, #10793, #10794, #10795, #10808, #10813, #10814, #10815, #10820, #10825, #10827, #10829, #10830, #10831, #10832, #10833, #10834, #10835, #10844, #10850, #10851, #10857, #10858, #10860, #10861, #10862, #10865, #10869, #10870, #10874, #10875, #10876, #10877, #10878, #10882, #10886, #10891, #10920, #10921, #10922, #10932 | condizione ridondante × 74 |
| RHS=Ba, soglia 0 | #10701 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #10714, #10783, #10797, #10828, #10841, #10887 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10809 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.8) [RHS<=0]` | #10707, #10773, #10807 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10712 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #10720, #10782, #10819, #10836, #10840 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10713 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #10716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10843 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #10715, #10881, #10888, #10901 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10717 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #10791, #10824, #10867, #10884 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10730 `Ba <- (Al<=0.1, ID<=9, K<=0, Na<=0.9) [RHS<=0]` | #10890, #10933 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10733 `Ba <- (Al<=0.1, ID<=9, K<=0.7, Na<=0.1) [RHS<=0]` | #10751, #10758, #10803, #10853, #10904 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10739 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Type<=0) [RHS<=0]` | #10924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10744 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #10852 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10768 `Ba <- (Al<=0.2, ID<=8, K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10752, #10753, #10798, #10799, #10846 | sbilanciata × 5 |
| RHS=Ba, soglia 0 | #10847 `Ba <- (Al<=0.3, Ca<=1, ID<=6, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10754, #10757, #10764, #10766, #10769, #10800, #10802 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10761 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10762, #10929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10879 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #10774, #10777, #10796, #10871, #10872 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #10842 `Ba <- (Al<=0.1, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #10776, #10816, #10866, #10873, #10930 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10812, #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10880 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #10845, #10900, #10902 | sbilanciata × 3 |
| RHS=Ba, soglia 0 | #10896 `Ba <- (Al<=0, ID<=9, K<=0.3) [RHS<=0]` | #10892, #10893, #10894, #10899 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10895 `Ba <- (Al<=0.1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #10927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10916 `Ba <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10941 `Fe <- (Ba<=9) [RHS<=1]` | #10935, #10937, #10939, #10940, #10943 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #10946 `Fe <- (Al<=0.5, ID<=4, Na<=0.9) [RHS<=0]` | #10949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11109 `Fe <- (ID<=5, K<=0.9, Na<=0.3) [RHS<=0]` | #10948, #11156 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10982 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #10954, #10999, #11011, #11044, #11114 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #10956, #11012, #11122 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10975 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #10957, #10968, #10983 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11140 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #10958, #11118 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977, #11135 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11136 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #10961, #10970 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10981 `Fe <- (Al<=0.2, Mg<=0.9, Si<=0.9) [RHS<=0]` | #10962, #10966, #11030, #11042, #11043, #11111 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10963, #10987, #11063, #11102 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10984 `Fe <- (Al<=0.4, Mg<=0.9, Si<=0.2) [RHS<=0]` | #10969, #10976 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11056 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #10972, #10997, #11121 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #10979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11057 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #10986 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #10988, #11020, #11037, #11071, #11117 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10989, #11039 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11089 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #10990, #11040 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10991, #11120, #11139 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11130 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #10993, #11127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #10994, #11004, #11062, #11128, #11132, #11165 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #11093 `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | #10995, #11131, #11164 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11141 `Fe <- (Al<=0.5, ID<=9, K<=0.7, Si<=0.7) [RHS<=0]` | #10996, #11002, #11003, #11005, #11045, #11110 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11054 `Fe <- (Na<=0, Si<=0.9, Type<=1) [RHS<=0]` | #11000, #11001, #11013, #11029, #11106 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #11066 `Fe <- (ID<=9, K<=0.2, Si<=0.9) [RHS<=0]` | #11006 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11007 `Fe <- (Al<=0.2, Mg<=0.9, Type<=1) [RHS<=0]` | #11041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11092 `Fe <- (ID<=9, Mg<=0.9, Si<=0.1) [RHS<=0]` | #11008, #11086 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #11009, #11016, #11134, #11137, #11144 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #11015 `Fe <- (Al<=0.7, Ca<=1, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0]` | #11049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #11103 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11067 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #11038 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11090 `Fe <- (ID<=1, Mg<=0.9) [RHS<=0]` | #11035, #11069 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11036 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #11108 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11077 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #11047, #11155 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11076 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #11048, #11157 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11084 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #11051 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11058 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #11098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11097 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #11059, #11068 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060, #11133, #11149 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #11064, #11129, #11142 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11070 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #11079 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11073 `Fe <- (K<=0.1, Si<=0.9, Type<=2) [RHS<=0]` | #11138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11123, #11125 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11104 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Na<=0.9) [RHS<=0]` | #11115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11116 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11124 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #11126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11152 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #11158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11171 `Type <- (Ca<=9) [RHS<=6]` | #11169, #11173, #11174, #11175, #11176 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #11179 `Type <- (Al<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11177, #11185, #11188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 5 | #11189 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #11178, #11180, #11187, #11192 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #11203 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #11196, #11199, #11205, #11208 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #11286 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #11227, #11230, #11239, #11252, #11254, #11269, #11276, #11280, #11287 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #11245 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #11274 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #11253 `Type <- (Al<=0, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=2]` | #11275, #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #11263 `Type <- (K<=0, Mg<=0, Na<=0) [RHS<=2]` | #11260, #11290, #11292 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11294, #11326, #11387 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11388 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #11295, #11302 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11407 `Type <- (ID<=3, Na<=0.8, Si<=0.9) [RHS<=1]` | #11296, #11369 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11365 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #11297, #11307, #11315, #11327, #11389 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11306, #11349, #11375 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11299 `Type <- (Al<=0.9, ID<=9, Na<=0) [RHS<=1]` | #11316, #11328, #11391, #11406 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11309, #11350, #11376, #11396 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11325, #11386 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11336, #11347, #11390 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11357 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #11310, #11331, #11335 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11311, #11324, #11379, #11385 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11321, #11339, #11348, #11398, #11399, #11408 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11317 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #11334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11338, #11344, #11346, #11362, #11370, #11383, #11392, #11394, #11404 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11366 `Type <- (Al<=0.9, ID<=1) [RHS<=1]` | #11319, #11342, #11358, #11378 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11372 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #11330, #11354, #11377, #11395, #11397 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371, #11374 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11393 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11337, #11345 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11382, #11410 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11360 `Type <- (Al<=0.1, Ca<=2, ID<=9, K<=0) [RHS<=1]` | #11361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11384, #11400 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11405 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #11409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11535, #11553, #11562, #11633 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #11414 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #11551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11554, #11635, #11641 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11417 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #11524, #11555, #11636, #11642 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11419 `Type <- (Al<=0.9, ID<=2, Na<=0.2) [RHS<=0]` | #11557, #11563, #11638 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11420 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #11422, #11500 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11444 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #11421, #11532, #11546 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11522 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11423 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11428 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #11452, #11510, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11429 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11437, #11454, #11528 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11434 `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0]` | #11527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11436 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #11435, #11442 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11445 `Type <- (ID<=7, K<=0, Mg<=0, Na<=0.9) [RHS<=0]` | #11471, #11472, #11478, #11599 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11446 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #11448, #11577 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11447 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.9) [RHS<=0]` | #11449, #11477, #11480 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11453 `Type <- (ID<=3, K<=0.4, Mg<=0, Na<=0.9) [RHS<=0]` | #11627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11624 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #11457, #11549 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11511 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #11458, #11484, #11589 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11473 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #11548, #11602, #11603 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11474 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #11604 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11476 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #11479 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11481 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #11486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11613 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #11482 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11615 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #11485 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11618 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #11489, #11491, #11492, #11502 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #11490 `Type <- (Al<=0.4, ID<=5, K<=0, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11542, #11545, #11601 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11499 `Type <- (Al<=0.4, ID<=6, K<=0, Na<=0.7, Si<=0.1) [RHS<=0]` | #11543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11503 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #11580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11550 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #11507, #11567, #11607, #11617 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11508 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #11509, #11621, #11622, #11623 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11521 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11539 `Type <- (Al<=0.9, ID<=9, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #11534 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11626 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11558 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #11591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11559 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #11574, #11597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11569 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11575 `Type <- (ID<=6, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #11600 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11586 `Type <- (Al<=0.3, ID<=8, Mg<=0.2, Si<=0) [RHS<=0]` | #11596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10001 | `Ba <- (Al<=0.9) [RHS<=3]` | 2676 |
| 10007 | `Ba <- (Fe<=9) [RHS<=3]` | 3477 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 79.52%; il minimo è 79.52%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 6359 regole riduce il termine quadratico di circa **3.4 volte** ((11648/6359)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3663 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_1/soglia_9/rfd_potate_glass_107_1_soglia_9.csv`
