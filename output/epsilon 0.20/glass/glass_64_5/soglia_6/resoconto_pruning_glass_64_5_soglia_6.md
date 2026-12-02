# Potatura semantica delle RFD — glass_64_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_64_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 4709 |
| RFD rimosse | 1054 |
| Riduzione | 18.3% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 4709 |
| Cluster con più di una RFD | 428 |
| Cluster da una sola RFD | 4281 |
| RFD con donor set vuoto (non fuse) | 3869 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.50x |

## Lettura del risultato

La riduzione è 18.3% (1054 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 428 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4946 | `Ba <- (K<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | 3 | 99 | 0.2763 | 0.1161 | sbilanciata (somma distanze 0.2763 contro 0.2002) |
| 4954 | `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | 3 | 115 | 0.2002 | 0.0000 | **rappresentante** |
| 5009 | `Ba <- (Al<=0.6, Ca<=3, K<=0.1, Type<=0) [RHS<=1]` | 4 | 107 | 0.1707 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #5009 ha 4 attributi LHS contro 3 di #4954, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 13 regole; rappresentante scelta: #4799 `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4760 | `Ba <- (Al<=0.1, Ca<=4, K<=0.1) [RHS<=2]` | 3 | 96 | 1.8193 | 0.1481 | sbilanciata (somma distanze 1.8193 contro 0.9123) |
| 4766 | `Ba <- (Al<=0.1, Mg<=0.6, Type<=1) [RHS<=2]` | 3 | 98 | 1.3504 | 0.1048 | sbilanciata (somma distanze 1.3504 contro 0.9123) |
| 4796 | `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | 3 | 120 | 1.4166 | 0.0833 | sbilanciata (somma distanze 1.4166 contro 0.9123) |
| 4799 | `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]` | 3 | 110 | 0.9123 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4799 ha la somma di distanze minima (0.9123). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4760 (1.8193). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #14 `Na <- (Al<=0.6, ID<=4, K<=0, Mg<=0.6, Si<=0.1) [RHS<=0.6]` | #15 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #20 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #22, #23, #27, #28 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #34 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #21 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #24 `Na <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #25 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #45 `Na <- (Al<=0.1, ID<=6, K<=0.6, Mg<=0, Si<=0.1) [RHS<=0.5]` | #50 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #62 `Na <- (Al<=0, K<=0, Mg<=0, Si<=0.1) [RHS<=0.5]` | #52, #60, #61 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #112 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #113, #117, #132, #153, #173 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #181 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #119, #129, #135 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #170 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #136, #139, #142, #164, #168, #171, #172, #174 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.5 | #185 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #159, #175, #196, #198 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #199 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #228 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #222, #229, #230, #231, #240 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #225 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #235 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #263 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #245, #267 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #268, #291, #295, #296, #298, #299, #300, #301, #317 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #305 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #350 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #351, #368, #369, #370, #376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #526 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #471, #472, #479 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #529 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #481 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #494, #501, #522, #590, #612 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #495, #500, #523, #613, #688 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #588 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #499, #611 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #524 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #503, #532, #544, #547, #550, #606, #623, #669, #687, #699, #712, #714 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #512, #653, #660, #673, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #608 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #507, #509, #610, #654, #674, #676 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #589 `Al <- (ID<=2, K<=0.6, Na<=0) [RHS<=0.6]` | #508, #594, #599, #614, #655, #675, #696, #710 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #513 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #533 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #548 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #549, #555, #576, #579, #685, #690, #693 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #574, #622, #684 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #575 `Al <- (Ba<=0, ID<=6, K<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #621 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #615, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #739 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #746, #757, #842, #864, #890 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #745, #756, #774, #885 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #820 `Al <- (ID<=2, K<=0, Na<=0.1) [RHS<=0.5]` | #741, #747, #758, #764, #775, #835, #841, #866, #868, #889, #891 | condizione ridondante × 11 |
| RHS=Al, soglia 0.5 | #742 `Al <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #752, #759, #862, #863, #867, #877, #878 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #880 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #779 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.3) [RHS<=0.5]` | #783, #818, #834 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #812 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #854, #876, #911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #819 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #846, #870 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #836 `Al <- (ID<=6, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #887 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #849 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #882, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #970 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #915, #950, #973, #982, #984, #1001 | condizione ridondante × 6 |
| RHS=Al, soglia 0.4 | #945 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #962, #975, #1004, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.3 | #1044 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1065, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1167 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #1172, #1174, #1175, #1180, #1181, #1189, #1190, #1193, #1202, #1203, #1204 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1205 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1233 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #1219, #1220, #1221, #1228, #1230, #1235, #1237, #1239, #1240, #1241, #1242, #1247, #1249, #1250, #1251, #1252, #1253, #1254, #1255, #1268, #1277, #1279 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1366 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1497 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1610 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1892 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1525 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #1371, #1405 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1372 `K <- (Al<=0.5, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1373 `K <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1528, #1745 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1694 `K <- (Ca<=2, ID<=6, Mg<=0.3, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1375, #1615, #1695 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1543 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1376, #1530, #1771 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1379 `K <- (Al<=0.6, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1617, #1619, #1642, #1643, #1699 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1382 `K <- (Al<=0.6, Ba<=0, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1429, #1775, #1784 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1386, #1412, #1458, #1493 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1387, #1545, #1558, #1735, #1806, #1888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1388 `K <- (Ba<=0, ID<=3, Mg<=0.6, Si<=0.3) [RHS<=0.6]` | #1427 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1836 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1390 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1463, #1740 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1596, #1601, #1757 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1393 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #1451, #1518, #1846, #1879 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1394 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1395, #1513, #1550, #1785 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1515, #1569 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1881 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1444, #1473, #1477, #1478, #1486, #1510, #1521, #1522, #1572, #1594, #1598, #1627, #1634, #1635, #1760, #1762, #1799, #1845, #1852, #1875, #1877, #1880, #1882 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1401, #1717, #1736, #1755, #1764 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1586 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #1402 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1403 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #1729 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1896 `K <- (Ca<=2, ID<=2, Na<=0.4) [RHS<=0.6]` | #1407, #1897 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1408 `K <- (Ca<=1, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1483 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #1414, #1686, #1715, #1838 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1418 `K <- (Ba<=1, ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1422 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1431 `K <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1433 `K <- (Al<=0.6, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #1500, #1741 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1435 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #1499, #1887 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1438 `K <- (Al<=0.6, Si<=0, Type<=0) [RHS<=0.6]` | #1439, #1482, #1659, #1713, #1756, #1765, #1767, #1803, #1804, #1821, #1822, #1837, #1839, #1840, #1842, #1843, #1844 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #1441 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1624, #1874 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1580, #1792 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1511 `K <- (Al<=0.6, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1445, #1591, #1758 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1855 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1863 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1661 `K <- (Ca<=0, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1455, #1662, #1712 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1462 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #1494, #1501 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1728 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1673 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1475, #1861 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1796 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1476, #1578, #1579, #1590, #1593, #1798 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1761 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1479, #1583, #1589, #1783, #1794 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1716 `K <- (Al<=0.5, Ca<=0, Mg<=0.4, Type<=0) [RHS<=0.6]` | #1480 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1600 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1491 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.6) [RHS<=0.6]` | #1492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1503 `K <- (Al<=0.6, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1508 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1551, #1724, #1868 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1677, #1786, #1866 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1539 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1531, #1698 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1532 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1867 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1533, #1853 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1536 `K <- (Al<=0.2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1587, #1854 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1693, #1696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1648, #1890 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1544 `K <- (Ca<=1, ID<=5, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1616, #1697 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1549 `K <- (Al<=0.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1552 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1788 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1554 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1562 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=0.6]` | #1669, #1706 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1563 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Type<=4) [RHS<=0.6]` | #1565, #1705 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1825 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1575, #1671, #1779, #1856 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1592 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1576 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1670 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1577, #1780, #1859 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1865 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1581, #1582, #1781, #1782 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1807 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.6) [RHS<=0.6]` | #1584, #1801, #1805, #1831 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1595 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #1726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1603 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1618 `K <- (Ba<=0, ID<=6, Mg<=0.4, Na<=0.6, Si<=0.5) [RHS<=0.6]` | #1620, #1622, #1687, #1689, #1772 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #1621 `K <- (Ba<=0, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1623 `K <- (Al<=0.5, Ba<=0, ID<=4, Si<=0.6, Type<=0) [RHS<=0.6]` | #1666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1631 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1675 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1640 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1676, #1901 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1652 `K <- (Al<=0.6, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1654 `K <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1655 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #1778 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1656 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1660 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #1714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1668 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1674 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1685 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #1731 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1688 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #1690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1691 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1746, #1769 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1737 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #1718 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1738 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #1719 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1795 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1789 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #1811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1824 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #1829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1876 `K <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1864 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1918, #1970, #2050 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1908 `K <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #1909, #1978, #2021 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1916 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #2012, #2019, #2025, #2034 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1917 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #1946, #1953, #1957 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1926, #1940, #1972, #2029 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1950 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #2026, #2035 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1986 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #2002, #2011 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1996 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #2032, #2043 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2102 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #2125, #2149, #2164, #2172, #2176, #2177, #2179 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.3 | #2290 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2221, #2283, #2284, #2293, #2294 | condizione ridondante × 6 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2220, #2244, #2299 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2234 `K <- (Al<=0, Ca<=1, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.3]` | #2238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2311, #2331, #2442, #2445, #2449, #2459 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2414 `K <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.2]` | #2355, #2358, #2374, #2379, #2405, #2408, #2427, #2435 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2690 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672, #2675 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2681 `Ca <- (Al<=0.1, K<=0.3, Na<=0.6) [RHS<=6]` | #2682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2771 `Ca <- (Al<=0, Mg<=0.6) [RHS<=5]` | #2701 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2702 `Ca <- (Al<=0.6, ID<=4, Na<=0.4) [RHS<=5]` | #2774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2704 `Ca <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=5]` | #2777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2705 `Ca <- (Al<=0.5, ID<=6, Na<=0.2) [RHS<=5]` | #2775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2713, #2726, #2781, #2782 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2823 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2715 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.6, Type<=4) [RHS<=5]` | #2759, #2824 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2808 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #2738 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2748 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2811, #2812 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2788 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2818 `Ca <- (Al<=0.1, Na<=0.1) [RHS<=5]` | #2795 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2836 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2841 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2894, #2906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2867 `Ca <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2925 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2905 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.6, Type<=2) [RHS<=4]` | #2881, #2907, #2931 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #2951, #3113, #3116, #3184 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2950 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #3115 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3087 `Ca <- (ID<=6, Mg<=0.2, Na<=0.2) [RHS<=3]` | #3008, #3090 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3041 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3076 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=3]` | #3181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3077 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #3159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3078 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #3183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3185 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.6) [RHS<=3]` | #3082, #3114, #3117 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3111, #3112 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3222, #3330 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3420 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3223 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3224 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3225, #3334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3227, #3383, #3571 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3538 `Ca <- (ID<=1, K<=0.3, Na<=0.6) [RHS<=2]` | #3241, #3295 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3296 `Ca <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3430, #3461 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3326, #3530, #3569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3375 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3329, #3564 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3360 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3362 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3492 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3363 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3377 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3494 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3381 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3531 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3384 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3491, #3493 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3537 `Ca <- (ID<=6, K<=0.1, Na<=0.1) [RHS<=2]` | #3476, #3481 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3495 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #3532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3528 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3653 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #4152 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3671, #3674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3696 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3800, #3802, #4020, #4021, #4022, #4076, #4079, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4081, #4162 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #4028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3922, #4151 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #4138 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4030 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4080 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4073 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4140 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4154 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #4224, #4232, #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #4222 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #4226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4680 `Ba <- (Type<=6) [RHS<=3]` | #4674, #4677, #4678 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4682 `Ba <- (Ca<=0, Si<=0.6) [RHS<=2]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4783 `Ba <- (Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4684, #4711, #4737, #4754, #4788, #4793, #4811 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4686 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.6) [RHS<=2]` | #4710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4716 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #4687, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4688 `Ba <- (Al<=0.6, Na<=0, Si<=0.6) [RHS<=2]` | #4803, #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #4745 `Ba <- (Mg<=0.6, Na<=0.1, Type<=4) [RHS<=2]` | #4690, #4702 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4691, #4694, #4743 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692, #4782 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4755 `Ba <- (Al<=0.2, Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4695, #4742, #4748, #4780, #4792 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4786 `Ba <- (K<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #4698, #4717, #4736, #4758, #4787, #4806, #4807 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4700 `Ba <- (ID<=4, Na<=0.4) [RHS<=2]` | #4819 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4724 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #4703, #4718, #4733 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4705, #4785 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4799 `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]` | #4707, #4732, #4738, #4759, #4760, #4761, #4764, #4766, #4772, #4773, #4774, #4796 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #4709 `Ba <- (Al<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #4797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4779, #4822 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4714 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #4727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4728, #4751 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4734, #4781, #4809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4720 `Ba <- (Al<=0.1, Ca<=1, Si<=0.6) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4726 `Ba <- (Al<=0.6, ID<=6, Si<=0.6) [RHS<=2]` | #4765, #4790 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4744, #4778 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4741 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #4763, #4791 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4815 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #4775, #4795, #4798 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4776 `Ba <- (Al<=0.3, Ca<=4, K<=0.1, Type<=2) [RHS<=2]` | #4777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4826 `Ba <- (Al<=0.1, ID<=3, Na<=0.6) [RHS<=1]` | #4941, #5063, #5078 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4889, #4925, #4971, #5032, #5033, #5070, #5089 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4852, #4860, #4871, #4896, #4915, #4924, #4936, #4944, #4950, #4951, #4953, #4962, #4964, #4985, #4986, #5006, #5028, #5035, #5036, #5037, #5039, #5040, #5060, #5061, #5086 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #4833, #4942, #5077, #5085 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4837, #5029 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4838 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #4845, #4848, #4858, #4859, #4935, #5014, #5025, #5049 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #4839 `Ba <- (Al<=0.6, Na<=0.1, Si<=0.4) [RHS<=1]` | #5051 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4841 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=1]` | #4869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4842 `Ba <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.4) [RHS<=1]` | #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4844 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #4959, #5024, #5072 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4846 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #5015, #5021, #5045, #5048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4864, #4938, #4977, #4979, #4981, #5046, #5080, #5087 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879, #4923, #4997 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4894 `Ba <- (Ca<=2, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4856, #4948, #4983, #5038, #5055 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4974 `Ba <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=1]` | #4857, #4892, #4960, #4972, #5034 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4863, #4970, #4990, #5073, #5088 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865, #4996 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4866 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4, Type<=2) [RHS<=1]` | #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4899 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4870 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #4982 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4875 `Ba <- (Al<=0.6, Na<=0, Type<=0) [RHS<=1]` | #4949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4876 `Ba <- (Al<=0, Na<=0.4, Type<=0) [RHS<=1]` | #5003 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #4877, #5004 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4883 `Ba <- (ID<=6, K<=0.6, Mg<=0.3, Si<=0.2) [RHS<=1]` | #5018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4973 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #4884, #4897 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4994 `Ba <- (Ca<=1, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4886, #5043 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5019 `Ba <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4888 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4958, #4963, #5056 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4895 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5017, #5031, #5079 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #5012, #5069 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5065 `Ba <- (Al<=0.4, ID<=6, K<=0.1) [RHS<=1]` | #4905, #4926 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #4943, #4975, #5005 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5082 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #4918 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4919 `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5074 `Ba <- (Al<=0.6, Ca<=3, ID<=4, Na<=0.5) [RHS<=1]` | #4921, #5075, #5076 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #5084 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #4940, #5083 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #4946, #5008, #5009 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4956 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4957 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4969 `Ba <- (Ca<=2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4991 `Ba <- (K<=0.6, Mg<=0.6, Si<=0, Type<=1) [RHS<=1]` | #4992, #4995, #5016 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #5044 `Ba <- (Al<=0, Ca<=2, Mg<=0.6, Si<=0.5) [RHS<=1]` | #5071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5090 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #5124 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5260 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #5094, #5135, #5137, #5146, #5167, #5168, #5169, #5207, #5248 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #5095 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #5206, #5231, #5247 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5097 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #5230 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5099 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #5113, #5163 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #5103 `Ba <- (ID<=2, K<=0.6, Si<=0) [RHS<=0]` | #5139, #5140, #5179, #5186 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5104 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5147 `Ba <- (Al<=0.5, ID<=2, K<=0.6, Mg<=0.2, Si<=0.1) [RHS<=0]` | #5105, #5144, #5145, #5208, #5215 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5107 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0]` | #5198, #5199 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5108 `Ba <- (Al<=0.1, K<=0.3, Na<=0.6, Si<=0.1) [RHS<=0]` | #5200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5109 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.2) [RHS<=0]` | #5116, #5141, #5142, #5157, #5183, #5197, #5201, #5272 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5110 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #5204, #5228, #5246 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5112 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #5156 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5130 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Type<=0) [RHS<=0]` | #5267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5138 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #5212 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5150 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.6) [RHS<=0]` | #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5177, #5262 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5202 `Ba <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0) [RHS<=0]` | #5222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5249 `Ba <- (Al<=0.1, ID<=6, Na<=0.1, Si<=0.6) [RHS<=0]` | #5213 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5218 `Ba <- (Al<=0.3, ID<=2, K<=0.6, Si<=0.1) [RHS<=0]` | #5258, #5271 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5252 `Ba <- (Al<=0.3, ID<=6, Na<=0.3, Si<=0.1) [RHS<=0]` | #5259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5261 `Ba <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5284 `Fe <- (Type<=6) [RHS<=1]` | #5278, #5281, #5282 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5286 `Fe <- (Al<=0.5, ID<=4, Na<=0.6) [RHS<=0]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5288 `Fe <- (Al<=0.6, ID<=5, Na<=0.3) [RHS<=0]` | #5431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5290 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #5344, #5362 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5291 `Fe <- (Al<=0.6, Na<=0.4, Si<=0.4) [RHS<=0]` | #5292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5295 `Fe <- (ID<=3, Si<=0) [RHS<=0]` | #5427, #5434 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5296 `Fe <- (Al<=0.2, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5297 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #5350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5298 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #5345 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5299 `Fe <- (Al<=0.3, K<=0.2, Si<=0.4) [RHS<=0]` | #5314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5406 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #5300, #5372 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5302 `Fe <- (Mg<=0.6, Si<=0.1, Type<=2) [RHS<=0]` | #5395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5303 `Fe <- (Mg<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5304 `Fe <- (ID<=6, K<=0.3, Si<=0.6) [RHS<=0]` | #5376 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5318 `Fe <- (Al<=0, K<=0) [RHS<=0]` | #5311, #5366, #5402, #5415 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5319 `Fe <- (ID<=6, K<=0.1) [RHS<=0]` | #5321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5322 `Fe <- (K<=0.1, Si<=0.6, Type<=2) [RHS<=0]` | #5405, #5423 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5343, #5382, #5404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5328 `Fe <- (Al<=0.2, Ca<=0, Si<=0.6) [RHS<=0]` | #5413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5361 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5365, #5407 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5346 `Fe <- (ID<=6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5334, #5380 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5374, #5378 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5341 `Fe <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=0]` | #5348, #5392 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5360, #5383 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5409 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #5352 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5353, #5422 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #5355 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5367 `Fe <- (Al<=0.6, Ca<=1, Na<=0, Si<=0.6) [RHS<=0]` | #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5368 `Fe <- (Al<=0.5, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=0]` | #5385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5369 `Fe <- (Ca<=2, Na<=0.6, Si<=0.4, Type<=1) [RHS<=0]` | #5371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5437 `Fe <- (Al<=0, Type<=2) [RHS<=0]` | #5370 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5375 `Fe <- (Ca<=2, ID<=4, K<=0.6) [RHS<=0]` | #5379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5426 `Fe <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=0]` | #5377 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5381 `Fe <- (Al<=0.2, Mg<=0.6, Type<=1) [RHS<=0]` | #5420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5386 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5414 `Fe <- (Ca<=0, Na<=0, Si<=0.6) [RHS<=0]` | #5388 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5391 `Fe <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.4) [RHS<=0]` | #5425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5393 `Fe <- (Al<=0.5, ID<=6, Mg<=0.5) [RHS<=0]` | #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5430 `Fe <- (Ca<=1, ID<=5, Na<=0.6) [RHS<=0]` | #5432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5446 `Type <- (Fe<=6) [RHS<=6]` | #5442, #5444, #5445, #5447 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #5451 `Type <- (K<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5449, #5457 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #5453 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #5458, #5461 | condizione ridondante × 2 |
| RHS=Type, soglia 5 | #5462 `Type <- (Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5473, #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #5508 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #5534 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5559 `Type <- (ID<=6, K<=0.6, Na<=0.5) [RHS<=1]` | #5555, #5592 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5556 `Type <- (Al<=0.6, Ca<=1, ID<=3) [RHS<=1]` | #5571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5558 `Type <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5568 `Type <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5575 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #5569 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5590 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #5580 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5586 `Type <- (Al<=0.6, ID<=6, Si<=0.4) [RHS<=1]` | #5594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5599 `Type <- (ID<=1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5600 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #5610, #5623, #5660, #5681, #5692, #5703 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5602 `Type <- (ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0]` | #5751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5603 `Type <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=0]` | #5616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5604 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #5617, #5618, #5643, #5644, #5647, #5649, #5654, #5675, #5691, #5697, #5711, #5712, #5721, #5722, #5723, #5725, #5738 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #5606 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #5619, #5664, #5749 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5672 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #5607, #5620, #5670, #5750 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #5627 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5611, #5612, #5628, #5629, #5636, #5637, #5642, #5650, #5655, #5657, #5662, #5677, #5702, #5745, #5757, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5639 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #5614 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5624 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #5708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5630 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5678 `Type <- (ID<=3, Na<=0.2, Si<=0.6) [RHS<=0]` | #5638, #5679, #5680, #5728, #5755 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5651 `Type <- (ID<=6, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0]` | #5652, #5753, #5756 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5653 `Type <- (ID<=4, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5659, #5690, #5715, #5724 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5726 `Type <- (Al<=0.6, ID<=2, K<=0) [RHS<=0]` | #5732, #5733, #5734, #5735, #5739, #5740 | condizione ridondante × 6 |
| RHS=Type, soglia 0 | #5736 `Type <- (Al<=0.6, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #5741, #5742 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5754 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.6) [RHS<=0]` | #5761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5280 | `Fe <- (K<=0.6) [RHS<=1]` | 1014 |
| 5284 | `Fe <- (Type<=6) [RHS<=1]` | 1421 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 72.67%; il minimo è 72.67%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 4709 regole riduce il termine quadratico di circa **1.5 volte** ((5763/4709)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3869 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_5/soglia_6/rfd_potate_glass_64_5_soglia_6.csv`
