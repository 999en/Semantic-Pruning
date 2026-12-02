# Potatura semantica delle RFD — glass_43_2, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_43_2.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3435 |
| RFD rimosse | 2328 |
| Riduzione | 40.4% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3435 |
| Cluster con più di una RFD | 643 |
| Cluster da una sola RFD | 2792 |
| RFD con donor set vuoto (non fuse) | 2441 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.81x |

## Lettura del risultato

La riduzione è 40.4% (2328 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 643 cluster fusi la copertura reciproca minima è 0.7006, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 3 regole; rappresentante scelta: #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4868 | `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | 4 | 38 | 0.2222 | 0.0000 | **rappresentante** |
| 4898 | `Ba <- (Ca<=1, K<=0.6, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | 5 | 38 | 0.2222 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 5051 | `Ba <- (Al<=0.6, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | 4 | 32 | 0.4444 | 0.2222 | sbilanciata (somma distanze 0.4444 contro 0.2222) |

La regola #4898 ha 5 attributi LHS contro 4 di #4868, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 26 regole; rappresentante scelta: #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3083 | `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | 4 | 178 | 2.7915 | 0.0000 | **rappresentante** |
| 3084 | `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=3]` | 4 | 161 | 4.2423 | 0.0955 | sbilanciata (somma distanze 4.2423 contro 2.7915) |
| 3107 | `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | 4 | 235 | 4.2442 | 0.1128 | sbilanciata (somma distanze 4.2442 contro 2.7915) |
| 3110 | `Ca <- (K<=0.4, Mg<=0.2, Si<=0.6, Type<=3) [RHS<=3]` | 4 | 187 | 4.7370 | 0.1437 | sbilanciata (somma distanze 4.7370 contro 2.7915) |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #3083 ha la somma di distanze minima (2.7915). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #3110 (4.7370). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #14 `Na <- (Al<=0.6, ID<=4, K<=0, Mg<=0.6, Si<=0.1) [RHS<=0.6]` | #15, #21 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #96 `Mg <- (Al<=0.2, Ca<=0, ID<=6, K<=0.2, Na<=0.6) [RHS<=0.6]` | #97, #98 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #191 `Mg <- (ID<=1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #118, #131, #134 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #119, #129, #135 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #195 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.6) [RHS<=0.5]` | #123, #124, #143, #144, #145, #149, #150, #154, #156, #158 | condizione ridondante × 10 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #159, #175, #184 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #185 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #196, #198 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #220 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #235 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #263 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #245, #267, #293, #304, #305, #323 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #260 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #291, #302, #303, #318, #319 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #298, #299 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #269 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #295 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #384 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #326, #327, #352 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #378 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #328, #329, #346, #366, #367 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.1 | #448 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #485 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #532, #560, #601, #669, #677, #678, #682, #684, #686, #687, #691, #694, #698, #699, #712 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #590 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #494, #501, #663 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #588 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #499, #522, #611 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #653, #673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #660, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #513 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #657, #658, #659, #662 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #533 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #612 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #774, #783, #834, #862, #870 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #819 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #742, #759, #779, #818, #846, #867, #877 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #752 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #756, #863, #878, #885 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #876, #879, #898 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #836 `Al <- (ID<=6, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #767, #840, #865, #869, #892, #894 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #974, #986, #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010, #1014, #1015 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #1166 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #1167, #1168, #1169, #1170, #1171, #1172, #1173, #1174, #1175, #1176, #1177, #1178, #1179, #1180, #1181, #1182, #1183, #1184, #1185, #1186, #1187, #1188, #1191, #1192, #1193, #1194, #1195, #1196, #1197, #1198, #1199, #1200, #1201, #1202, #1203, #1204, #1205, #1206, #1207, #1208, #1209, #1210, #1211, #1212 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 0.6 | #1189 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1216 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #1213, #1214, #1215, #1217, #1218, #1219, #1220, #1221, #1222, #1223, #1224, #1225, #1226, #1227, #1228, #1229, #1230, #1231, #1232, #1233, #1234, #1235, #1236, #1237, #1238, #1239, #1241, #1242, #1243, #1244, #1245, #1247, #1248, #1249, #1250, #1251, #1252, #1253, #1254, #1255, #1256, #1257, #1258, #1259, #1260, #1261, #1262, #1263, #1264, #1265, #1266, #1267, #1268, #1269, #1270, #1271, #1272, #1273, #1274, #1275, #1276, #1277, #1278, #1279, #1280, #1281, #1282, #1283, #1284, #1285 | condizione ridondante × 55; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=Si, soglia 0.5 | #1240 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.5]` | #1246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #1301 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #1286, #1287, #1288, #1289, #1290, #1291, #1292, #1293, #1294, #1295, #1296, #1297, #1298, #1299, #1300, #1302, #1303, #1304, #1305, #1306, #1307, #1308, #1309, #1310, #1311, #1312, #1313, #1314, #1315, #1316, #1317, #1318, #1319, #1320, #1321, #1322, #1323, #1324, #1325, #1326, #1327, #1328, #1329, #1330, #1331 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Si, soglia 0.3 | #1332 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #1333, #1334, #1335, #1336, #1337, #1338, #1339, #1340, #1341, #1342, #1343, #1344, #1345, #1346, #1347, #1348, #1349, #1350, #1351, #1352, #1353, #1354, #1355, #1356, #1357, #1358, #1359, #1360, #1361 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #1362 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #1363, #1364 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1366, #1386, #1412, #1493, #1618, #1620, #1622, #1666, #1687, #1689, #1772, #1802 | condizione ridondante × 10; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1367 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #1747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1418, #1610 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1892 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1434 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #1371, #1427, #1525, #1526, #1556, #1691, #1746, #1769 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1527, #1646, #1693, #1696 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1373 `K <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1528, #1745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1374, #1378, #1532, #1654 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1694 `K <- (Ca<=2, ID<=6, Mg<=0.3, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1375, #1615, #1695 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1376, #1530, #1643, #1650 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1379 `K <- (Al<=0.6, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1619, #1699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426, #1814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1383 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #1819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1384, #1401, #1419, #1420, #1421, #1514, #1520, #1550, #1663, #1717, #1722, #1736, #1755, #1764, #1785, #1791, #1820, #1869 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1586 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #1385, #1402 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1387, #1545, #1558, #1559, #1735, #1750, #1806, #1830, #1888 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #1390 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1388, #1463, #1740 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1435, #1458, #1499, #1623, #1655, #1656, #1778, #1836, #1887, #1894 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1391, #1438, #1439, #1440, #1444, #1465, #1473, #1477, #1478, #1482, #1483, #1486, #1510, #1521, #1522, #1557, #1572, #1594, #1598, #1627, #1634, #1635, #1659, #1713, #1734, #1756, #1760, #1762, #1765, #1766, #1767, #1799, #1803, #1804, #1821, #1822, #1837, #1839, #1840, #1842, #1843, #1844, #1845, #1852, #1875, #1877, #1878, #1880, #1882, #1883, #1895 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1515 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1881 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1567, #1568, #1599 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1403 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #1563, #1565, #1705 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1564 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1496, #1540, #1644, #1651, #1885 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1789 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #1408, #1811 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1410 `K <- (Ca<=1, ID<=3, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1546, #1658, #1828 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1424 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1777 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #1425, #1773 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1846 `K <- (Ca<=1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1429, #1518, #1775, #1784 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1707 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1430, #1441, #1624, #1874 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1524 `K <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.6]` | #1432, #1495, #1504, #1641, #1645, #1649 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1433 `K <- (Al<=0.6, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #1500, #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1577, #1580, #1581, #1780, #1781, #1792, #1865 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1445, #1511, #1569, #1591, #1758, #1787, #1864, #1876 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #1446 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1476, #1578, #1579, #1590, #1593, #1796, #1798 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456, #1457, #1855, #1863 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1462, #1494, #1501, #1728 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1470 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.6]` | #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1475, #1677, #1786, #1866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1761 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1479, #1583, #1589, #1673, #1783, #1794, #1861 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1600 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588, #1726 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1491 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.6) [RHS<=0.6]` | #1492, #1506, #1555, #1825 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1497 `K <- (Al<=0.6, ID<=3, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1621, #1741, #1770 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1498 `K <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #1613 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1685 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #1503, #1730, #1731 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1508 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1549, #1551, #1721, #1724, #1774, #1868 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1512 `K <- (Al<=0.2, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1587 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1539 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1531, #1547, #1697, #1698 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1867 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1533, #1853 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1873 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1535, #1582, #1782 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1871 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1536, #1854 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1647, #1754, #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1648, #1688, #1690, #1890 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1560 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #1543, #1617, #1642, #1771 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1812 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1544, #1657 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1553 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1548, #1552, #1900 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1562 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=0.6]` | #1669, #1706 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1575, #1671, #1779, #1795, #1856 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1668 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1576, #1592, #1858 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1805 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #1584, #1801, #1807, #1831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1595 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1603 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1607, #1684 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1889 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1616, #1652, #1891 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1631 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1630, #1675 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1640 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1676, #1901 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1893 `K <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1653, #1884 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1667 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1670 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1674, #1859, #1862 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1719 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1720 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1793 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1788 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1725 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1738 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #1816 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1824 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #1829, #1832 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1918, #1926, #1931, #1939, #1940, #1970, #1972, #1973, #1975, #1991, #2029, #2031, #2038, #2048 | condizione ridondante × 14 |
| RHS=K, soglia 0.5 | #1903 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #1904, #1927, #1941, #1962, #1968, #1979, #1981, #2008, #2039, #2049 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1930, #1949, #2024, #2036, #2050 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1908 `K <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #1909, #1978, #1989, #2021 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #2013 `K <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0) [RHS<=0.5]` | #1910, #1953 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1992, #1996, #2020, #2032, #2043 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1933 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #1948, #1951, #2009, #2027, #2033 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #1965 `K <- (Al<=0.1, Mg<=0, Si<=0) [RHS<=0.5]` | #1937, #1986, #1993, #2002, #2006, #2011, #2016, #2030, #2045 | condizione ridondante × 9 |
| RHS=K, soglia 0.4 | #2055 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #2090, #2121, #2131, #2145, #2189, #2192, #2193, #2196 | condizione ridondante × 8 |
| RHS=K, soglia 0.4 | #2060 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #2138, #2139 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2155 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2065, #2173 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2066 `K <- (Al<=0.1, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2153 `K <- (Al<=0.1, Mg<=0, Si<=0, Type<=1) [RHS<=0.4]` | #2067, #2078, #2110, #2117, #2132, #2134, #2135, #2137, #2152, #2169, #2180, #2191 | condizione ridondante × 12 |
| RHS=K, soglia 0.4 | #2118 `K <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0, Si<=0.6, Type<=0) [RHS<=0.4]` | #2156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2220, #2221, #2244, #2283, #2284, #2290, #2293, #2294, #2299 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2209 `K <- (Ba<=1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #2206, #2222, #2256, #2257, #2258, #2271, #2273, #2274, #2278, #2285, #2295, #2297, #2298 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.3 | #2235 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #2255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2415 `K <- (Al<=0.2, Mg<=0, Si<=0, Type<=0) [RHS<=0.2]` | #2309, #2310, #2317, #2327, #2356, #2376, #2377, #2378, #2407, #2428, #2441 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2311, #2331, #2442, #2445, #2449, #2459 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2323 `K <- (Ca<=1, ID<=6, Mg<=0, Na<=0.1) [RHS<=0.2]` | #2316, #2332, #2447 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #2373 `K <- (Al<=0.1, Mg<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.2]` | #2375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #2544 `K <- (Al<=0.2, ID<=6, Mg<=0, Si<=0) [RHS<=0.1]` | #2481, #2490, #2518, #2548 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #2633 `Ca <- (ID<=4, Si<=0.4) [RHS<=6]` | #2651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2697 `Ca <- (Al<=0.1, Na<=0.4) [RHS<=6]` | #2634, #2656, #2681 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2668, #2670, #2676, #2678, #2683, #2684, #2685, #2686, #2688, #2692, #2695, #2696, #2699, #2700 | condizione ridondante × 16 |
| RHS=Ca, soglia 6 | #2636 `Ca <- (Mg<=0.6, Na<=0.3) [RHS<=6]` | #2677 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2663 `Ca <- (K<=0.1, Na<=0.6) [RHS<=6]` | #2637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638, #2650, #2657, #2674 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #2639 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #2649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2640 `Ca <- (Al<=0.6, K<=0.3, Si<=0.2) [RHS<=6]` | #2652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2641 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #2643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2645 `Ca <- (ID<=6, K<=0.5, Si<=0.6) [RHS<=6]` | #2698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2665 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #2646, #2653, #2680 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2648 `Ca <- (Ba<=0, K<=0, Si<=0.6) [RHS<=6]` | #2660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2658, #2690 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672, #2675 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2691 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #2693 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2701 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #2741, #2809 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2702 `Ca <- (Al<=0.6, ID<=4, Na<=0.4) [RHS<=5]` | #2774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2704 `Ca <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=5]` | #2777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2737 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #2705 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2708, #2713, #2726, #2780, #2781, #2782 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #2813 `Ca <- (Al<=0, Si<=0.3) [RHS<=5]` | #2709 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2823 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2717 `Ca <- (Mg<=0.6, Na<=0) [RHS<=5]` | #2753, #2756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2719 `Ca <- (Al<=0.6, K<=0.4, Si<=0) [RHS<=5]` | #2721, #2728, #2746 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #2722 `Ca <- (Al<=0.3, K<=0, Si<=0.6) [RHS<=5]` | #2773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2796 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2723, #2724, #2768, #2801 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2725, #2761, #2826 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2750 `Ca <- (ID<=6, K<=0.1) [RHS<=5]` | #2727 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2730, #2732, #2785, #2787, #2789, #2791 | sbilanciata × 6 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786, #2790 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2819 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #2733, #2740, #2792 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735, #2739 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2808 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #2738, #2815 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2748 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2807 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #2749, #2811, #2812 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2758, #2762, #2799, #2827 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2779, #2788 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2757 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #2794 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2802 `Ca <- (K<=0.6, Na<=0.4, Si<=0.4) [RHS<=5]` | #2763, #2828 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2765 `Ca <- (Al<=0.4, ID<=6, Si<=0.5) [RHS<=5]` | #2764, #2766, #2820, #2822 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #2803 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6) [RHS<=5]` | #2767, #2784, #2793 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2817 `Ca <- (Al<=0.4, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2814, #2816 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2832 `Ca <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=4]` | #2844, #2853, #2873, #2896, #2916, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2833 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #2899 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2874 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #2834, #2918, #2944 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2835 `Ca <- (Al<=0, Na<=0.6, Si<=0.4) [RHS<=4]` | #2856 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2836 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2841, #2866 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2894 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2837, #2842, #2868, #2906, #2922, #2945 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2845, #2870, #2881, #2897, #2905, #2907, #2912, #2913, #2924, #2925, #2926, #2928, #2931, #2936, #2937 | condizione ridondante × 15 |
| RHS=Ca, soglia 4 | #2864 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #2840, #2858, #2872, #2876, #2910, #2915 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #2846 `Ca <- (Al<=0.1, K<=0.2, Na<=0.6, Si<=0.4) [RHS<=4]` | #2855, #2877, #2884, #2885, #2903, #2940 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2847 `Ca <- (Al<=0.2, K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2857, #2883 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2920 `Ca <- (K<=0, Na<=0.4, Si<=0.6) [RHS<=4]` | #2848, #2852, #2921 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2850, #2879, #2923 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2919 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2851, #2902 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2871, #2911, #2941 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #2901 `Ca <- (Al<=0.3, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2878, #2880 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2938 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2914 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #2900, #2939 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2908 `Ca <- (Al<=0.2, K<=0.2, Na<=0) [RHS<=4]` | #2917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2935 `Ca <- (ID<=6, Na<=0.4, Si<=0.5) [RHS<=4]` | #2934 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2950 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #2948, #2952, #3070, #3115 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #2951, #2953, #2973, #2974, #3077, #3113, #3116, #3159, #3184, #3200 | sbilanciata × 8; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #2957 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3041, #3118, #3148, #3157, #3176 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2958 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.3) [RHS<=3]` | #3033 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2959 `Ca <- (Al<=0.1, Mg<=0.6, Na<=0.6) [RHS<=3]` | #2980, #3144 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3098 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #2960, #3043, #3096, #3151 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2962 `Ca <- (ID<=1, K<=0.4, Si<=0.6) [RHS<=3]` | #3197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3089 `Ca <- (ID<=2, K<=0.3, Na<=0.6) [RHS<=3]` | #2963, #3056 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3054 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #2964, #2966, #3014, #3095, #3104, #3153, #3166, #3167 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3013, #3092, #3105, #3162 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #2967 `Ca <- (ID<=6, K<=0.5, Si<=0.2) [RHS<=3]` | #3011, #3102 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2970 `Ca <- (Mg<=0.6, Si<=0, Type<=2) [RHS<=3]` | #2993, #3137, #3149, #3155 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2971 `Ca <- (Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3133, #3134 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3024 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #2972, #3186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3203 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #2975, #3161 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #2977, #3044, #3046, #3047, #3075, #3076, #3078, #3082, #3084, #3106, #3107, #3110, #3111, #3112, #3114, #3117, #3168, #3169, #3171, #3180, #3181, #3183, #3185, #3199, #3205 | sbilanciata × 14; condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #2978, #3045, #3170, #3198 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #2979, #2981, #2983, #3108 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #3145 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #2984, #2985, #2986, #3069, #3109 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #2987 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #3208 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3147 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #2989 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3037 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Si<=0.3) [RHS<=3]` | #2991, #3039, #3179 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2992 `Ca <- (K<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3067, #3141 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #3048, #3049, #3050, #3154, #3156 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2997 `Ca <- (K<=0.6, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #3028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3002 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #2999, #3003, #3074, #3150 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3004, #3127, #3130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3080 `Ca <- (ID<=6, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3005, #3081, #3101, #3103 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #3087 `Ca <- (ID<=6, Mg<=0.2, Na<=0.2) [RHS<=3]` | #3007 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3093 `Ca <- (Al<=0.1, ID<=6, Si<=0.6, Type<=0) [RHS<=3]` | #3008, #3038, #3163, #3193 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3194 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #3009 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3010 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #3086, #3088, #3091, #3211 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #3094 `Ca <- (Al<=0.2, ID<=6, Si<=0.5, Type<=0) [RHS<=3]` | #3012, #3164, #3165, #3192 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3015 `Ca <- (Al<=0.6, K<=0, Na<=0.6, Type<=0) [RHS<=3]` | #3016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3025 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #3018, #3032, #3207 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3126 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3019, #3129, #3190 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3022 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #3040, #3178 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3063 `Ca <- (Al<=0.3, K<=0.6, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3027, #3071 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3064 `Ca <- (Al<=0.3, K<=0.6, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3029, #3030 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3122 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #3031 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3034, #3073, #3142 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3042 `Ca <- (K<=0.6, Mg<=0.6, Na<=0) [RHS<=3]` | #3068, #3100, #3128, #3209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3052 `Ca <- (Al<=0.1, ID<=6, Si<=0.2) [RHS<=3]` | #3051, #3177 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3058 `Ca <- (Al<=0.4, Mg<=0.6, Si<=0) [RHS<=3]` | #3059, #3061, #3120, #3140, #3172, #3174 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3062 `Ca <- (Al<=0, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3125 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3131 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3065, #3066, #3124 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3119 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #3072 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3079 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3085 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.4, Si<=0.6) [RHS<=3]` | #3206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3173 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3132, #3139 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3189 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #3188, #3191 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3219, #3239, #3240, #3241, #3250, #3252, #3281, #3307, #3536 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #3216 `Ca <- (Al<=0, ID<=4, Na<=0.6) [RHS<=2]` | #3475, #3478, #3479, #3616 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3217 `Ca <- (Al<=0, ID<=6, Na<=0.1) [RHS<=2]` | #3229, #3423, #3514, #3592, #3595 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3218 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #3402 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3220 `Ca <- (Al<=0.1, ID<=2, Na<=0.6) [RHS<=2]` | #3234 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3222, #3330, #3495, #3532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3420 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3223, #3446, #3567 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3224 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3376, #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3225, #3334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3227, #3312, #3329, #3360, #3365, #3375, #3378, #3383, #3498, #3564, #3570, #3571, #3610 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #3231 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #3233, #3582 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3255 `Ca <- (ID<=6, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #3232, #3559 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3421 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #3235, #3366, #3499 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3620 `Ca <- (Ba<=0, ID<=6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3237, #3238, #3318, #3354, #3397, #3407, #3623 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3450, #3483 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3245 `Ca <- (Al<=0, K<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #3388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3249, #3279, #3291, #3337, #3338, #3452, #3466, #3469, #3486, #3487, #3529 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #3251 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #3345 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3348 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #3257, #3435, #3443, #3445, #3553 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3350 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3258, #3444, #3509, #3576, #3608 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3342 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #3259, #3313, #3316, #3343, #3510, #3512, #3609 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3384 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3261, #3273, #3363, #3409, #3437, #3491, #3493, #3551 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3298 `Ca <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.6) [RHS<=2]` | #3262, #3369, #3560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3263, #3310, #3322, #3326, #3524, #3526, #3527, #3530, #3569 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274, #3436, #3554 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3575 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3265, #3325, #3427, #3600 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3358 `Ca <- (Ba<=0, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #3267, #3268, #3412, #3424, #3462, #3534, #3587, #3601 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3543 `Ca <- (ID<=6, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #3269, #3270, #3372, #3392, #3545, #3597 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3585 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3393 `Ca <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #3272, #3548, #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3275, #3306, #3327, #3328, #3331, #3377, #3380, #3381, #3414, #3441, #3531 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #3346 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3280, #3284, #3455, #3456, #3457, #3628 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3347 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3283, #3286 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3459 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #3288, #3290, #3293, #3472, #3474 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #3387 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3289, #3389, #3470 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3520 `Ca <- (Al<=0.6, ID<=1, Si<=0.4) [RHS<=2]` | #3295, #3368, #3405 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3296 `Ca <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3371, #3430, #3461, #3477 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3297 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2) [RHS<=2]` | #3476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3299, #3630 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3500 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #3300, #3304, #3305, #3594 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3522 `Ca <- (Al<=0.5, ID<=1, Si<=0.6) [RHS<=2]` | #3301, #3538, #3586, #3589 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3521 `Ca <- (Al<=0.1, ID<=3, Si<=0.6) [RHS<=2]` | #3302, #3401, #3480, #3506, #3593 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #3562 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3309, #3528 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3311, #3314, #3315, #3566 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3319, #3353, #3396, #3542 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3321 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3517 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #3323, #3391, #3544 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3333 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.6, Type<=4) [RHS<=2]` | #3431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3340 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #3344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3557, #3604 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3415 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #3361, #3410, #3492, #3494, #3497, #3558 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3364 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3370, #3590 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3537 `Ca <- (ID<=6, K<=0.1, Na<=0.1) [RHS<=2]` | #3394, #3404, #3619 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3406 `Ca <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=2]` | #3395, #3481, #3624 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3403, #3550, #3622 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3588 `Ca <- (Ba<=0, K<=0.4, Mg<=0, Si<=0.1) [RHS<=2]` | #3425 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3442 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=2]` | #3432, #3433 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3438 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #3556 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3439 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #3440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3448 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #3617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3507 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3473, #3511, #3555, #3625, #3626 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3484 `Ca <- (Ba<=0, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #3488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3501 `Ca <- (ID<=6, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #3584, #3596, #3598 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3508, #3607, #3629 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3541 `Ca <- (ID<=6, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3565 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3568 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.6, Type<=0) [RHS<=2]` | #3578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3579 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0, Type<=1) [RHS<=2]` | #3614 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3631 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #3632, #3652, #3695, #3696, #3697, #3698, #3702, #3708, #3718, #3756, #3769, #3787, #3804, #3871, #3902, #3904, #3923, #3926, #3930, #3931, #3995, #4004, #4032, #4033, #4091, #4092, #4099, #4100, #4109, #4113, #4158, #4160, #4161, #4169, #4248 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #3997 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #3633, #3730, #3743, #3998, #4200 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4029 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3635, #3640, #3703 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3647 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3636, #3637, #3648, #3704, #3707, #3793, #3974, #3977 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3638, #3705, #3792, #3802, #3970, #4162 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4196 `Ca <- (Al<=0.1, ID<=3, K<=0.6, Si<=0.6) [RHS<=1]` | #3639, #3742, #3796, #4000 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3641, #3691, #3692, #3741, #3790, #3967, #3993, #4126, #4207 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3642 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3643, #3706, #3791, #3805, #3815, #3959, #3968 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3831 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Mg<=0.6, Si<=0.6) [RHS<=1]` | #3644, #3662 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4204 `Ca <- (Al<=0.3, ID<=6, K<=0.1, Si<=0.1) [RHS<=1]` | #3645, #3825, #3826, #3955, #3969 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3646, #3950, #3975, #3981 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3649 `Ca <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #3832, #3963 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3919, #4046, #4150, #4179, #4241, #4270 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3654 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1]` | #3797, #3921, #4074, #4135 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3655 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #3830 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4073 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3661, #3667, #3669, #3676, #3677, #3679, #3680, #3682, #3683, #3788, #3794, #3964, #3971, #3978, #4193 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4020 `Ca <- (ID<=1, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3664, #3960, #4167, #4194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3980 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.6, Si<=0.3) [RHS<=1]` | #3666, #3684, #3789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4124 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]` | #3670, #3693, #3749, #3976, #4076, #4127, #4195 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3671, #4138, #4141, #4142 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3672 `Ca <- (ID<=4, K<=0.6, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #4136, #4137 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3673 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=0.6, Type<=0) [RHS<=1]` | #3948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3674, #4031, #4140 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3803 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #3675, #3750, #3879, #3918, #3961, #3965, #4139, #4254, #4255 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4021 `Ca <- (ID<=2, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=1]` | #3678, #4080, #4121 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4079 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #3681, #3979, #4081, #4116 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4086 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #3686, #3687, #3721, #3770, #3771, #3776, #3784 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #4090 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #3688, #3689, #3782, #4156 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3709 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #3690, #3768, #3775, #3988 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3699 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #4026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3957 `Ca <- (ID<=6, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3700, #3810, #3811, #3812, #3813, #3827, #3949, #3951, #3953, #3954, #3956, #4134 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3711 `Ca <- (ID<=6, K<=0.6, Mg<=0, Si<=0.2) [RHS<=1]` | #3715, #4181 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4038 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3719, #4268 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4042 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #3720, #3843, #3882, #4044, #4232, #4235, #4240 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3839 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #3722, #3724, #3851 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3723, #3848, #3858 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3939 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #3726, #3727, #3850, #3870, #3883, #3941, #4040, #4043, #4133, #4253 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #4177, #4269 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3799 `Ca <- (Al<=0.6, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3731, #3747, #3881, #3903, #3972, #3983, #4003, #4010, #4023, #4168, #4170, #4238, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3999 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3732, #3733, #3734, #4005, #4007, #4009 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4205 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #3735, #3737, #3738, #4210 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3736, #3962, #4011, #4028 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4019 `Ca <- (ID<=6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3739, #3820, #4206 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3740 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.2, Si<=0.6) [RHS<=1]` | #3829, #4217 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4203 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #3748 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3752 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3874, #3880 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4266 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #3753, #3899, #4128 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3754 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #3875, #3876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3755 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3878, #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4084 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #3758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3759 `Ca <- (Ba<=0, K<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #4104 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3760 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #4223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3985 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #3761, #3834, #3844, #3896, #4068, #4236, #4257 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4012 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #3765 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3772 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3773 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #4182, #4184, #4219 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4147 `Ca <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3774, #3907, #3908, #4279 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3777, #4015, #4087 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3925 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #3785, #3927, #3990, #4089 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3928 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #3786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3800 `Ca <- (Al<=0.6, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4008, #4166, #4265 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3817 `Ca <- (Al<=0.5, ID<=6, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3806, #3818, #3819, #3822, #3824 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #3958 `Ca <- (ID<=4, K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.3) [RHS<=1]` | #3807, #3814, #3821, #3823 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4119 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #3816, #4209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4202 `Ca <- (Al<=0.6, ID<=1, K<=0.4, Si<=0.6) [RHS<=1]` | #3833, #4118, #4213, #4214 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4063 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3835, #3863, #4045, #4105, #4224 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3938 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #3836, #3869, #3942, #4047, #4067, #4069, #4070, #4176, #4178, #4272 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837, #4267 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891, #4226, #4237 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3842, #3884, #3888, #3889, #3894 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885, #4107 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3845 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3847 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #3864, #3865, #3887, #4062 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #4057 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895, #4108 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3937 `Ca <- (Al<=0.6, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #3854, #3855, #3868, #4049, #4066 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #4041 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #3856, #3861 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4055, #4172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4053 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #3862, #4052 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3866 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3872, #3922, #4130, #4151, #4271 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4258 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #3873, #4051, #4250 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3897 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3943, #4072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900, #4276 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3912 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4154 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3913, #3914, #3915 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3933 `Ca <- (Al<=0.1, Na<=0, Si<=0.3, Type<=2) [RHS<=1]` | #4148, #4164, #4229, #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3935 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.5) [RHS<=1]` | #4039, #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4260 `Ca <- (Fe<=0, ID<=1, K<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #3946 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4022 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3952, #4030, #4075, #4163 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3987 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #3992, #4095 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4001 `Ca <- (Al<=0, ID<=4, Na<=0.5, Si<=0.6) [RHS<=1]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4048 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #4054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4173 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4059 `Ca <- (Al<=0.5, Ba<=0, Mg<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #4060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4129 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #4103, #4106 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4277 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4131, #4132, #4174, #4275, #4278 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #4192 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4149 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #4153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4221 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4183, #4185, #4220 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4189 `Ca <- (Al<=0.4, Mg<=0.6, Si<=0, Type<=1) [RHS<=1]` | #4259, #4273 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4244 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #4245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4281 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #4282, #4291, #4292, #4293, #4296, #4298, #4299, #4310, #4334, #4335, #4336, #4348, #4349, #4352, #4353, #4360, #4399, #4400, #4402, #4403, #4404, #4415, #4424, #4431, #4432, #4433, #4463, #4472, #4480, #4490, #4504, #4514, #4522, #4531, #4532, #4533, #4554, #4567, #4585, #4600, #4611, #4615, #4616, #4629, #4633, #4641, #4649, #4650, #4652, #4654, #4655, #4660 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4435 `Ca <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.2) [RHS<=0]` | #4285, #4300, #4301, #4322, #4329, #4342, #4344, #4458, #4459, #4664 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4288 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #4316, #4326, #4478 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4290 `Ca <- (Al<=0.3, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #4297, #4307, #4312, #4375, #4440, #4445, #4473, #4474, #4481, #4540, #4553, #4604, #4621, #4626, #4640, #4643, #4644 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #4311 `Ca <- (Al<=0.1, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4323, #4324, #4330, #4361, #4401, #4409, #4460, #4637 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4482 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.6) [RHS<=0]` | #4317, #4492, #4583 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4659 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #4319, #4484, #4662 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4430 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #4377, #4386, #4434 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4382 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4577 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4428 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #4447, #4454, #4609, #4617 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #4477 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #4446, #4572 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4618 `Ca <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #4448, #4449, #4603 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #4450 `Ca <- (Al<=0.1, ID<=6, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0]` | #4592 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4452 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #4453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4558 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #4564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4608 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0]` | #4575 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4653 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #4656, #4670 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #4678 `Ba <- (Fe<=6) [RHS<=3]` | #4672, #4674, #4676, #4677, #4680 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #4684 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4717, #4736, #4793 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4814 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #4686 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4687 `Ba <- (Al<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #4716, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4702 `Ba <- (Ca<=4, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4690, #4745 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4691 `Ba <- (Al<=0.2, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4780, #4792 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4692 `Ba <- (Al<=0.6, K<=0.6, Si<=0.4) [RHS<=2]` | #4782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4694, #4695, #4742, #4743, #4748, #4755 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4758 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4703 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4734 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #4705 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4732 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.6) [RHS<=2]` | #4707, #4764, #4766 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4709 `Ba <- (Al<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #4797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4710 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #4720, #4769 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4711 `Ba <- (K<=0.4, Si<=0.6, Type<=4) [RHS<=2]` | #4807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4779, #4822 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4815 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #4715, #4728, #4751, #4775, #4795, #4798 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4781, #4809 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4722 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #4784, #4823 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4765 `Ba <- (Ca<=2, ID<=6, Si<=0.6) [RHS<=2]` | #4726, #4790 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4783 `Ba <- (Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4737, #4754, #4808, #4811 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4776, #4777, #4778 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #4741 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #4763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4805 `Ba <- (Ca<=2, Na<=0.4, Si<=0.5) [RHS<=2]` | #4747, #4789 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4749, #4753, #4757 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4759, #4761, #4772, #4773, #4774, #4799 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4785, #4786, #4806 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4813 `Ba <- (Al<=0.2, Na<=0) [RHS<=2]` | #4821 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4826 `Ba <- (Al<=0.1, ID<=3, Na<=0.6) [RHS<=1]` | #4941, #5078 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5053 `Ba <- (Al<=0.1, ID<=1) [RHS<=1]` | #4827 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4889, #5089 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #5043 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4924, #4964, #5035, #5037, #5040, #5042 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #4886 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4842 `Ba <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.4) [RHS<=1]` | #4833, #4922 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4837, #5002, #5029 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4838 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #4848, #4858, #4935, #5071 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4844 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #4925, #5070, #5072 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4845 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #4975, #5025, #5044, #5049 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4903 `Ba <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=1]` | #4850, #4888, #4979, #4981, #5019, #5046, #5087 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4861 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #4852, #4853, #4860, #4871, #4915, #4917, #4944, #4945, #4950, #4951, #4952 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4980 `Ba <- (Al<=0.1, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=1]` | #4854, #4855 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4974 `Ba <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=1]` | #4857, #4892, #4893, #4960, #4972, #5034 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4859 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #4943, #4961, #5005 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4863 `Ba <- (K<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4864 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4865 `Ba <- (Ca<=2, Mg<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898, #5051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4872 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #4905, #4926, #5065 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #4927 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #4877 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #5069, #5073 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5059 `Ba <- (Ca<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #4896 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4897 `Ba <- (Ca<=1, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=1]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978, #5018 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5017, #5031, #5079 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4904 `Ba <- (Ca<=2, K<=0.6, Mg<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #5088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5082 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #4918, #5083 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4919 `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5084 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #4921, #4940, #5074, #5075, #5076 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4997 `Ba <- (Al<=0.4, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #4923 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4928 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #5038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4962 `Ba <- (Al<=0.6, Ca<=0, Na<=0.6, Si<=0.6) [RHS<=1]` | #4931, #5007, #5039 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5060 `Ba <- (Ca<=0, Na<=0.6, Si<=0.3) [RHS<=1]` | #4934 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4985 `Ba <- (Ca<=0, ID<=6, Si<=0.5) [RHS<=1]` | #4936, #4986, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #4942, #5077, #5085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4948 `Ba <- (Al<=0.6, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4983, #5055 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4953 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #5006 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #5008, #5009 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4956 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4957 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4958, #4963, #5056 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #4971, #5032, #5033 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #5028 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #4966, #5036, #5041 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4969 `Ba <- (Ca<=2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4977 `Ba <- (Ca<=2, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #5080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4991 `Ba <- (K<=0.6, Mg<=0.6, Si<=0, Type<=1) [RHS<=1]` | #5016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5012 `Ba <- (Al<=0.4, Mg<=0.6, Si<=0.5, Type<=0) [RHS<=1]` | #5013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5015 `Ba <- (Al<=0.2, Mg<=0.6, Si<=0.2, Type<=1) [RHS<=1]` | #5045, #5048 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5027 `Ba <- (Al<=0.1, ID<=6, Mg<=0.6) [RHS<=1]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5090 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #5092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5091 `Ba <- (Al<=0, ID<=6, Na<=0.5) [RHS<=0]` | #5127, #5266 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #5252 `Ba <- (Al<=0.3, ID<=6, Na<=0.3, Si<=0.1) [RHS<=0]` | #5094, #5135, #5146, #5167, #5169, #5207, #5248 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #5096 `Ba <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0]` | #5231 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5099 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #5163, #5202, #5222, #5230 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5105, #5137, #5144, #5145, #5147, #5168, #5177, #5208, #5209, #5215, #5218, #5256, #5258, #5259, #5262, #5271 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #5199 `Ba <- (Al<=0, K<=0.3, Mg<=0.6, Si<=0.5) [RHS<=0]` | #5107, #5198 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5116 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #5197 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5124 `Ba <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.1) [RHS<=0]` | #5213, #5249 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #5223 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #5149 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5150 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.6) [RHS<=0]` | #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5200 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5159 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5219 `Ba <- (Al<=0, ID<=6, K<=0.6, Si<=0.6) [RHS<=0]` | #5268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5242 `Ba <- (Al<=0, ID<=6, K<=0.3) [RHS<=0]` | #5240, #5244, #5245 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5243 `Ba <- (Al<=0.1, ID<=6, K<=0) [RHS<=0]` | #5272 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5261 `Ba <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5275 `Fe <- (Mg<=0.6) [RHS<=1]` | #5276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5282 `Fe <- (Ba<=6) [RHS<=1]` | #5278, #5280, #5281, #5284 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5432 `Fe <- (Ca<=2, ID<=4, Na<=0.6) [RHS<=0]` | #5286, #5289 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5288 `Fe <- (Al<=0.6, ID<=5, Na<=0.3) [RHS<=0]` | #5359, #5431 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #5290 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #5311, #5344, #5362, #5366, #5370, #5388, #5424 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5291, #5371, #5386 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5292 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #5293, #5337, #5368, #5385 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #5294, #5331 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5312 `Fe <- (Al<=0.2, Na<=0.6, Type<=2) [RHS<=0]` | #5296, #5307 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5350 `Fe <- (Al<=0, Mg<=0.6) [RHS<=0]` | #5297, #5437 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5308 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #5298, #5322, #5327, #5345, #5405, #5423 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #5299, #5330 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5300 `Fe <- (Mg<=0.1, Na<=0.6) [RHS<=0]` | #5372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5317 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #5302, #5332, #5338, #5395 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5396 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #5303, #5316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5319 `Fe <- (ID<=6, K<=0.1) [RHS<=0]` | #5304, #5347, #5354, #5360, #5376, #5383 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305, #5398, #5436 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5313, #5336, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5320 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #5352, #5358, #5409, #5421 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5321 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #5430 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5323, #5343, #5364, #5369, #5382, #5390, #5391, #5404, #5425 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5365, #5393, #5394, #5407 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5341, #5348, #5374, #5378, #5392 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #5340 `Fe <- (ID<=3, Mg<=0.6) [RHS<=0]` | #5375, #5379 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5346 `Fe <- (ID<=6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5349 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #5381, #5420 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5351 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #5406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5353, #5422 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #5355 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5367 `Fe <- (Al<=0.6, Ca<=1, Na<=0, Si<=0.6) [RHS<=0]` | #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5426 `Fe <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=0]` | #5377 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5418 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #5429, #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 6 | #5447 `Type <- (Ba<=6) [RHS<=6]` | #5440, #5442, #5444, #5445, #5446 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #5453 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #5448, #5450, #5455, #5458, #5461 | condizione ridondante × 5 |
| RHS=Type, soglia 5 | #5449 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5451, #5457, #5459, #5462 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5473, #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #5553 `Type <- (Al<=0.6, ID<=3, Na<=0.6) [RHS<=1]` | #5558, #5565, #5591, #5595 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #5583 `Type <- (Al<=0.2, ID<=4) [RHS<=1]` | #5554, #5587 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #5559 `Type <- (ID<=6, K<=0.6, Na<=0.5) [RHS<=1]` | #5555, #5566, #5592, #5596 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5561 `Type <- (ID<=2, Si<=0.6) [RHS<=1]` | #5556, #5568, #5571, #5577, #5578, #5581, #5582, #5585 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560, #5586, #5594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5562 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #5573, #5579 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #5575 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #5593 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5603 `Type <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=0]` | #5599, #5616, #5623, #5633, #5644, #5681, #5697, #5703, #5721, #5732, #5747 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=Type, soglia 0 | #5600 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #5604, #5627, #5636, #5650, #5756, #5758 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5672 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #5602, #5621, #5634, #5751 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #5678 `Type <- (ID<=3, Na<=0.2, Si<=0.6) [RHS<=0]` | #5606, #5619, #5630, #5638, #5653, #5749 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5607 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #5620, #5679, #5750, #5759 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5624 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #5610, #5660, #5708 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5615 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #5622, #5631, #5641, #5760 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #5617 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #5748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5643 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #5726, #5739 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5647 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.6) [RHS<=0]` | #5711 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5649 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=0.6) [RHS<=0]` | #5723, #5734, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5680 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #5657, #5662 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5752 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5670, #5755, #5757 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5722 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #5733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4673 | `Ba <- (Na<=0.6) [RHS<=3]` | 648 |
| 4680 | `Ba <- (Type<=6) [RHS<=3]` | 1421 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 45.60%; il minimo è 45.60%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3435 regole riduce il termine quadratico di circa **2.8 volte** ((5763/3435)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 2441 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_2/soglia_6/rfd_potate_glass_43_2_soglia_6.csv`
