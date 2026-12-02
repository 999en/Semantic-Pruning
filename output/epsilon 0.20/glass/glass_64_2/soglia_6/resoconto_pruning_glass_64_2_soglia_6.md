# Potatura semantica delle RFD — glass_64_2, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_64_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 4424 |
| RFD rimosse | 1339 |
| Riduzione | 23.2% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 4424 |
| Cluster con più di una RFD | 582 |
| Cluster da una sola RFD | 3842 |
| RFD con donor set vuoto (non fuse) | 3210 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.70x |

## Lettura del risultato

La riduzione è 23.2% (1339 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 582 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 5 regole; rappresentante scelta: #4879 `Ba <- (Al<=0.6, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4851 | `Ba <- (Al<=0.6, Ca<=2, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | 5 | 53 | 0.4213 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 4878 | `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | 4 | 45 | 0.5172 | 0.1509 | sbilanciata (somma distanze 0.5172 contro 0.4213) |
| 4879 | `Ba <- (Al<=0.6, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | 4 | 53 | 0.4213 | 0.0000 | **rappresentante** |

La regola #4851 ha 5 attributi LHS contro 4 di #4879, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 8 regole; rappresentante scelta: #4942 `Ba <- (Al<=0.6, ID<=4, Na<=0.4, Type<=0) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4919 | `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | 4 | 13 | 0.9295 | 0.0833 | sbilanciata (somma distanze 0.9295 contro 0.3974) |
| 4920 | `Ba <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=1]` | 4 | 13 | 0.8462 | 0.1538 | sbilanciata (somma distanze 0.8462 contro 0.3974) |
| 4942 | `Ba <- (Al<=0.6, ID<=4, Na<=0.4, Type<=0) [RHS<=1]` | 4 | 12 | 0.3974 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4942 ha la somma di distanze minima (0.3974). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4919 (0.9295). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #14 `Na <- (Al<=0.6, ID<=4, K<=0, Mg<=0.6, Si<=0.1) [RHS<=0.6]` | #15, #21 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #20 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #22, #23, #27, #28 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.6 | #96 `Mg <- (Al<=0.2, Ca<=0, ID<=6, K<=0.2, Na<=0.6) [RHS<=0.6]` | #97 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #112 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #117, #132, #171, #173 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #181 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #119, #135, #199 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #127 `Mg <- (Ca<=0, ID<=4, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #120, #121, #123, #128, #143, #144, #149, #195 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #129 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #131 `Mg <- (Ca<=2, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #179 `Mg <- (Ca<=0, ID<=2, Na<=0.2) [RHS<=0.5]` | #150, #156, #161, #162, #194 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #159 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #164 `Mg <- (Al<=0.2, ID<=1, K<=0, Si<=0.6) [RHS<=0.5]` | #168, #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #185 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #215 `Mg <- (Ca<=0, ID<=3, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #206 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #220 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #230 `Mg <- (Al<=0.6, ID<=2, K<=0, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #263 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #245, #293 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #253 `Mg <- (Ca<=0, ID<=2, Na<=0.3, Si<=0.3) [RHS<=0.3]` | #250, #251, #257, #279 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #298 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #269 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #320 `Mg <- (Al<=0.3, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #299 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #326 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #366 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #329, #346, #367 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #350 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #351, #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #529 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #481 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #494 `Al <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.2) [RHS<=0.6]` | #501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #495 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #500, #507, #513, #608, #654 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #503 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #606, #647 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #564 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #505, #532, #646, #668, #669, #712, #713, #714 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #509, #610, #615 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #660, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #574 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #622, #624, #682, #684, #686, #691 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #673 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #613 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #612, #698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #745 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #752, #756, #863, #878 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #748 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Si<=0.1) [RHS<=0.5]` | #851, #913 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #837 `Al <- (ID<=2, K<=0.6, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #759, #865, #867 | condizione ridondante × 3 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #945, #974, #975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #1046 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1189 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1203 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.3) [RHS<=0.6]` | #1204, #1205, #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #1213 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #1284, #1285 | condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #1233 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #1238, #1241, #1246, #1250, #1252, #1253, #1255 | condizione ridondante × 7 |
| RHS=Si, soglia 0.4 | #1286 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #1291, #1308, #1330 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1367 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #1613 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1896, #1897 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1405 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #1371, #1778, #1789 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1373, #1527, #1528, #1531, #1539, #1547, #1611, #1693, #1696, #1697, #1698, #1745 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1377 `K <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1393, #1451, #1518, #1596, #1701, #1708, #1757, #1846, #1879 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #1496 `K <- (Al<=0.5, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1407, #1410, #1498, #1828 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1523 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #1418, #1614, #1646, #1653, #1754, #1884, #1893 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1422, #1533, #1853, #1867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1435 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #1501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1441 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1567, #1624, #1868, #1874 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #1442 `K <- (Ca<=1, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1448, #1855 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1793, #1863 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1559, #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1476 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1495 `K <- (Al<=0.1, ID<=4, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1504, #1641 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1825 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #1506, #1666 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1508 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1551, #1724 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1525 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1526 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #1656, #1727 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1540 `K <- (Ca<=2, ID<=3, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1546, #1644, #1739 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1544 `K <- (Ca<=1, ID<=5, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1584, #1805, #1807, #1812 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1556 `K <- (Al<=0.5, Ba<=0, Fe<=0, ID<=4, Si<=0.6) [RHS<=0.6]` | #1623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1738 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #1607, #1719, #1817 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1811, #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1657 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=0.6) [RHS<=0.6]` | #1824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1747 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #1658 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1801, #1831 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1829 `K <- (Al<=0.2, Ca<=1, ID<=5, Mg<=0.6) [RHS<=0.6]` | #1832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1930, #1991, #1992, #1996, #2020, #2031, #2032, #2038, #2043, #2048 | condizione ridondante × 10 |
| RHS=K, soglia 0.5 | #1903 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #1967, #1968, #1981, #2039 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1970, #2050 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1908 `K <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #1909, #1978, #1989 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1931 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1973 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1933 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #2009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1948 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #1951, #2027, #2033 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #2023 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #1953 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #2013 `K <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0) [RHS<=0.5]` | #2021 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2155 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2060 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2065 `K <- (Al<=0.1, ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #2118 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2101 `K <- (Ca<=1, Mg<=0, Na<=0, Si<=0.6) [RHS<=0.4]` | #2158, #2175 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2173 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.4]` | #2138, #2139, #2156 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #2202 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #2212 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #2316 `K <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #2332, #2447 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2345 `K <- (Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.2]` | #2359, #2380, #2411, #2419, #2433 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #2493 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #2576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2699 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2637 `Ca <- (Al<=0.6, K<=0.1, Si<=0.6) [RHS<=6]` | #2683, #2692 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638, #2650 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2645 `Ca <- (ID<=6, K<=0.5, Si<=0.6) [RHS<=6]` | #2698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2646 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #2653, #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #2648 `Ca <- (Ba<=0, K<=0, Si<=0.6) [RHS<=6]` | #2660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2690 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2668 `Ca <- (Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2686, #2688 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2684 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.6) [RHS<=6]` | #2696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2685 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.6) [RHS<=6]` | #2695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2701 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #2809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2702 `Ca <- (Al<=0.6, ID<=4, Na<=0.4) [RHS<=5]` | #2774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2704 `Ca <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=5]` | #2777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2705 `Ca <- (Al<=0.5, ID<=6, Na<=0.2) [RHS<=5]` | #2775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2713, #2726, #2781, #2782 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2779, #2823 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2718 `Ca <- (Al<=0.2, K<=0.6, Si<=0) [RHS<=5]` | #2734, #2744 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2719 `Ca <- (Al<=0.6, K<=0.4, Si<=0) [RHS<=5]` | #2746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2723 `Ca <- (Mg<=0.6, Si<=0.6, Type<=1) [RHS<=5]` | #2724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2725, #2761, #2826 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2727 `Ca <- (ID<=6, K<=0.3, Si<=0.6) [RHS<=5]` | #2820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786, #2790 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2787, #2791 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2819 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #2733, #2740, #2792 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2811 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2763, #2802, #2828 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2762, #2799, #2827 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2788 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2796 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2829 `Ca <- (Al<=0.1, ID<=6, Na<=0.1) [RHS<=4]` | #2860 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2831, #2871, #2911, #2941 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #2832 `Ca <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=4]` | #2873, #2917, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #2918 `Ca <- (K<=0.6, Na<=0.1, Si<=0.2) [RHS<=4]` | #2834, #2874, #2944 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2835 `Ca <- (Al<=0, Na<=0.6, Si<=0.4) [RHS<=4]` | #2856, #2900 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2924 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2840 `Ca <- (Mg<=0.6, Si<=0.1, Type<=4) [RHS<=4]` | #2858, #2876 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2894 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2844 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2913 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.6) [RHS<=4]` | #2845, #2912, #2928 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2903 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.4, Type<=1) [RHS<=4]` | #2846, #2877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848, #2852 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2879 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2850 `Ca <- (K<=0.3, Na<=0.6, Si<=0.6, Type<=0) [RHS<=4]` | #2923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2919 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2851 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2916 `Ca <- (K<=0.2, Na<=0, Si<=0.6) [RHS<=4]` | #2853 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2864 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #2872, #2915 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2867 `Ca <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2925 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2897 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=4) [RHS<=4]` | #2870, #2926, #2936 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2901 `Ca <- (Al<=0.3, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2880 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2938 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2907 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=4]` | #2905, #2931 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2914 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #2939 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2945 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #2922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2949 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2953, #3116, #3182 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2950 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #3115 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3184 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=3]` | #2951, #3113 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3096 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #2960, #3098 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #3021, #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2964 `Ca <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=3]` | #3167 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3092 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2966 `Ca <- (ID<=3, K<=0.6, Si<=0.3) [RHS<=3]` | #3022, #3153 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2967 `Ca <- (ID<=6, K<=0.5, Si<=0.2) [RHS<=3]` | #3102, #3177 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2970 `Ca <- (Mg<=0.6, Si<=0, Type<=2) [RHS<=3]` | #2993, #3058, #3120, #3140, #3172 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3159 `Ca <- (Ba<=0, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2973, #3077, #3200 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3204 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=3]` | #2976 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2980 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #2981, #3045 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2985 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.5) [RHS<=3]` | #3069 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2991 `Ca <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.6, Si<=0.5) [RHS<=3]` | #3192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #3049, #3156 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2996 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #3070 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3138 `Ca <- (Mg<=0.6, Na<=0.2, Si<=0) [RHS<=3]` | #3001, #3149, #3175 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3002 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3003, #3074 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3004 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #3127, #3130 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3008 `Ca <- (Al<=0.1, ID<=6, K<=0.2, Na<=0.6) [RHS<=3]` | #3093, #3163, #3193 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #3194 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #3012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3104 `Ca <- (ID<=3, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=3]` | #3014, #3178 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3025 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #3018 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3063 `Ca <- (Al<=0.3, K<=0.6, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3027, #3071 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3030 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3125 `Ca <- (Al<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=3]` | #3032, #3085, #3206 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3033 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #3072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3034 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3037 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Si<=0.3) [RHS<=3]` | #3162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3040 `Ca <- (Al<=0.4, Ba<=0, ID<=3, Si<=0.5) [RHS<=3]` | #3095, #3166 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3041 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3176 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3044 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #3106, #3205 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3046, #3199 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3048 `Ca <- (Ba<=2, Mg<=0.6, Na<=0.6, Si<=0.1, Type<=4) [RHS<=3]` | #3050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3053 `Ca <- (Al<=0.6, ID<=6, Si<=0) [RHS<=3]` | #3155, #3196 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3142 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3141 `Ca <- (Al<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3067 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3075 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Type<=2) [RHS<=3]` | #3082, #3117 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3076 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=3]` | #3160, #3181 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3079 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3080 `Ca <- (ID<=6, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3081 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3165 `Ca <- (Al<=0.2, ID<=6, K<=0.3, Si<=0.6) [RHS<=3]` | #3094, #3164 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3101 `Ca <- (ID<=6, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=3]` | #3103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3105 `Ca <- (ID<=6, K<=0.6, Na<=0.5, Si<=0.3) [RHS<=3]` | #3179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3171 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3107, #3168, #3169 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3111, #3112 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3185 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.6) [RHS<=3]` | #3114, #3183 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3209 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #3128, #3211 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3139 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3220 `Ca <- (Al<=0.1, ID<=2, Na<=0.6) [RHS<=2]` | #3480, #3521, #3585 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3222, #3330 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3225 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3334, #3382 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3227 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3383, #3570, #3571 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3234, #3299, #3630 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3318 `Ca <- (Ba<=0, Fe<=0, ID<=6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237, #3354, #3448, #3617 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3545 `Ca <- (ID<=6, K<=0.6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3238, #3270, #3406, #3620, #3624 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3240, #3403, #3550, #3622 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3351 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #3242, #3450, #3483 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3246 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #3404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3445 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3257 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3350 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3258, #3509, #3576, #3608 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3458 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #3259, #3287, #3313, #3534, #3609 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3261 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=3) [RHS<=2]` | #3273, #3551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3263 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3481 `Ca <- (Al<=0.1, ID<=6, K<=0.2, Na<=0.3) [RHS<=2]` | #3271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3548 `Ca <- (ID<=6, K<=0.6, Na<=0.2, Si<=0.3) [RHS<=2]` | #3272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3455 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #3280 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3284 `Ca <- (Al<=0.6, K<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=2]` | #3488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3290 `Ca <- (Al<=0.6, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #3482, #3484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3538 `Ca <- (ID<=1, K<=0.3, Na<=0.6) [RHS<=2]` | #3295 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3305 `Ca <- (Al<=0.6, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #3300 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3586 `Ca <- (Al<=0.6, ID<=1, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3301, #3589 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3302 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #3401, #3506, #3593 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #3500 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #3304, #3323, #3544, #3594 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3306 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #3441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3315 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3405 `Ca <- (Al<=0.6, ID<=1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3321, #3368, #3449 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3600 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3325, #3427, #3575 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3326, #3530 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3329, #3375, #3564 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3337 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #3338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3518 `Ca <- (Al<=0.5, ID<=6, Si<=0) [RHS<=2]` | #3341, #3357, #3358, #3400, #3464, #3546, #3621 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #3342 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #3343, #3462, #3510, #3579, #3613 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3557 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3360 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3362 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3492 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3363 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3384, #3491, #3493 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3364 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3365 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3421 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #3366 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3370 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3430 `Ca <- (ID<=6, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3371, #3461 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3372 `Ca <- (Ba<=1, ID<=6, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #3391, #3392 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3377 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3494, #3497, #3531 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3393 `Ca <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3394 `Ca <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.3) [RHS<=2]` | #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3517 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #3395, #3402 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3407 `Ca <- (Al<=0.6, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #3543, #3623 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3437 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3432 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=2]` | #3552 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3435 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3436 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #3438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3626 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #3473 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3495 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #3532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3501 `Ca <- (ID<=6, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #3503, #3596 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3507 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3511, #3555, #3625 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3526 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #3527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3528 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3541 `Ca <- (ID<=6, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4203 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #3633, #3661, #3665, #3669, #3818, #3825, #3826, #3827, #3993, #4204 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3635 `Ca <- (Al<=0.4, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3677 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3638 `Ca <- (Al<=0.4, ID<=3, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3642 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4009 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #3645, #3733, #3969 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3646 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=1]` | #3981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3647 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3648 `Ca <- (Al<=0.5, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #3682, #3811, #3951, #3971, #3977 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #4234 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4121 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.6) [RHS<=1]` | #3662, #3742, #3831, #4196, #4212 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3815, #3959, #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3666 `Ca <- (Al<=0.6, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3684, #3814, #3821, #3958, #3980 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3667 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.1, Si<=0.3) [RHS<=1]` | #3822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4202 `Ca <- (Al<=0.6, ID<=1, K<=0.4, Si<=0.6) [RHS<=1]` | #3670, #3833, #4195 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3671, #3674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3676 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3956 `Ca <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3680, #3683, #3810, #3812, #3978 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3979 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=1]` | #3681 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3772 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #3687, #4182, #4184, #4225 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4126 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #3692, #3741, #3743, #4200, #4205, #4207, #4210 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4008 `Ca <- (Al<=0.6, ID<=1, Na<=0.4, Si<=0.6) [RHS<=1]` | #3693, #3749, #3943, #3946, #3960, #3976, #4072, #4166, #4167, #4265 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3698 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3699, #3731, #3962, #4003, #4026, #4168, #4170, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3949 `Ca <- (ID<=6, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3788 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3703 `Ca <- (Al<=0.5, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5, Type<=0) [RHS<=1]` | #3704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3705 `Ca <- (Al<=0.6, ID<=3, Mg<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #3707, #3792, #3793 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3706 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #3791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3935 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.5) [RHS<=1]` | #3719, #4038, #4241, #4268 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3722 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #3723, #3848, #4172 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3724 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3725 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #3764, #3854, #3867, #4059 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #3941 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.6, Si<=0) [RHS<=1]` | #3726, #3727, #3850, #3870, #3883, #4133, #4155, #4189, #4259, #4273 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4140 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3735, #4141 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3737 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #4075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3752 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3874, #3880 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3753 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #3899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3754 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #3876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3755 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3878, #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4156 `Ca <- (K<=0, Mg<=0.6, Na<=0.1, Si<=0.1) [RHS<=1]` | #3758, #4015 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3760 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #3890 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3761 `Ca <- (Ba<=0, K<=0.3, Mg<=0.6, Na<=0, Si<=0.6) [RHS<=1]` | #3844, #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3763 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=1]` | #4065, #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3953 `Ca <- (ID<=6, K<=0.3, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3794 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4162 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3800 `Ca <- (Al<=0.6, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4020, #4076 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3970, #4028 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3802 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #4021, #4079, #4080, #4142 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3806 `Ca <- (ID<=6, K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3807 `Ca <- (ID<=3, K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4119 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #3816, #4194, #4209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3819 `Ca <- (Al<=0.5, ID<=6, K<=0.2, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3817, #3824 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3835 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4105 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3869 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.1) [RHS<=1]` | #3836, #4175, #4178 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3842, #3884 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885, #3892 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3864 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #3847, #4062 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4041 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #3856, #3861, #3866, #4064 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3858, #4267 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061, #4274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #4057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3862 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3863 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #4063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3873 `Ca <- (Al<=0.3, Mg<=0.6, Na<=0.1, Si<=0.5, Type<=4) [RHS<=1]` | #4051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3895 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=1]` | #4108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4118 `Ca <- (ID<=1, K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #3897, #4260 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3908, #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3912 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3915 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4039 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.6) [RHS<=1]` | #3919, #4150, #4179 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #4151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4130 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3922, #4271 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3926 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #3930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3950, #3975 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4163 `Ca <- (ID<=2, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3952 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3957 `Ca <- (ID<=6, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4005 `Ca <- (Al<=0.3, ID<=6, Na<=0.1, Si<=0.1) [RHS<=1]` | #4006, #4165, #4264 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #4031, #4138 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4029 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4116 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4047 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.1) [RHS<=1]` | #4067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4173 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4069 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #4070, #4176 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4073 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4129 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #4106 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4124 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]` | #4213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4127 `Ca <- (Al<=0.6, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4128 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #4266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4131 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4132 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #4192 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4149 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #4153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4223 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #4227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4232 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4244 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #4245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4446 `Ca <- (Al<=0.6, ID<=2, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0]` | #4572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4608 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0]` | #4448, #4583, #4615 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4603 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #4449, #4575, #4577, #4618 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4610 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #4578, #4584, #4621 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4677 `Ba <- (RI<=0.6) [RHS<=3]` | #4674, #4676, #4678, #4680 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4790 `Ba <- (ID<=6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4681, #4819 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4783 `Ba <- (Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4684, #4737 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4686 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.6) [RHS<=2]` | #4709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4687 `Ba <- (Al<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #4716, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4813 `Ba <- (Al<=0.2, Na<=0) [RHS<=2]` | #4688 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4691, #4694, #4743 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4693, #4746, #4767 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4755 `Ba <- (Al<=0.2, Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4695, #4742, #4748, #4792 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4697 `Ba <- (K<=0, Mg<=0.6) [RHS<=2]` | #4741 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4717, #4736, #4758 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #4700 `Ba <- (ID<=4, Na<=0.4) [RHS<=2]` | #4701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4702 `Ba <- (Ca<=4, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4718 `Ba <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4703, #4733 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4705 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4707, #4732, #4738, #4759, #4761, #4764, #4773, #4774, #4799 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #4814 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #4710 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4807 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #4711, #4806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4779 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4714 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #4727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4722 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #4784, #4823 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4726 `Ba <- (Al<=0.6, ID<=6, Si<=0.6) [RHS<=2]` | #4765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4815 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #4728, #4751, #4775, #4795, #4798 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4740 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #4744, #4778 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4760 `Ba <- (Al<=0.1, Ca<=4, K<=0.1) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4766 `Ba <- (Al<=0.1, Mg<=0.6, Type<=1) [RHS<=2]` | #4772 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4776 `Ba <- (Al<=0.3, Ca<=4, K<=0.1, Type<=2) [RHS<=2]` | #4777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4781 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4785 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #4786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4793 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4803 `Ba <- (Ca<=4, Na<=0, Si<=0.6) [RHS<=2]` | #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4971 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4852, #4853, #4861, #4924, #4945, #4953, #4964, #5035, #5039 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4833, #4842 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4837, #4881, #5002, #5029 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5052 `Ba <- (Al<=0, ID<=6) [RHS<=1]` | #4838, #4845, #4848, #4858, #4859, #4876, #4909, #4935, #4943, #4961, #4975, #5003, #5005, #5014, #5025, #5044, #5049 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #4839 `Ba <- (Al<=0.6, Na<=0.1, Si<=0.4) [RHS<=1]` | #5051 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4844 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #5024, #5072 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4846 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #5015, #5021, #5045, #5048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4888, #5019, #5046, #5087 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4879 `Ba <- (Al<=0.6, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4878, #4914, #4923 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855, #4980 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4948, #5055 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4857 `Ba <- (Al<=0.6, K<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4947 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4860 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #4862, #4934, #4966, #5028, #5036, #5040, #5041, #5060, #5061 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4863, #4970 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4977 `Ba <- (Ca<=2, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #4864, #4922, #4979, #4981 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865, #4969, #4996, #4998 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899, #4906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4871 `Ba <- (Ca<=0, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4896, #4915, #4917, #4944, #4950, #4951, #4952, #4962, #5006, #5037, #5059 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #4875 `Ba <- (Al<=0.6, Na<=0, Type<=0) [RHS<=1]` | #4949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #4990, #5073, #5088 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #5056 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #4884 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4886 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #4994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4887, #4957 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4889 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.6, Si<=0.1, Type<=1) [RHS<=1]` | #5032, #5089 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4974 `Ba <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=1]` | #4892, #4972 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4963 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4894 `Ba <- (Ca<=2, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4983 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4897 `Ba <- (Ca<=1, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=1]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978, #5018, #5080 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5017, #5031 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4903 `Ba <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=1]` | #5065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4905 `Ba <- (ID<=6, K<=0.1, Mg<=0.6) [RHS<=1]` | #4926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4918 `Ba <- (Al<=0.6, ID<=2, Mg<=0.6, Na<=0.6) [RHS<=1]` | #5079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4942 `Ba <- (Al<=0.6, ID<=4, Na<=0.4, Type<=0) [RHS<=1]` | #4919, #4920, #4921, #5074, #5075, #5076, #5077 | sbilanciata × 7 |
| RHS=Ba, soglia 1 | #4927 `Ba <- (Ca<=4, ID<=6, K<=0) [RHS<=1]` | #5064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4928 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #5038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4986 `Ba <- (Ca<=0, ID<=5, Si<=0.6) [RHS<=1]` | #4936 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5084 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #4940, #5083 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5063 `Ba <- (Al<=0.1, ID<=6, K<=0.2) [RHS<=1]` | #4941, #5027, #5078 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #4946, #5009 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4956 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4958 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #4960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #5033 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967, #4968, #5011 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #5004 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5012 `Ba <- (Al<=0.4, Mg<=0.6, Si<=0.5, Type<=0) [RHS<=1]` | #4997, #4999, #5013 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5008 `Ba <- (Al<=0.3, Ca<=4, K<=0.1, Type<=0) [RHS<=1]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5023 `Ba <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #5070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5090 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #5124, #5213, #5249 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5091 `Ba <- (Al<=0, ID<=6, Na<=0.5) [RHS<=0]` | #5107, #5127, #5130, #5149, #5150, #5173, #5198, #5199, #5219, #5240, #5242, #5244, #5245, #5266, #5267, #5268 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #5252 `Ba <- (Al<=0.3, ID<=6, Na<=0.3, Si<=0.1) [RHS<=0]` | #5094, #5135, #5137, #5146, #5167, #5168, #5169, #5207, #5209, #5248, #5259 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5104 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #5110, #5129, #5184, #5185, #5228 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #5258 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #5105, #5144, #5145, #5215 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #5106 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #5158 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5108 `Ba <- (Al<=0.1, K<=0.3, Na<=0.6, Si<=0.1) [RHS<=0]` | #5200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5138 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #5212 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5218 `Ba <- (Al<=0.3, ID<=2, K<=0.6, Si<=0.1) [RHS<=0]` | #5147, #5208, #5271 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5151 `Ba <- (Al<=0.3, K<=0.6, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #5234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5177, #5256, #5262 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5204 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.6, Na<=0) [RHS<=0]` | #5206, #5227, #5246, #5247 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #5261 `Ba <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5281 `Fe <- (RI<=0.6) [RHS<=1]` | #5278, #5280, #5282, #5284 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5288 `Fe <- (Al<=0.6, ID<=5, Na<=0.3) [RHS<=0]` | #5359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5290 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #5344, #5362, #5388, #5424 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5291 `Fe <- (Al<=0.6, Na<=0.4, Si<=0.4) [RHS<=0]` | #5292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5293 `Fe <- (Al<=0.4, Na<=0.6, Si<=0.4) [RHS<=0]` | #5337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5295 `Fe <- (ID<=3, Si<=0) [RHS<=0]` | #5335 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5307 `Fe <- (Al<=0.2, Ca<=1, Na<=0.6) [RHS<=0]` | #5296, #5312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5297 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #5350, #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #5314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #5299, #5330 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5367, #5435 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5395 `Fe <- (Ca<=2, Si<=0.1, Type<=1) [RHS<=0]` | #5302, #5317, #5332, #5338 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5396 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #5303, #5316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5304, #5360, #5376, #5377, #5383 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5308 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #5327, #5345 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5313, #5336, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #5331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5321 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #5320, #5430, #5432 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5423 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #5322, #5405 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5343, #5369, #5425 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5328 `Fe <- (Al<=0.2, Ca<=0, Si<=0.6) [RHS<=0]` | #5413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5374, #5378 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5348 `Fe <- (Ca<=1, ID<=6, Mg<=0.5) [RHS<=0]` | #5341, #5392 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5346 `Fe <- (ID<=6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5349 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #5381, #5420 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5351 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #5406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5352 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5353, #5422 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5358 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5364 `Fe <- (Al<=0.5, Ca<=1, K<=0.6, Si<=0.4) [RHS<=0]` | #5368, #5385 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5365 `Fe <- (Al<=0.5, ID<=6, Si<=0.6, Type<=0) [RHS<=0]` | #5407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5371, #5386 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5382, #5390, #5391, #5404 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5375 `Fe <- (Ca<=2, ID<=4, K<=0.6) [RHS<=0]` | #5379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5445 `Type <- (RI<=0.6) [RHS<=6]` | #5442, #5444, #5446, #5447 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #5449 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5451, #5457, #5459 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #5458 `Type <- (Ca<=2, Na<=0, Si<=0.3) [RHS<=5]` | #5461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5469 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #5465, #5466, #5468, #5472, #5474, #5475, #5476, #5478, #5480 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 3 | #5481 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #5483, #5485, #5486 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5545 `Type <- (Al<=0, Mg<=0.6, Si<=0) [RHS<=2]` | #5487, #5496, #5503, #5511, #5512 | condizione ridondante × 5 |
| RHS=Type, soglia 2 | #5488 `Type <- (Al<=0.6, Mg<=0, Na<=0) [RHS<=2]` | #5518 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5510 `Type <- (Ca<=1, Mg<=0, Na<=0) [RHS<=2]` | #5489, #5490, #5491, #5493, #5495, #5497, #5499, #5506, #5513, #5514, #5519, #5521, #5522, #5523, #5524, #5525, #5526, #5529, #5531, #5532, #5533, #5541, #5543, #5548, #5549, #5550, #5552 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #5515 `Type <- (Al<=0, K<=0.5, Mg<=0.5, Si<=0.1) [RHS<=2]` | #5492, #5517, #5530, #5537 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5500 `Type <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=2]` | #5494, #5505, #5539, #5540 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5546 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #5502, #5547 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5508 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #5534 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5516 `Type <- (Al<=0, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=2]` | #5535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5558 `Type <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5553, #5565, #5591 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5559 `Type <- (ID<=6, K<=0.6, Na<=0.5) [RHS<=1]` | #5555, #5566, #5592, #5596 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #5556 `Type <- (Al<=0.6, Ca<=1, ID<=3) [RHS<=1]` | #5568, #5571, #5585 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #5586 `Type <- (Al<=0.6, ID<=6, Si<=0.4) [RHS<=1]` | #5560, #5570, #5594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5577 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #5561, #5581 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5573 `Type <- (Ca<=2, ID<=1) [RHS<=1]` | #5562, #5579 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5598 `Type <- (K<=0, Mg<=0, Na<=0, Si<=0.3) [RHS<=1]` | #5564 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5590 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #5580 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5616 `Type <- (ID<=1, K<=0.6, Na<=0.6) [RHS<=0]` | #5599, #5603, #5633, #5681, #5747 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #5748 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #5600, #5604, #5617 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5751 `Type <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=0]` | #5602, #5621, #5634 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5710 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #5605, #5667, #5668, #5669, #5682, #5684, #5698, #5704, #5706, #5737 | condizione ridondante × 10 |
| RHS=Type, soglia 0 | #5606 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #5619, #5630, #5653, #5749, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #5620 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #5607, #5670, #5679, #5750 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5615 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #5608, #5609, #5622, #5631, #5635, #5641, #5656, #5661, #5675, #5683, #5688, #5689, #5696, #5699, #5700, #5701, #5705, #5713, #5714, #5727, #5746 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5618 `Type <- (ID<=2, K<=0, Na<=0.6) [RHS<=0]` | #5610, #5624, #5643, #5647, #5648, #5649, #5660, #5663, #5691, #5692, #5708, #5711, #5722, #5723, #5726, #5733, #5734, #5735, #5739 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5611, #5702 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5674 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #5612 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5677 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #5613, #5690 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5623, #5697, #5703, #5721, #5732 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #5627 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5636, #5650, #5758 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5651, #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5629 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.6) [RHS<=0]` | #5642, #5652 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5678 `Type <- (ID<=3, Na<=0.2, Si<=0.6) [RHS<=0]` | #5638 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5639 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #5664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5654 `Type <- (ID<=6, K<=0, Mg<=0, Na<=0.6) [RHS<=0]` | #5725, #5740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5680 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #5657, #5662 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5736 `Type <- (Al<=0.6, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #5659, #5741, #5742 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5665 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5738 `Type <- (Al<=0.2, ID<=6, K<=0, Mg<=0.2) [RHS<=0]` | #5712 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5757 `Type <- (Al<=0.3, ID<=5, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5752, #5755 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #5754 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.6) [RHS<=0]` | #5761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5440 | `Type <- (Al<=0.6) [RHS<=6]` | 1893 |
| 5445 | `Type <- (RI<=0.6) [RHS<=6]` | 2800 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 70.42%; il minimo è 70.42%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 4424 regole riduce il termine quadratico di circa **1.7 volte** ((5763/4424)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3210 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_2/soglia_6/rfd_potate_glass_64_2_soglia_6.csv`
