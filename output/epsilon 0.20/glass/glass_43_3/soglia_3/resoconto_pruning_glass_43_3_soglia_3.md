# Potatura semantica delle RFD — glass_43_3, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_43_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1313 |
| RFD rimosse | 198 |
| Riduzione | 13.1% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1313 |
| Cluster con più di una RFD | 98 |
| Cluster da una sola RFD | 1215 |
| RFD con donor set vuoto (non fuse) | 1039 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.32x |

## Lettura del risultato

La riduzione è 13.1% (198 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 98 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 2 regole; rappresentante scelta: #502 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 499 | `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Na<=0.3) [RHS<=3]` | 4 | 5 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 502 | `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=3]` | 3 | 5 | 0.0000 | 0.0000 | **rappresentante** |

La regola #499 ha 4 attributi LHS contro 3 di #502, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #1455 `Type <- (Al<=0.3, ID<=2, Na<=0.3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1455 | `Type <- (Al<=0.3, ID<=2, Na<=0.3) [RHS<=0]` | 3 | 8 | 0.0000 | 0.0000 | **rappresentante** |
| 1459 | `Type <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=0]` | 3 | 8 | 0.1111 | 0.0000 | sbilanciata (somma distanze 0.1111 contro 0.0000) |
| 1501 | `Type <- (Ca<=1, ID<=2, Na<=0.3) [RHS<=0]` | 3 | 9 | 0.4444 | 0.0000 | sbilanciata (somma distanze 0.4444 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1455 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1501 (0.4444). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #160, #161, #165 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.2 | #181 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #192, #201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.3 | #233 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #234, #237, #238, #240, #242, #243, #245 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #369 `K <- (Al<=0.1, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.2]` | #324, #341, #356 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #502 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=3]` | #499 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #506 `Ca <- (Mg<=0.3, Si<=0, Type<=2) [RHS<=3]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #555, #567 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #511 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=3]` | #515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #512, #516, #517, #521, #542, #543 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #560 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #528 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #537 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=3]` | #538, #539 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #556 `Ca <- (K<=0, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=3]` | #581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #591 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #562, #572, #584, #585 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #577 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=3]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #599 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #594 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #649 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #716 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #607, #651 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #708 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #631, #699 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #645 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #690, #704 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #661 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #659 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #865 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #735, #736, #789 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #737, #820, #821, #823 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #740 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #842 `Ca <- (Al<=0.2, K<=0.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #829 `Ca <- (K<=0.3, Mg<=0.3, Si<=0, Type<=0) [RHS<=1]` | #787, #840 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #805 `Ca <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #808, #809, #810, #818, #822 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #828 `Ca <- (K<=0.2, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #887 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #857 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1036, #1040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1045, #1096 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #1049 `Ba <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1095 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091, #1092 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067, #1073, #1098 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1057 `Ba <- (Al<=0.2, Si<=0.1, Type<=3) [RHS<=2]` | #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1062 `Ba <- (K<=0.3, Na<=0) [RHS<=2]` | #1108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1065 `Ba <- (Na<=0.3, Si<=0) [RHS<=2]` | #1070, #1085, #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1066 `Ba <- (Al<=0.1, Ca<=1, Si<=0.3) [RHS<=2]` | #1082 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1075 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3) [RHS<=2]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1077 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.3) [RHS<=2]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1078, #1083, #1093 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1088 `Ba <- (Al<=0.3, Ca<=2, K<=0) [RHS<=2]` | #1107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1115 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=1]` | #1150 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1117 `Ba <- (Al<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #1139, #1168, #1173, #1175, #1191 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1119 `Ba <- (Al<=0.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #1198 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1120 `Ba <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #1159 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1121 `Ba <- (Al<=0.2, Na<=0.2, Si<=0.3) [RHS<=1]` | #1160 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1122 `Ba <- (Al<=0.3, Mg<=0.3, Na<=0) [RHS<=1]` | #1132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1125 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #1196 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1141 `Ba <- (ID<=3, K<=0.1) [RHS<=1]` | #1126, #1187 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1127 `Ba <- (Al<=0.3, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1138 `Ba <- (K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1172 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1140 `Ba <- (K<=0, Si<=0, Type<=3) [RHS<=1]` | #1174, #1186, #1201 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1166 `Ba <- (Al<=0.3, Ca<=0, K<=0) [RHS<=1]` | #1154, #1164, #1203 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1162 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #1155, #1182 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #1180 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1171 `Ba <- (Al<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1179 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1208 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #1218, #1221, #1225, #1239, #1246, #1253, #1257, #1277, #1278, #1279, #1297, #1303 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1229, #1240, #1249, #1262, #1265, #1272, #1282, #1288, #1291 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1227 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #1228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1301 `Ba <- (Al<=0.3, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1238, #1242 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1286 `Ba <- (Al<=0.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #1245, #1250, #1293 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1247 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1271 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Si<=0.2) [RHS<=0]` | #1260, #1302 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1273 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.3, Na<=0) [RHS<=0]` | #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1321 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #1356, #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #1322 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #1331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1352 `Fe <- (Al<=0.3, Ca<=2, Si<=0.3) [RHS<=0]` | #1323, #1344 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1326 `Fe <- (Mg<=0.3, Si<=0.3) [RHS<=0]` | #1346 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1360 `Fe <- (ID<=3, Mg<=0.3) [RHS<=0]` | #1327, #1347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1355 `Fe <- (Al<=0.3, Si<=0) [RHS<=0]` | #1367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1371 `Fe <- (Al<=0.2, Mg<=0.3) [RHS<=0]` | #1363 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #1426 `Type <- (Al<=0, Mg<=0.2, Si<=0.1) [RHS<=2]` | #1389, #1391, #1393, #1403, #1404, #1416, #1420 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #1439 `Type <- (Ba<=1, ID<=3, Na<=0.3) [RHS<=1]` | #1432, #1452 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1436 `Type <- (ID<=2, Si<=0.3) [RHS<=1]` | #1443 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1455 `Type <- (Al<=0.3, ID<=2, Na<=0.3) [RHS<=0]` | #1459, #1461, #1467, #1501, #1502 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1460, #1500, #1505 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1466 `Type <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0]` | #1458, #1503 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1469, #1470, #1490 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475, #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1483 `Type <- (Al<=0.3, Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1481, #1496 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1495 `Type <- (ID<=2, K<=0.3, Mg<=0) [RHS<=0]` | #1492 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1309 | `Fe <- (Ca<=3) [RHS<=1]` | 777 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 436 |

Copertura: Cov(A→B) = 52.86%, Cov(B→A) = 91.47%; il minimo è 52.86%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1313 regole riduce il termine quadratico di circa **1.3 volte** ((1511/1313)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1039 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_3/soglia_3/rfd_potate_glass_43_3_soglia_3.csv`
