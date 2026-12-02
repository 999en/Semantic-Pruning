# Potatura semantica delle RFD — glass_43_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_43_5.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3357 |
| RFD rimosse | 2406 |
| Riduzione | 41.7% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3357 |
| Cluster con più di una RFD | 581 |
| Cluster da una sola RFD | 2776 |
| RFD con donor set vuoto (non fuse) | 2445 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.95x |

## Lettura del risultato

La riduzione è 41.7% (2406 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 581 cluster fusi la copertura reciproca minima è 0.7018, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4866 | `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4, Type<=2) [RHS<=1]` | 4 | 112 | 0.3102 | 0.1250 | sbilanciata (somma distanze 0.3102 contro 0.2583) |
| 4867 | `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | 4 | 100 | 0.2583 | 0.0000 | **rappresentante** |
| 4899 | `Ba <- (Ca<=1, K<=0.6, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | 5 | 96 | 0.2630 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4899 ha 5 attributi LHS contro 4 di #4867, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 12 regole; rappresentante scelta: #3364 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3364 | `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | 4 | 4 | 0.7500 | 0.0000 | **rappresentante** |
| 3387 | `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | 4 | 3 | 2.2500 | 0.2500 | sbilanciata (somma distanze 2.2500 contro 0.7500) |
| 3389 | `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | 4 | 3 | 2.2500 | 0.2500 | sbilanciata (somma distanze 2.2500 contro 0.7500) |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #3364 ha la somma di distanze minima (0.7500). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #3387 (2.2500). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #31 `Na <- (ID<=6, K<=0, Si<=0) [RHS<=0.6]` | #11, #25, #29, #37 | condizione ridondante × 4 |
| RHS=Na, soglia 0.6 | #14 `Na <- (Al<=0.6, ID<=4, K<=0, Mg<=0.6, Si<=0.1) [RHS<=0.6]` | #15 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #44 `Na <- (Al<=0.1, ID<=6, K<=0.1, Mg<=0.1, Si<=0) [RHS<=0.5]` | #45, #50 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #113 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #139, #142, #153, #173 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #170 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #117, #132, #164, #168 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #191 `Mg <- (ID<=1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #118, #198 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #119, #129, #135, #199 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #186 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #122, #152, #197 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #176, #184 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #131 `Mg <- (Ca<=2, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #185 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #159, #175, #196 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #220 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #227 `Mg <- (Fe<=0, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #229 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.4]` | #241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #230 `Mg <- (Al<=0.6, ID<=2, K<=0, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #295, #298 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #267 `Mg <- (ID<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #285 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #269 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #276, #316 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #317 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #291 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #320 `Mg <- (Al<=0.3, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #299 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #305 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #302, #323 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #384 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #326, #327, #352 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #387 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #338 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #350 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #376 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #374 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #358, #359, #393 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #422 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #401 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #564 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #471, #475, #478, #531, #542, #627, #656, #657, #658, #667, #668, #713, #715 | condizione ridondante × 13 |
| RHS=Al, soglia 0.6 | #533 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #472, #477, #502, #545, #546, #592, #607, #621, #626, #663 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #558 `Al <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.6]` | #473, #567 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #559 `Al <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.6]` | #474, #568 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #485 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #479, #499, #526, #543, #575, #609, #647, #701 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #494, #495, #500, #501, #507, #522, #523, #590, #608, #613, #654, #674, #688 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #699 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #503, #532, #544, #547, #550, #606, #623, #669, #687, #712, #714 | condizione ridondante × 11 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #653, #673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #509, #548, #549, #579, #610, #615, #676, #685, #693, #700 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #574, #622, #660, #681, #686 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #555 `Al <- (Ba<=0, Ca<=1, ID<=5, K<=0.3, Na<=0.1) [RHS<=0.6]` | #576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #560 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #625, #677, #678, #694 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #601, #612, #698 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #691 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #624 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #767 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #719, #869, #888, #894 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #743, #744, #774, #880 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #819 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #742, #752, #779, #853, #863, #878, #898 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #745 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #756, #885 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #778 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #748, #786, #789, #821, #830, #839, #840, #850, #851, #884, #895, #897, #903, #913, #914 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #759 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #812, #862, #867, #877 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #834 `Al <- (ID<=1, K<=0, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #783, #790, #818, #846, #855, #870, #912 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #838 `Al <- (ID<=6, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.5]` | #845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #882 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #849 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #876 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=0.5]` | #854, #911 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #915 `Al <- (ID<=1, K<=0, Mg<=0.1, Si<=0.2, Type<=0) [RHS<=0.4]` | #921, #964, #965, #973, #996 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #925 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #918, #934, #940, #942 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #945 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #962, #975, #1004, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #970 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #967, #1014, #1015, #1027, #1028 | condizione ridondante × 5 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #1038 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #1062, #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #1044 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1065, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1168 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1175, #1181, #1204, #1205, #1208 | condizione ridondante × 5 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1237, #1238, #1247, #1252, #1269 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1807 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.6) [RHS<=0.6]` | #1366, #1584, #1657, #1805, #1812 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1367 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #1540, #1644, #1651, #1885 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1462, #1494, #1501 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1405 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #1371, #1427, #1506, #1555 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1539 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1373, #1374, #1378, #1527, #1528, #1531, #1532, #1537, #1538, #1693, #1696, #1698, #1745, #1769 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1375, #1615, #1648, #1654, #1694, #1695, #1890, #1891 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #1543 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1376, #1379, #1530, #1617, #1619, #1642, #1643, #1650, #1699, #1771 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1504 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #1377, #1432, #1495, #1529, #1641, #1645 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1710 `K <- (Ca<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=0.6]` | #1380, #1480, #1716 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426, #1509, #1553, #1814, #1900 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1382, #1393, #1429, #1431, #1518, #1597, #1629, #1708, #1768, #1775, #1879 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1383 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #1819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1384, #1420, #1421, #1736, #1820 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1386, #1778, #1789, #1811, #1836 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1387, #1558, #1806 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1388 `K <- (Ba<=0, ID<=3, Mg<=0.6, Si<=0.3) [RHS<=0.6]` | #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1897 `K <- (Ca<=1, ID<=2, Na<=0.6) [RHS<=0.6]` | #1390, #1463, #1740 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1394 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1395, #1436, #1682, #1776, #1785 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1396, #1430, #1441, #1445, #1511, #1515, #1569, #1591, #1624, #1707, #1758, #1787, #1864, #1874, #1876 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1872, #1881 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1439, #1444, #1473, #1477, #1486, #1510, #1521, #1522, #1572, #1594, #1659, #1756, #1760, #1762, #1765, #1767, #1799, #1803, #1821, #1822, #1839, #1843, #1845, #1852, #1875, #1877 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1508, #1549, #1551, #1721, #1724, #1774, #1868 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1401 `K <- (Al<=0, Ba<=0, Mg<=0.6, Type<=3) [RHS<=0.6]` | #1717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1586 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #1402 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1738 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #1403, #1719, #1729 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1749 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #1406, #1409, #1416, #1417, #1459, #1460, #1461, #1505, #1561, #1605, #1664, #1742, #1743, #1752, #1790, #1800, #1808, #1809, #1810, #1826, #1827, #1834, #1898 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1408, #1435, #1458, #1499 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1410 `K <- (Ca<=1, ID<=3, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1546, #1658 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1411 `K <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1412, #1491, #1492, #1493, #1666, #1687, #1689, #1801, #1802, #1825, #1831 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #1413 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #1514, #1606, #1683, #1722 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1483 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #1414, #1478, #1602, #1634, #1635, #1637, #1638, #1686, #1715, #1732, #1804, #1842, #1844, #1880, #1883 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1678 `K <- (Al<=0, Ca<=2, Na<=0.4, Type<=4) [RHS<=0.6]` | #1419, #1791 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1867 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1422, #1425, #1507, #1533, #1853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1424 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1464 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #1428, #1451, #1596, #1601, #1680, #1692, #1701, #1703, #1704, #1757, #1784, #1846, #1850 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #1442 `K <- (Ca<=1, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1761 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1443, #1471, #1479, #1577, #1580, #1581, #1582, #1583, #1589, #1603, #1636, #1670, #1673, #1674, #1780, #1781, #1782, #1783, #1792, #1794, #1859, #1861, #1862, #1865 | condizione ridondante × 21; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1446, #1668, #1671, #1856, #1858 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1662 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1447, #1450, #1455, #1712 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1448, #1630, #1631, #1675, #1863 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456, #1457, #1503, #1607, #1609, #1684, #1685, #1730, #1731 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1472, #1484, #1534, #1797 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1474 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.6]` | #1470, #1564, #1793 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1786 `K <- (Al<=0.3, Ba<=2, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1475, #1516, #1677, #1866 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1848 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1476, #1548, #1554, #1576, #1578, #1579, #1590, #1592, #1593, #1640, #1676, #1796, #1798, #1901 | condizione ridondante × 14 |
| RHS=K, soglia 0.6 | #1482 `K <- (Al<=0.6, Mg<=0.1, Si<=0) [RHS<=0.6]` | #1627, #1713, #1882 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1571 `K <- (Al<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1600 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588, #1726 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1488, #1575, #1595, #1639, #1779, #1795 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1748 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #1489, #1665, #1744, #1833, #1835 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1497 `K <- (Al<=0.6, ID<=3, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1700 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #1498, #1613, #1739 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1871 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1512, #1536, #1587, #1854 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1513 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1520, #1550, #1869 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1652 `K <- (Al<=0.6, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1525, #1556, #1646, #1889 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1610, #1647, #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1544 `K <- (Ca<=1, ID<=5, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1618, #1620, #1622, #1772 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1616, #1621, #1697, #1770 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1562, #1669, #1706, #1855 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1817 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1565, #1667, #1705 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1567, #1599 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1570 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #1873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1574 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #1828 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1611 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1887 `K <- (Ba<=0, ID<=4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1623 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1653 `K <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1741, #1893 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1727 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #1656, #1894 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1660 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #1714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1661 `K <- (Ca<=0, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1709 `K <- (Ca<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1681 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1691 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1688, #1690, #1746 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1711 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1718 `K <- (Al<=0.3, Ca<=0, Mg<=0.4, Type<=3) [RHS<=0.6]` | #1815, #1818 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1788 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1723, #1725 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1747 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #1824, #1829, #1832 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1764 `K <- (Al<=0, Ca<=1, Si<=0.6, Type<=3) [RHS<=0.6]` | #1755 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1904 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #1952, #1971, #2005, #2008 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1944 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.5]` | #1907, #1928, #1929, #1955, #1956, #1977, #1983, #2040, #2054 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #1908 `K <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #1927, #1978, #1989, #2021 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #1941 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #1909, #1968, #1981, #2039, #2049 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #1910 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #1953, #1957, #2000 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1916 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #1911, #1912, #1922, #1923, #1924, #1935, #1936, #1950, #1958, #1961, #1984, #1999, #2004, #2010, #2012, #2017, #2019, #2025, #2026, #2034, #2035 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #1917 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1918 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.1) [RHS<=0.5]` | #1970, #1973, #1975 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1926, #1972 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1966 `K <- (Ca<=0, ID<=1, Mg<=0) [RHS<=0.5]` | #1920, #1967, #1980, #1997, #2007, #2013, #2014, #2015, #2052 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #2050 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #1930 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1931 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1933 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #1948, #1951, #2009, #2027, #2033 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #1934 `K <- (Ca<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #1938, #1945, #1954 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #2031 `K <- (Ba<=1, ID<=3, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #1939, #2048 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1940 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #2029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1996 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1992, #2020, #2032, #2043 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2063 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2060, #2133, #2138, #2147, #2155, #2173 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2101 `K <- (Ca<=1, Mg<=0, Na<=0, Si<=0.6) [RHS<=0.4]` | #2061, #2075, #2102, #2104, #2105, #2107, #2108, #2124, #2125, #2128, #2149, #2158, #2159, #2160, #2164, #2172, #2175, #2176, #2179, #2181 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 6 |
| RHS=K, soglia 0.4 | #2093 `K <- (Ca<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=0.4]` | #2062, #2087, #2151 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #2072 `K <- (Ca<=0, ID<=6, Mg<=0, Na<=0.4) [RHS<=0.4]` | #2065, #2068, #2073, #2090, #2094, #2095, #2097, #2098, #2099, #2113, #2116, #2118, #2166, #2185 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.4 | #2196 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2066, #2190 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2070 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2127, #2150 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2089 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.6, Si<=0.2) [RHS<=0.4]` | #2129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2121 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2192 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #2131, #2145, #2170, #2189 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #2139 `K <- (Al<=0.1, Mg<=0, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.4]` | #2146, #2156 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2220, #2221, #2244, #2283, #2284, #2290, #2293, #2294, #2299 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2208 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.3]` | #2224, #2226, #2231, #2233, #2268, #2276 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #2230 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #2264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2235 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #2239, #2255 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2236 `K <- (Al<=0, Ba<=0, ID<=4, Si<=0.2) [RHS<=0.3]` | #2265, #2289, #2302 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2311, #2331, #2442, #2445, #2449, #2459 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2323 `K <- (Ca<=1, ID<=6, Mg<=0, Na<=0.1) [RHS<=0.2]` | #2316, #2332, #2447 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #2318 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0) [RHS<=0.2]` | #2345, #2350, #2351, #2352, #2355, #2357, #2358, #2359, #2374, #2379, #2380, #2382, #2385, #2393, #2402, #2404, #2405, #2406, #2408, #2409, #2410, #2411, #2414, #2419, #2420, #2422, #2427, #2433, #2435, #2436, #2437, #2438, #2439 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.2 | #2428 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #2373, #2375 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2633 `Ca <- (ID<=4, Si<=0.4) [RHS<=6]` | #2666 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2697 `Ca <- (Al<=0.1, Na<=0.4) [RHS<=6]` | #2634, #2681 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2668, #2686, #2699 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #2636 `Ca <- (Mg<=0.6, Na<=0.3) [RHS<=6]` | #2677 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2650 `Ca <- (Al<=0.2, Ba<=0, Si<=0.6) [RHS<=6]` | #2638, #2657 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2640 `Ca <- (Al<=0.6, K<=0.3, Si<=0.2) [RHS<=6]` | #2641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2648 `Ca <- (Ba<=0, K<=0, Si<=0.6) [RHS<=6]` | #2660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2652 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.2) [RHS<=6]` | #2687 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2658, #2690 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2700 `Ca <- (Na<=0.6, Si<=0.6, Type<=1) [RHS<=6]` | #2670, #2678 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2672 `Ca <- (K<=0.6, Mg<=0.6, Type<=3) [RHS<=6]` | #2675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2684 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.6) [RHS<=6]` | #2676, #2696 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2683 `Ca <- (Al<=0.6, Ba<=1, K<=0.3, Si<=0.6) [RHS<=6]` | #2692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2685 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.6) [RHS<=6]` | #2695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2701 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #2709, #2741, #2809 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #2702 `Ca <- (Al<=0.6, ID<=4, Na<=0.4) [RHS<=5]` | #2774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2807 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #2703 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2804 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #2704 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2710 `Ca <- (Al<=0.1, Na<=0.3, Si<=0.6) [RHS<=5]` | #2742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2711 `Ca <- (ID<=3, Si<=0.3) [RHS<=5]` | #2764 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2713, #2726, #2781, #2782 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2755, #2779, #2788, #2823 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2718 `Ca <- (Al<=0.2, K<=0.6, Si<=0) [RHS<=5]` | #2719, #2721, #2734, #2744 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #2722 `Ca <- (Al<=0.3, K<=0, Si<=0.6) [RHS<=5]` | #2773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2724 `Ca <- (Mg<=0.6, Si<=0.5, Type<=2) [RHS<=5]` | #2723, #2768, #2796 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2725 `Ca <- (Mg<=0.6, Si<=0.2, Type<=4) [RHS<=5]` | #2826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2728 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #2746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2730, #2732, #2785, #2787 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2736 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #2737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2808 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #2738, #2815 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2739 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2743 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #2771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2776, #2811, #2812 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2763, #2802 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2753 `Ca <- (Na<=0, Si<=0.6) [RHS<=5]` | #2756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2762, #2799, #2827 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2757 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #2794 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2761 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #2798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2765 `Ca <- (Al<=0.4, ID<=6, Si<=0.5) [RHS<=5]` | #2766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2803 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6) [RHS<=5]` | #2767, #2784 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2789 `Ca <- (Al<=0.5, Na<=0.4, Si<=0.6, Type<=1) [RHS<=5]` | #2791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2828 `Ca <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=5]` | #2790 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2810 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #2816 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2814 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2820 `Ca <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2829 `Ca <- (Al<=0.1, ID<=6, Na<=0.1) [RHS<=4]` | #2890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2831, #2862, #2863, #2871, #2911, #2932, #2941 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #2833 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #2899 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2834 `Ca <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=4]` | #2874, #2918, #2944 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2836 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2841, #2866 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2837 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.2) [RHS<=4]` | #2843 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2845, #2870, #2897, #2912, #2913, #2924, #2926, #2928, #2936, #2937 | condizione ridondante × 10 |
| RHS=Ca, soglia 4 | #2858 `Ca <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=4]` | #2840, #2876, #2910 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2894, #2906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2844, #2853 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2846 `Ca <- (Al<=0.1, K<=0.2, Na<=0.6, Si<=0.4) [RHS<=4]` | #2884, #2885, #2940 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #2847 `Ca <- (Al<=0.2, K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2857, #2883 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848, #2920 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2878, #2879, #2880 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #2851 `Ca <- (K<=0.5, Na<=0.3, Si<=0.4, Type<=2) [RHS<=4]` | #2902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2909 `Ca <- (Al<=0.1, K<=0, Na<=0.4) [RHS<=4]` | #2852 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2903 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.4, Type<=1) [RHS<=4]` | #2855, #2877 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2900 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #2856, #2914 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2860 `Ca <- (Al<=0.1, K<=0.3, Na<=0.1, Type<=0) [RHS<=4]` | #2898, #2904, #2938 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2872 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2873 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #2916, #2917, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #2931 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2881, #2905, #2907, #2925 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #2887 `Ca <- (ID<=6, K<=0.1, Na<=0.6) [RHS<=4]` | #2889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2893 `Ca <- (Mg<=0.6, Na<=0.3, Type<=0) [RHS<=4]` | #2923 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2945 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #2922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2948 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.6, Na<=0.3) [RHS<=3]` | #2950, #2952, #3115 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #2951, #2953, #2973, #3077, #3113, #3116, #3159, #3184 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2954 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #3014, #3153 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #3197 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2957 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #2967, #3021 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2962 `Ca <- (ID<=1, K<=0.4, Si<=0.6) [RHS<=3]` | #2963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2964 `Ca <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=3]` | #2965, #2966, #3022, #3037, #3040, #3162, #3166, #3167 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #2970 `Ca <- (Mg<=0.6, Si<=0, Type<=2) [RHS<=3]` | #2993, #3058, #3061, #3120, #3138, #3140, #3149, #3155, #3172, #3174, #3175, #3210 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #2971 `Ca <- (Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3141, #3150 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2997 `Ca <- (K<=0.6, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #2974, #3028, #3200 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3110 `Ca <- (K<=0.4, Mg<=0.2, Si<=0.6, Type<=3) [RHS<=3]` | #2975, #3084, #3161, #3203 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3204 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=3]` | #2976 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3107 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #2977, #3044, #3046, #3047, #3083, #3106, #3168, #3169, #3171, #3199, #3205 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #2982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #2978, #2979, #2981, #2983, #3045, #3143, #3170, #3198 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3126 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #2980, #3066, #3129, #3144 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2984 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #2985, #2986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #2987 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #3191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3039 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Si<=0.5) [RHS<=3]` | #2991, #3101, #3103, #3164, #3165 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2992 `Ca <- (K<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #2999, #3065, #3067 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3154 `Ca <- (Ba<=0, K<=0.4, Mg<=0.6, Si<=0.1) [RHS<=3]` | #2995, #3048, #3049, #3050, #3071, #3156 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #2998, #3034, #3060, #3073, #3121, #3142 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3003 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #3002, #3074, #3131 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3004, #3127, #3130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3005 `Ca <- (Al<=0.6, ID<=6, K<=0.1, Na<=0.6) [RHS<=3]` | #3008, #3009 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3038 `Ca <- (Al<=0.1, Ba<=0, ID<=6, Si<=0.6) [RHS<=3]` | #3006, #3104, #3105, #3163, #3178, #3179 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #3090 `Ca <- (ID<=6, K<=0.2, Na<=0.1) [RHS<=3]` | #3007, #3035 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3152 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #3011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3195 `Ca <- (ID<=6, Na<=0.3, Si<=0.5) [RHS<=3]` | #3012, #3013, #3194 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3016 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Type<=2) [RHS<=3]` | #3069, #3109 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3025 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #3018, #3032, #3062, #3085, #3135 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3019 `Ca <- (Al<=0.1, K<=0.1, Na<=0.6, Type<=0) [RHS<=3]` | #3190, #3208 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3027 `Ca <- (Al<=0.3, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3030 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3029, #3064 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3122 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #3031 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3033 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #3072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3042 `Ca <- (K<=0.6, Mg<=0.6, Na<=0) [RHS<=3]` | #3100, #3209, #3211 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #3043 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.1) [RHS<=3]` | #3096, #3098 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3051 `Ca <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=3]` | #3052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3054 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #3056, #3093, #3095, #3193 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3183 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3075, #3076, #3078, #3082, #3111, #3112, #3114, #3117, #3180, #3181, #3185 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #3080 `Ca <- (ID<=6, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3081 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3094 `Ca <- (Al<=0.2, ID<=6, Si<=0.5, Type<=0) [RHS<=3]` | #3092, #3192 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3102 `Ca <- (ID<=6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=3]` | #3177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3176 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.1, Si<=0.6) [RHS<=3]` | #3118, #3148, #3151, #3157 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #3119 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #3123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3139 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3132, #3173 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3188 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #3189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3206 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.6, Type<=3) [RHS<=3]` | #3207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3231, #3232, #3233, #3247, #3248, #3253, #3255, #3262, #3292, #3307, #3369, #3426, #3467, #3482, #3502, #3536, #3559, #3599 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3218 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #3228, #3234, #3271, #3299, #3370, #3371, #3402, #3480, #3481, #3501, #3503, #3506, #3549, #3593, #3596, #3597, #3598, #3630 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #3521 `Ca <- (Al<=0.1, ID<=3, Si<=0.6) [RHS<=2]` | #3220, #3302, #3401, #3583, #3584, #3585 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3221 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #3439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3222, #3330, #3495, #3532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3420 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3223, #3446, #3567 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3365 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3224, #3329, #3375, #3376, #3378, #3564 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3225, #3334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3227, #3312, #3360, #3383, #3570, #3571, #3610 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3235, #3366, #3466, #3487, #3499, #3529 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #3256 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #3236, #3259, #3267, #3277, #3313, #3336, #3339, #3342, #3343, #3356, #3358, #3413, #3424, #3462, #3463, #3510, #3534, #3540, #3579, #3587, #3601, #3609, #3613, #3615 | condizione ridondante × 24 |
| RHS=Ca, soglia 2 | #3395 `Ca <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237, #3238, #3269, #3270, #3318, #3323, #3354, #3372, #3391, #3392, #3397, #3406, #3407, #3543, #3544, #3545, #3620, #3623, #3624 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3240, #3403, #3550, #3622 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3241 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.3) [RHS<=2]` | #3321, #3368 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3245 `Ca <- (Al<=0, K<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #3258, #3350, #3388, #3444, #3451, #3509, #3561, #3576, #3608 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3537 `Ca <- (ID<=6, K<=0.1, Na<=0.1) [RHS<=2]` | #3246, #3272, #3394, #3404, #3476, #3548, #3619 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #3348 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #3257, #3435, #3443, #3445, #3553 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3384 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3261, #3273, #3363, #3409, #3437, #3491, #3493, #3551 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3525 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #3263, #3322 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274, #3438, #3556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3325 `Ca <- (K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3265, #3427, #3575, #3600 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3306, #3410, #3415, #3441 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3455 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #3280, #3290, #3484, #3628 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3386 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #3283, #3285, #3286 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3364 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3288, #3289, #3293, #3373, #3387, #3389, #3459, #3460, #3470, #3472, #3474 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #3520 `Ca <- (Al<=0.6, ID<=1, Si<=0.4) [RHS<=2]` | #3295, #3405, #3522, #3586 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3298 `Ca <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.6) [RHS<=2]` | #3560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3500 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #3300, #3448, #3594, #3617 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3301 `Ca <- (ID<=1, K<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3449, #3589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3304, #3305 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3562 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3309, #3528 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3310, #3569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3311, #3314, #3315, #3565, #3612 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3542 `Ca <- (ID<=2, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=2]` | #3319, #3353 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3527 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #3326, #3524, #3530 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328, #3377, #3381, #3494, #3497, #3531 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331, #3361, #3492, #3558 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3333 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.6, Type<=4) [RHS<=2]` | #3431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3340 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #3344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3471, #3557, #3627 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3393 `Ca <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3436 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #3554 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3625 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3473, #3507, #3511, #3555, #3626 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3477 `Ca <- (Al<=0.4, ID<=6, K<=0.1, Na<=0.6) [RHS<=2]` | #3541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3508, #3607, #3629 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3523 `Ca <- (K<=0.6, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #3526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3578 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=2]` | #3580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3590 `Ca <- (Ba<=1, ID<=6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3928 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #3633, #3642, #3643, #3645, #3665, #3691, #3706, #3730, #3733, #3743, #3786, #3791, #3825, #3826, #3955, #3959, #3968, #3969, #3973, #3993, #3997, #3998, #3999, #4005, #4007, #4009, #4200, #4203, #4204 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3635, #3636, #3637, #3638, #3639, #3640, #3644, #3647, #3648, #3661, #3662, #3669, #3676, #3677, #3679, #3680, #3681, #3682, #3683, #3684, #3700, #3703, #3704, #3705, #3707, #3735, #3737, #3738, #3742, #3748, #3788, #3789, #3792, #3793, #3794, #3798, #3802, #3810, #3811, #3812, #3813, #3814, #3818, #3827, #3831, #3949, #3951, #3953, #3954, #3956, #3957, #3958, #3964, #3970, #3971, #3974, #3977, #3978, #3979, #3980, #4000, #4079, #4081, #4116, #4121, #4138, #4142, #4162, #4196, #4205, #4210, #4212 | condizione ridondante × 64; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3641, #3692, #3741, #3790, #3967, #4126, #4207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3699 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #3646, #3732, #3734, #3736, #3801, #3950, #3962, #3975, #3981, #4011, #4025, #4026, #4028 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #4159 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #3649, #3656, #3659, #3660, #3668, #3672, #3673, #3675, #3687, #3688, #3689, #3695, #3714, #3715, #3716, #3717, #3739, #3740, #3750, #3751, #3759, #3760, #3762, #3763, #3764, #3766, #3772, #3773, #3774, #3776, #3781, #3782, #3783, #3799, #3803, #3808, #3809, #3820, #3828, #3829, #3830, #3832, #3879, #3901, #3905, #3916, #3918, #3948, #3961, #3963, #3965, #3966, #3982, #4019, #4023, #4065, #4077, #4078, #4082, #4095, #4114, #4115, #4117, #4136, #4137, #4139, #4164, #4181, #4198, #4199, #4206, #4211, #4216, #4217, #4218, #4223, #4225, #4227, #4230, #4231, #4233, #4254, #4255 | condizione ridondante × 83 |
| RHS=Ca, soglia 1 | #4042 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #3651, #3720, #3872, #3913, #3920, #3922, #4044, #4130, #4151, #4271 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3653 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #4239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3805, #3815 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4021 `Ca <- (ID<=2, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=1]` | #3664, #3678, #3816, #3952, #4022, #4075, #4080, #4119, #4163, #4194, #4209 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #3806 `Ca <- (ID<=6, K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3666, #3667, #3807, #3817, #3819, #3821, #3822, #3823, #3824, #4193 | a parità di distanza, si tiene la prima nell'ordine del file × 7; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #4118 `Ca <- (ID<=1, K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #3670, #3833, #3946, #4072, #4124, #4127, #4195, #4202, #4213, #4214, #4260 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #3796 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3671, #3674, #4024, #4029, #4031, #4073, #4134, #4140, #4141 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4219 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3686, #3770, #3784, #4104, #4182, #4183, #4184, #4185, #4220, #4221 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3935 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.5) [RHS<=1]` | #3690, #3768, #3775, #3919, #3988, #4039, #4046, #4150, #4179, #4241, #4270 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #3696 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3693, #3749, #3800, #3897, #3943, #3960, #3976, #4008, #4166, #4167, #4265 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #3698 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3731, #3747, #4003, #4010, #4168, #4170, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3721 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3722 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3724, #3839, #3851 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3723, #3848, #3858 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3725 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #3854, #4059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3910 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #3726, #3727, #3850, #3870, #3883, #3924, #3941, #4040, #4133, #4155, #4187, #4189, #4243, #4259, #4273 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #4177, #4269 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3752, #3874, #3877, #3880, #4050 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3753 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #3754, #3876, #3899, #4128, #4266 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #3755 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3878, #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4148 `Ca <- (K<=0.1, Mg<=0.6, Na<=0, Type<=0) [RHS<=1]` | #3756, #3761, #3902, #3903, #3904 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3863 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #3835, #4045, #4063, #4105 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3942 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3836, #3938, #4047, #4070, #4176, #4178, #4272, #4274 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837, #4267 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891, #4226, #4237 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3842, #3884, #3888, #3889, #3894 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885, #3886, #4107 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #3843, #3882 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3845 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #3846, #4173 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3847 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #3864, #3865, #3887, #4062 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #3860, #4055, #4057, #4172 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895, #4108 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4041 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #3856, #3861 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4053 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #3862, #4052 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3866 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3867 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #3890 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4067 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.1) [RHS<=1]` | #3869, #4069, #4175 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4250 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.1, Si<=0.3) [RHS<=1]` | #3873, #4051, #4258 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3875 `Ca <- (Al<=0.3, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #3912, #4171 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900, #4275, #4276 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3908 `Ca <- (K<=0, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4147, #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4131 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3914, #3915, #4132, #4174, #4277, #4278 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3987 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #3992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4020 `Ca <- (ID<=1, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4030, #4076 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4048 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #4054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #4071, #4192, #4261 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4129 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #4103, #4106 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4232 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4245 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #4247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4332 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4283, #4284, #4286, #4318, #4325, #4333, #4336, #4337, #4341, #4346, #4347, #4349, #4357, #4364, #4365, #4366, #4370, #4371, #4373, #4374, #4376, #4379, #4380, #4384, #4385, #4389, #4392, #4393, #4394, #4395, #4396, #4405, #4406, #4412, #4414, #4420, #4421, #4422, #4423, #4427, #4428, #4429, #4439, #4447, #4451, #4456, #4466, #4467, #4468, #4475, #4476, #4483, #4491, #4493, #4494, #4495, #4523, #4524, #4525, #4526, #4527, #4528, #4530, #4568, #4569, #4570, #4574, #4576, #4579, #4581, #4582, #4588, #4589, #4617, #4619, #4627, #4635, #4668, #4669 | condizione ridondante × 65; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Ca, soglia 0 | #4653 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #4287, #4288, #4290, #4297, #4307, #4310, #4311, #4312, #4316, #4323, #4324, #4326, #4330, #4361, #4401, #4409, #4440, #4445, #4452, #4453, #4460, #4473, #4474, #4478, #4481, #4503, #4513, #4522, #4540, #4553, #4561, #4567, #4584, #4585, #4604, #4610, #4621, #4626, #4637, #4640, #4643, #4644, #4656, #4670 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4433 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4309, #4317, #4482, #4583, #4615 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #4659 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #4319, #4484, #4662 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4382 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4375, #4383, #4424, #4448, #4449, #4450, #4461, #4575, #4577, #4578, #4592, #4603, #4618 | condizione ridondante × 8; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4477 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #4446, #4492, #4572, #4608 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 3 | #4677 `Ba <- (RI<=0.6) [RHS<=3]` | #4674, #4676, #4678, #4680 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4765 `Ba <- (Ca<=2, ID<=6, Si<=0.6) [RHS<=2]` | #4681, #4726, #4790 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4682 `Ba <- (Ca<=0, Si<=0.6) [RHS<=2]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4783 `Ba <- (Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4684, #4737, #4754, #4782, #4793 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4814 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #4686, #4710 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4687 `Ba <- (Al<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #4716, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4702 `Ba <- (Ca<=4, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4690, #4745 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4691 `Ba <- (Al<=0.2, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4694, #4742, #4743, #4748, #4755, #4780, #4792 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4822 `Ba <- (Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #4693, #4767 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4695 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4697 `Ba <- (K<=0, Mg<=0.6) [RHS<=2]` | #4741 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4734 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4724 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #4703, #4718, #4804 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735, #4805 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4738 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.6) [RHS<=2]` | #4707, #4720, #4732, #4764, #4766 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4709 `Ba <- (Al<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #4797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4711 `Ba <- (K<=0.4, Si<=0.6, Type<=4) [RHS<=2]` | #4811 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4713, #4779 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4714 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #4727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4728, #4751 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4785 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #4717, #4736, #4747, #4758, #4789 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4781, #4809 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4723 `Ba <- (K<=0.6, Na<=0) [RHS<=2]` | #4821 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4744, #4777, #4778, #4818 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4759, #4760, #4761, #4772, #4773, #4774, #4799 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4762 `Ba <- (Al<=0.2, Ca<=2, K<=0.1) [RHS<=2]` | #4776 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4795 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #4775, #4798 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4807 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #4788, #4806, #4808 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4825 `Ba <- (Al<=0.6, ID<=4, Na<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4826 `Ba <- (Al<=0.1, ID<=3, Na<=0.6) [RHS<=1]` | #4941, #5078 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4844, #4925, #4959, #4971, #5032, #5033, #5072 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4832, #4886, #4900, #4908, #4994, #5043 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #4842 `Ba <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.4) [RHS<=1]` | #4833, #4922 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4838 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #4859, #4876, #5003 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4845 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #4848, #4935, #5014, #5025, #5044, #5071 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4903 `Ba <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=1]` | #4850, #4888, #4905, #4926, #5019, #5046, #5065, #5087 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4860 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #4852, #4853, #4861, #4862, #4896, #4915, #4917, #4924, #4944, #4945, #4950, #4951, #4952, #4962, #4964, #4966, #5028, #5035, #5036, #5037, #5039, #5040, #5041, #5059, #5060, #5061 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855, #4980 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4858 `Ba <- (Al<=0, K<=0.6, Na<=0.6, Si<=0.5) [RHS<=1]` | #4943, #4961, #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #4863 `Ba <- (K<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4923, #4970, #4997 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4920 `Ba <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4864, #4979, #4981 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865, #4969, #4996, #4998 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899, #4906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898, #5051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #4927 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #4877, #5004 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4914 `Ba <- (Ca<=1, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4878, #4999 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #4946, #4990, #5012, #5013, #5069, #5073, #5088 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4974 `Ba <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=1]` | #4884, #4892, #4897, #4947, #4960, #4972, #4973, #5034 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4887, #4957 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5070 `Ba <- (Al<=0.6, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #4889, #5023, #5024, #5089 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4958, #4963, #5056 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4894 `Ba <- (Ca<=2, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4928, #4948, #4983, #5038, #5055 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4919, #4977, #4978, #5018, #5080 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #4918, #5017, #5031, #5079 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #5010 `Ba <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #4907, #4982 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #4975, #5005 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5074 `Ba <- (Al<=0.6, Ca<=3, ID<=4, Na<=0.5) [RHS<=1]` | #4921, #5075, #5076 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #5085 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #4939, #4942, #5077 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #5083 `Ba <- (Ca<=2, ID<=3, Na<=0.5) [RHS<=1]` | #4940, #5084 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #5008, #5009 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5021 `Ba <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #5015, #5045, #5048 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #5027 `Ba <- (Al<=0.1, ID<=6, Mg<=0.6) [RHS<=1]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5092 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #5094, #5135, #5137, #5146, #5167, #5168, #5169, #5207, #5209, #5248, #5252, #5259, #5260 | condizione ridondante × 13 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5105, #5144, #5145, #5147, #5177, #5208, #5215, #5218, #5256, #5258, #5262, #5271 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 0 | #5106 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #5158 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5107 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0]` | #5150, #5198 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5108 `Ba <- (Al<=0.1, K<=0.3, Na<=0.6, Si<=0.1) [RHS<=0]` | #5200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5116 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #5197 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5142 `Ba <- (Al<=0.1, K<=0, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0]` | #5123, #5152 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5124 `Ba <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.1) [RHS<=0]` | #5213, #5249 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5130 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Type<=0) [RHS<=0]` | #5267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5226 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #5151, #5153, #5166, #5229, #5234, #5235 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5156 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #5157, #5182, #5183 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Fe, soglia 1 | #5281 `Fe <- (RI<=0.6) [RHS<=1]` | #5276, #5278, #5280, #5282, #5284 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5286, #5287, #5289, #5353, #5422 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #5359 `Fe <- (ID<=5, K<=0.6, Na<=0.3) [RHS<=0]` | #5288, #5431 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5290 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #5415 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5291, #5436 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5293 `Fe <- (Al<=0.4, Na<=0.6, Si<=0.4) [RHS<=0]` | #5292, #5299, #5330, #5368, #5385, #5390 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5331 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #5294, #5315 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5349 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #5296, #5307, #5329, #5336, #5361, #5381 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #5297 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #5350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5298 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #5308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5406 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #5300, #5351, #5372 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5367, #5387, #5435 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5302 `Fe <- (Mg<=0.6, Si<=0.1, Type<=2) [RHS<=0]` | #5317, #5332, #5338, #5395 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5303 `Fe <- (Mg<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5304, #5365, #5407 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305, #5398 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5424 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #5311, #5344, #5362, #5366, #5370, #5388 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #5314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #5425 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5319 `Fe <- (ID<=6, K<=0.1) [RHS<=0]` | #5321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5409 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #5320, #5352, #5421 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5423 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #5322, #5363, #5405 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5323, #5337, #5343, #5364, #5382, #5391, #5404 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #5326 `Fe <- (Na<=0.1, Si<=0.3) [RHS<=0]` | #5357 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5327 `Fe <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5345, #5356 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5380 `Fe <- (Ca<=2, ID<=6, Si<=0.1) [RHS<=0]` | #5334, #5346 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5341, #5392, #5393, #5394 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5340 `Fe <- (ID<=3, Mg<=0.6) [RHS<=0]` | #5375, #5379, #5432 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5348, #5354, #5360, #5376, #5383 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #5355 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5378 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #5358, #5374, #5430 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5371 `Fe <- (Ca<=2, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #5369, #5386 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5426 `Fe <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=0]` | #5377 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5428 `Fe <- (K<=0, Si<=0.6) [RHS<=0]` | #5389 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5411 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #5412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5439 `Type <- (Mg<=0.6) [RHS<=6]` | #5440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5445 `Type <- (RI<=0.6) [RHS<=6]` | #5442, #5444, #5446, #5447 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #5459 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #5449, #5451, #5457, #5462 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5464 `Type <- (Al<=0.4, Mg<=0.1, Na<=0) [RHS<=4]` | #5465, #5466, #5478 | condizione ridondante × 3 |
| RHS=Type, soglia 2 | #5533 `Type <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.2) [RHS<=2]` | #5489, #5490 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #5565 `Type <- (Ba<=1, ID<=3, Na<=0.6) [RHS<=1]` | #5553, #5558, #5591 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5555 `Type <- (Al<=0.6, ID<=6, Na<=0.5) [RHS<=1]` | #5559, #5566, #5592 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #5582 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #5556, #5581 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5561 `Type <- (ID<=2, Si<=0.6) [RHS<=1]` | #5585, #5595 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #5562 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #5573, #5579 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #5578 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #5571, #5577 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #5586 `Type <- (Al<=0.6, ID<=6, Si<=0.4) [RHS<=1]` | #5594, #5596 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5599 `Type <- (ID<=1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5616, #5633, #5747 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5600 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #5604, #5619, #5636 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5602 `Type <- (ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0]` | #5606, #5621, #5634, #5749, #5751 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #5603 `Type <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=0]` | #5623, #5681, #5703 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5607 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #5620, #5639, #5653, #5664, #5670, #5679 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5618 `Type <- (ID<=2, K<=0, Na<=0.6) [RHS<=0]` | #5643, #5647, #5649, #5712, #5722, #5723, #5726, #5733, #5734, #5735, #5738, #5739 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5627 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5638 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.6) [RHS<=0]` | #5630, #5755, #5759 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5697, #5721, #5732 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5678 `Type <- (ID<=3, Na<=0.2, Si<=0.6) [RHS<=0]` | #5657 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5680 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #5745 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5757 `Type <- (Al<=0.3, ID<=5, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5752, #5756 | sbilanciata × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5279 | `Fe <- (Si<=0.6) [RHS<=1]` | 789 |
| 5282 | `Fe <- (Ba<=6) [RHS<=1]` | 1414 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 55.70%; il minimo è 55.70%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3357 regole riduce il termine quadratico di circa **2.9 volte** ((5763/3357)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 2445 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_5/soglia_6/rfd_potate_glass_43_5_soglia_6.csv`
