# Potatura semantica delle RFD — glass_107_1, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_107_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3426 |
| RFD rimosse | 2337 |
| Riduzione | 40.6% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3426 |
| Cluster con più di una RFD | 834 |
| Cluster da una sola RFD | 2592 |
| RFD con donor set vuoto (non fuse) | 1941 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.83x |

## Lettura del risultato

La riduzione è 40.6% (2337 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 834 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 2 regole; rappresentante scelta: #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4868 | `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | 4 | 162 | 0.0000 | 0.0000 | **rappresentante** |
| 4898 | `Ba <- (Ca<=1, K<=0.6, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | 5 | 151 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4898 ha 5 attributi LHS contro 4 di #4868, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 16 regole; rappresentante scelta: #4124 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3696 | `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | 4 | 6 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.1429) |
| 4124 | `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]` | 4 | 7 | 0.1429 | 0.0000 | **rappresentante** |
| 4127 | `Ca <- (Al<=0.6, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | 4 | 6 | 2.8524 | 0.1429 | sbilanciata (somma distanze 2.8524 contro 0.1429) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4124 ha la somma di distanze minima (0.1429). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4127 (2.8524). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #20 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #14, #15, #21, #22, #23, #27, #28 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.5 | #47 `Na <- (Al<=0, Ba<=0, ID<=6, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #92 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #104 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #111 `Mg <- (ID<=5, K<=0.1, Na<=0) [RHS<=0.5]` | #138 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #170 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #117, #132, #164, #168 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #191 `Mg <- (ID<=1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #118 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #181 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #119, #129, #135, #190 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #176, #184 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #131 `Mg <- (Ca<=2, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #136 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #174 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #159 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #220 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #229 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.4]` | #222 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #228 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #235 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #245 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #298 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #269 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #299, #316 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #296 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #276, #291, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #352 `Mg <- (Al<=0.4, Ba<=0, ID<=1, Na<=0.3, Si<=0.3) [RHS<=0.2]` | #327 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #370 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #357, #368, #369, #394 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #374 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #358 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #393 `Mg <- (Ca<=1, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.2]` | #359 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #422 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #401 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #590 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #494, #501, #522, #524, #547, #612 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #495 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #500, #507, #523, #550, #608, #613, #654, #688, #698 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #503 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #532, #544, #606, #623, #669, #687, #712, #714 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #653, #673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #509, #548, #549, #610, #615, #676, #685, #693, #700 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #622, #660, #681, #686 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #652 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #527, #530, #562 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #531 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #533 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #555 `Al <- (Ba<=0, Ca<=1, ID<=5, K<=0.3, Na<=0.1) [RHS<=0.6]` | #576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #674, #699 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #609 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #657, #658 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #691 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #624 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #659 `Al <- (ID<=6, K<=0, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #759, #862, #867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #879 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #745 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #774, #877 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #756 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #812, #885 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #836 `Al <- (ID<=6, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #767 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #838 `Al <- (ID<=6, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.5]` | #843, #872, #873, #875, #899, #901 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #840 `Al <- (ID<=4, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #869, #894 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #882 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #849 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #876 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=0.5]` | #854, #911 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #937 `Al <- (ID<=6, K<=0.3, Na<=0.2, Si<=0) [RHS<=0.4]` | #976, #978, #981, #985, #1002 | condizione ridondante × 5 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #974, #986, #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #945 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #962, #975, #1004, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #1044 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1065, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1166 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #1171, #1185, #1192, #1194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1167 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #1172, #1174, #1180 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1168 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1175, #1181 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1169 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #1186, #1207 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1206 `Si <- (Al<=0.5, ID<=4, Mg<=0, Na<=0) [RHS<=0.6]` | #1177, #1182, #1191 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #1202 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #1189, #1190, #1203 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1204 `Si <- (Al<=0.1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1205, #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1237, #1238, #1247, #1252, #1269 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1233 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #1235, #1239, #1240, #1241, #1242, #1246, #1249, #1250, #1251, #1253, #1254, #1255, #1268 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #1245 `Si <- (Al<=0.2, ID<=6, K<=0.6, Mg<=0.4, Na<=0) [RHS<=0.5]` | #1248, #1257, #1263 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.4 | #1316 `Si <- (Al<=0.2, ID<=3, Mg<=0.4, Na<=0) [RHS<=0.4]` | #1294, #1297, #1299, #1304, #1305, #1317 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1689 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1366, #1618, #1620, #1622, #1687, #1772 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1418 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1369 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #1390, #1463, #1740 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1892 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1405 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #1371 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1527, #1693, #1696 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1373 `K <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1528, #1745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1374, #1378, #1532 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1615 `K <- (Ba<=1, ID<=6, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1375, #1694, #1695 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1560 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #1376, #1468, #1530, #1543, #1617, #1642, #1643, #1771 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1377 `K <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1379 `K <- (Al<=0.6, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1619, #1699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1753 `K <- (Ca<=0, Na<=0.3, Type<=0) [RHS<=0.6]` | #1380, #1480, #1710, #1716 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426, #1553, #1900 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1382 `K <- (Al<=0.6, Ba<=0, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1429, #1431, #1629, #1775, #1784 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #1384 `K <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1420, #1421, #1820 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1735 `K <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=0.6]` | #1387, #1466, #1545, #1558, #1806, #1888 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1655, #1778, #1836 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1596, #1701, #1757 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1393 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #1451, #1518, #1708, #1846, #1879 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1394 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1395, #1436, #1682, #1776, #1785 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1445, #1511, #1515, #1569, #1591, #1758, #1864 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1881 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1439, #1444, #1473, #1477, #1478, #1486, #1510, #1521, #1522, #1572, #1594, #1634, #1635, #1659, #1756, #1760, #1762, #1765, #1767, #1799, #1803, #1804, #1821, #1822, #1839, #1842, #1843, #1844, #1845, #1852, #1875, #1877, #1880 | condizione ridondante × 27; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1508, #1551, #1724, #1868 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1401, #1717, #1736 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1403 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #1729 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1464 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #1406, #1409, #1416, #1417, #1437, #1454, #1505, #1679, #1700, #1751, #1898 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1499 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #1408, #1435 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1410 `K <- (Ca<=1, ID<=3, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1546, #1828 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1433 `K <- (Al<=0.6, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #1411, #1500 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1412, #1491, #1492, #1493, #1666, #1802, #1825 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1413 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #1514, #1606, #1683, #1722 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1483 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #1414, #1602, #1637, #1638, #1686, #1715, #1732, #1883 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1791 `K <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=4) [RHS<=0.6]` | #1419 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422, #1425, #1533, #1853 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1424 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1525 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #1427 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1428 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #1597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1495 `K <- (Al<=0.1, ID<=4, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1432, #1504, #1641, #1645 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #1434 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #1646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1438 `K <- (Al<=0.6, Si<=0, Type<=0) [RHS<=0.6]` | #1598, #1837, #1840 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1440 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #1766, #1838, #1878 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1707 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1441, #1624, #1874, #1876 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1442 `K <- (Ca<=1, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1580, #1792 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1446 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1798 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1662 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1447, #1450, #1455, #1712 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1855 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1863 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456, #1503, #1730 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1457 `K <- (Al<=0.6, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #1731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1458 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1704 `K <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=0.6]` | #1459, #1460, #1461, #1519, #1605, #1664, #1680, #1742, #1743, #1749, #1752, #1790, #1800, #1808, #1809, #1810, #1826, #1827, #1834 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1462 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #1494, #1501 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1559 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #1467, #1728 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1470 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.6]` | #1793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1848 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1476, #1578, #1579, #1590, #1593, #1796 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1761 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1479, #1583, #1589, #1783, #1794 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1482 `K <- (Al<=0.6, Mg<=0.1, Si<=0) [RHS<=0.6]` | #1627, #1882 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1600 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1703 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #1489, #1561, #1665, #1833, #1899 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1644 `K <- (Al<=0.5, ID<=3, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1496, #1651, #1885 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1497 `K <- (Al<=0.6, ID<=3, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1498 `K <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #1613, #1614, #1739 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1663 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #1513 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1677, #1786, #1866 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1520 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1550, #1869 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1539 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1531 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1711 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1535 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1536 `K <- (Al<=0.2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1647, #1886 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1648, #1890 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1807 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.6) [RHS<=0.6]` | #1544, #1584, #1805, #1812 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1621, #1697, #1770 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1548 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1774 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #1549, #1721 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1562 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=0.6]` | #1669, #1706 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1705 `K <- (Al<=0.2, Ba<=0, Ca<=6, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1565, #1667 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1575, #1595, #1779, #1795 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1592 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1576 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1859 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1577, #1670, #1780 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1865 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1581, #1582, #1781, #1782 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1588 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #1726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1850 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #1601 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1603 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1607 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1611 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1887 `K <- (Ba<=0, ID<=4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1623 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1631 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1675 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1671, #1856 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1640 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1676, #1901 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1652 `K <- (Al<=0.6, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1653 `K <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1741, #1893 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1654 `K <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1656 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #1727, #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1660 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #1714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1668 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1861 `K <- (Al<=0.5, Ca<=3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1673, #1674, #1862 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1702 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1678 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1688 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #1690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1691 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1698, #1746, #1769 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1709 `K <- (Ca<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1737 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #1718, #1815, #1818 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1788 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1725 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1787 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1748 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #1744, #1835 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1764 `K <- (Al<=0, Ca<=1, Si<=0.6, Type<=3) [RHS<=0.6]` | #1755 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1789 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #1811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1831 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #1801 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1824 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #1829, #1832 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1871 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1854 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1896 `K <- (Ca<=2, ID<=2, Na<=0.4) [RHS<=0.6]` | #1897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1904 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #1979, #2008 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #1905 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #2047 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1930, #2050 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1935 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #1907, #1911, #1912, #1920, #1921, #1922, #1923, #1924, #1925, #1928, #1929, #1932, #1933, #1934, #1936, #1942, #1944, #1948, #1955, #1956, #1969, #1976, #1982, #1983, #1987, #1994, #1998, #2009, #2017, #2027, #2042, #2051, #2053, #2054 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #1908 `K <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #1978, #1989, #2021 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1910 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #1953, #1957, #2000 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1915 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #1959, #1960, #1963, #1985, #2018, #2028, #2037 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1916 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #2012, #2019, #2025, #2035 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1917 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1918 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.1) [RHS<=0.5]` | #1931, #1939, #1970, #1973, #1975, #1991, #2031, #2048 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1926, #1972 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1941 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #1927, #1968, #1981, #2039, #2049 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1966 `K <- (Ca<=0, ID<=1, Mg<=0) [RHS<=0.5]` | #1938, #1943, #1945, #1951, #1952, #1954, #1958, #1974, #1977, #1980, #1984, #1988, #1995, #1997, #1999, #2005, #2007, #2010, #2014, #2015, #2022, #2033, #2046, #2052 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #2032 `K <- (Ba<=1, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1940, #1992, #1996, #2020, #2029, #2043 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1950 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #2026, #2034 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1967 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #1971, #2013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1986 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #2002, #2011 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #2040 `K <- (Al<=0, Ca<=1, ID<=6, Na<=0.6) [RHS<=0.5]` | #2041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2056 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #2061, #2064, #2071, #2073, #2080, #2082, #2084, #2086, #2088, #2091, #2093, #2095, #2097, #2101, #2105, #2108, #2112, #2115, #2119, #2123, #2133, #2151, #2157, #2159, #2166, #2175, #2184 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2057 `K <- (Al<=0, ID<=6, Na<=0.1) [RHS<=0.4]` | #2058, #2059, #2062, #2069, #2072, #2075, #2081, #2083, #2085, #2087, #2089, #2092, #2094, #2096, #2098, #2104, #2107, #2111, #2113, #2116, #2120, #2122, #2124, #2128, #2129, #2130, #2136, #2142, #2154, #2158, #2160, #2170, #2181, #2185, #2186, #2187, #2188, #2194, #2198, #2199, #2200 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #2063 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2060, #2099, #2118, #2139, #2155, #2173 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2114 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #2065, #2068, #2079, #2138, #2147 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #2066 `K <- (Al<=0.1, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2070 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2127, #2150, #2178 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #2192 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #2090, #2131, #2145, #2189 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #2102 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #2172, #2179 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2121 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2125 `K <- (Ca<=2, Na<=0, Si<=0.1, Type<=0) [RHS<=0.4]` | #2149, #2164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2146 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.4]` | #2156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2282 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #2201, #2203, #2204, #2207, #2208, #2210, #2211, #2213, #2217, #2219, #2223, #2224, #2226, #2227, #2228, #2229, #2231, #2233, #2234, #2237, #2238, #2243, #2251, #2255, #2262, #2275, #2277, #2280, #2281, #2292, #2301, #2303 | condizione ridondante × 32 |
| RHS=K, soglia 0.3 | #2202 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #2212, #2225 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2290 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2220, #2221, #2263, #2283, #2284, #2299 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2216 `K <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #2230, #2264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2260 `K <- (Ca<=0, ID<=2, Na<=0.1, Si<=0.6) [RHS<=0.3]` | #2235, #2239, #2245, #2253, #2268, #2291, #2300 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2236 `K <- (Al<=0, Ba<=0, ID<=4, Si<=0.2) [RHS<=0.3]` | #2242, #2246, #2254, #2261, #2265, #2276, #2289, #2296, #2302 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.3 | #2244 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #2293, #2294 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2271 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #2256, #2257, #2288 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2304 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #2305, #2306, #2307, #2308, #2310, #2313, #2314, #2315, #2316, #2318, #2319, #2320, #2322, #2323, #2324, #2325, #2326, #2328, #2329, #2332, #2333, #2334, #2335, #2336, #2337, #2338, #2339, #2340, #2341, #2342, #2343, #2344, #2345, #2346, #2347, #2350, #2351, #2352, #2353, #2354, #2357, #2359, #2361, #2362, #2363, #2364, #2365, #2366, #2369, #2370, #2371, #2372, #2373, #2375, #2380, #2381, #2382, #2383, #2384, #2385, #2386, #2387, #2388, #2389, #2390, #2391, #2392, #2393, #2396, #2398, #2399, #2400, #2401, #2402, #2404, #2406, #2409, #2410, #2411, #2413, #2417, #2418, #2419, #2420, #2422, #2423, #2426, #2430, #2432, #2433, #2434, #2436, #2437, #2438, #2439, #2440, #2443, #2444, #2446, #2447, #2448, #2451, #2452, #2453, #2455, #2456, #2457, #2461, #2462, #2463, #2464, #2465, #2469, #2471, #2472, #2473, #2474, #2475, #2476 | condizione ridondante × 111; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.2 | #2449 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2311, #2331, #2395, #2442, #2445, #2459 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2414 `K <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.2]` | #2355, #2358, #2374, #2379, #2405, #2408, #2427, #2435 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2428 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #2466, #2470 | condizione ridondante × 2 |
| RHS=K, soglia 0.1 | #2477 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #2478, #2480, #2483, #2484, #2486, #2489, #2492, #2493, #2494, #2495, #2496, #2507, #2511, #2512, #2515, #2517, #2522, #2523, #2524, #2525, #2526, #2527, #2539, #2540, #2541, #2547, #2549, #2553, #2557, #2563, #2564, #2572, #2573, #2575, #2576, #2577, #2578, #2579, #2580 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0 | #2583 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #2584, #2586, #2587, #2588, #2590, #2591, #2592, #2594, #2596, #2597, #2603, #2609, #2610, #2613, #2614, #2616, #2618, #2624, #2626, #2627, #2628, #2629, #2631, #2632 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2633 `Ca <- (ID<=4, Si<=0.4) [RHS<=6]` | #2651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2699 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638, #2650, #2657 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2641 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #2640, #2643 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2698 `Ca <- (ID<=6, Na<=0.6, Si<=0.6) [RHS<=6]` | #2645, #2666 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2646 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #2653, #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2690 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2668 `Ca <- (Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2676, #2678 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2670 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.6) [RHS<=6]` | #2688 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672, #2675 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2684 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.6) [RHS<=6]` | #2683, #2685, #2692, #2695, #2696 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #2686 `Ca <- (K<=0.6, Na<=0.6, Si<=0.6) [RHS<=6]` | #2700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2736 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #2702, #2774 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2704 `Ca <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=5]` | #2777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2705 `Ca <- (Al<=0.5, ID<=6, Na<=0.2) [RHS<=5]` | #2775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2708 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2713, #2726, #2781, #2782 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2823 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2717 `Ca <- (Mg<=0.6, Na<=0) [RHS<=5]` | #2753, #2756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2718 `Ca <- (Al<=0.2, K<=0.6, Si<=0) [RHS<=5]` | #2719, #2721, #2728, #2734, #2744 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 5 | #2724 `Ca <- (Mg<=0.6, Si<=0.5, Type<=2) [RHS<=5]` | #2723, #2768 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2730, #2789 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786, #2790 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2787, #2791 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2819 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #2733, #2740, #2792 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2743 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #2771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2748 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2811 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2762, #2799, #2827 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2788 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2764 `Ca <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=5]` | #2822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2820 `Ca <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2765, #2766 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2796 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2802 `Ca <- (K<=0.6, Na<=0.4, Si<=0.4) [RHS<=5]` | #2828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2807 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #2812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2817 `Ca <- (Al<=0.4, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2814, #2816 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2831 `Ca <- (Al<=0.6, Na<=0.6, Si<=0) [RHS<=4]` | #2911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2833 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #2899 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2834 `Ca <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=4]` | #2874, #2918, #2944 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #2836 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2841 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2912 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2876 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.1) [RHS<=4]` | #2840, #2858 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2894, #2906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2844, #2853, #2916 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2845 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=4]` | #2897, #2913, #2926 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2846 `Ca <- (Al<=0.1, K<=0.2, Na<=0.6, Si<=0.4) [RHS<=4]` | #2877, #2903 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848, #2852 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2850 `Ca <- (K<=0.3, Na<=0.6, Si<=0.6, Type<=0) [RHS<=4]` | #2849, #2923 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2919 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2851 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2857 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=4]` | #2883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2862 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #2932 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2863, #2871, #2941 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #2864 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #2872, #2910 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2936 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=4]` | #2870, #2924, #2928, #2937 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2901 `Ca <- (Al<=0.3, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2879, #2880 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2907 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=4]` | #2881, #2905, #2925, #2931 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #2884 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2886 `Ca <- (ID<=6, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2938 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2914 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #2939 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2945 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #2922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2948 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.6, Na<=0.3) [RHS<=3]` | #2950, #3115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #3116, #3159 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3184 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=3]` | #2951, #2974, #3113 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2953 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2954 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #2963, #3056, #3089 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #2962, #3088, #3197 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #2957 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3176 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2960 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.1) [RHS<=3]` | #3098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3153 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #2964, #2966, #3014, #3054, #3095, #3104, #3166, #3167 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3013, #3092, #3105, #3162 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #2967 `Ca <- (ID<=6, K<=0.5, Si<=0.2) [RHS<=3]` | #3011, #3102 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2970 `Ca <- (Mg<=0.6, Si<=0, Type<=2) [RHS<=3]` | #3058, #3061, #3120, #3140, #3149, #3172 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #2971 `Ca <- (Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3141 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3203 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #2975 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #2977, #3046, #3106, #3199 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3198 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #2978 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #2979, #2981, #2983 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #2980 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3145 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #2984, #2986 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2985 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.5) [RHS<=3]` | #3069 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3147 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #2989 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3037 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Si<=0.3) [RHS<=3]` | #2991, #3179 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2992 `Ca <- (K<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3067 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3210 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #2993, #3001 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #3049, #3156 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2997 `Ca <- (K<=0.6, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #3028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2999 `Ca <- (K<=0.3, Na<=0.4, Si<=0.6, Type<=0) [RHS<=3]` | #3002, #3074, #3150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3097 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #3004, #3130 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3022 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #3006, #3040, #3178 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3087 `Ca <- (ID<=6, Mg<=0.2, Na<=0.2) [RHS<=3]` | #3007 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3093 `Ca <- (Al<=0.1, ID<=6, Si<=0.6, Type<=0) [RHS<=3]` | #3008, #3038, #3163, #3193 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3195 `Ca <- (ID<=6, Na<=0.3, Si<=0.5) [RHS<=3]` | #3012, #3192 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3019 `Ca <- (Al<=0.1, K<=0.1, Na<=0.6, Type<=0) [RHS<=3]` | #3126, #3190 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3119 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #3029 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3122 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #3031 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3041 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3171 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3044, #3107, #3168, #3169, #3205 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #3045, #3170 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3084 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #3047, #3075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3048 `Ca <- (Ba<=2, Mg<=0.6, Na<=0.6, Si<=0.1, Type<=4) [RHS<=3]` | #3050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3142 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3059 `Ca <- (Al<=0.6, Mg<=0.2, Si<=0) [RHS<=3]` | #3137, #3138, #3175 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3063 `Ca <- (Al<=0.3, K<=0.6, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3064 `Ca <- (Al<=0.3, K<=0.6, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3131 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3065 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3124 `Ca <- (Al<=0.2, Na<=0.6, Si<=0.5, Type<=0) [RHS<=3]` | #3066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3183 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3076, #3114, #3181, #3185 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3077 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #3200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3078 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #3082, #3117 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3079 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3080 `Ca <- (ID<=6, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3081, #3101, #3103 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3164 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Si<=0.5) [RHS<=3]` | #3094, #3165 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3096 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #3148, #3151 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3111, #3112 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3118 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #3157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3127 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3132 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=3]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3146 `Ca <- (K<=0, Na<=0.6, Si<=0) [RHS<=3]` | #3196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3155 `Ca <- (Ba<=0, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #3174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3188 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #3189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3307, #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3521 `Ca <- (Al<=0.1, ID<=3, Si<=0.6) [RHS<=2]` | #3218, #3302, #3401, #3402, #3480, #3506, #3593 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3222, #3330, #3495, #3532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3420 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3223 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3224 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3376, #3570 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3227, #3312, #3360, #3383, #3498, #3571, #3610 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #3352 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #3230, #3254, #3429, #3465, #3546, #3621 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3231 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #3582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3255 `Ca <- (ID<=6, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #3232, #3559 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3233 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.6) [RHS<=2]` | #3617 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3538 `Ca <- (ID<=1, K<=0.3, Na<=0.6) [RHS<=2]` | #3234, #3241, #3295, #3368, #3405 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #3236 `Ca <- (Ba<=1, Fe<=0, Na<=0.6, Si<=0, Type<=0) [RHS<=2]` | #3540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3318 `Ca <- (Ba<=0, Fe<=0, ID<=6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3620 `Ca <- (Ba<=0, ID<=6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3240, #3403, #3550, #3622 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3256 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #3447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3348 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #3257, #3349 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3350 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3258, #3444, #3509 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3342 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #3259, #3267, #3268, #3277, #3282, #3313, #3343, #3390, #3412, #3413, #3534 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3261, #3273, #3384, #3491, #3493 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3397 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #3269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3545 `Ca <- (ID<=6, K<=0.6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3270, #3392, #3543 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3585 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3271, #3597 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3548 `Ca <- (ID<=6, K<=0.6, Na<=0.2, Si<=0.3) [RHS<=2]` | #3272, #3297 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3306, #3441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3283 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #3286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3457 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #3284 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3358 `Ca <- (Ba<=0, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #3287, #3316, #3458, #3468, #3512, #3587, #3609, #3613, #3614 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3290 `Ca <- (Al<=0.6, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #3288, #3293 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3460 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #3289 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3529 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3296 `Ca <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3299, #3630 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3305 `Ca <- (Al<=0.6, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #3300 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3522 `Ca <- (Al<=0.5, ID<=1, Si<=0.6) [RHS<=2]` | #3301, #3520, #3586, #3589 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3544 `Ca <- (ID<=4, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3304, #3323, #3391, #3500, #3594 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3562 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3309, #3528 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3524 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=2]` | #3310, #3322 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3566 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #3311, #3315 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3314 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3575 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3325, #3427, #3600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3326, #3530 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3375 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3329, #3365, #3378, #3564 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3333 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.6, Type<=4) [RHS<=2]` | #3431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3334 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3336 `Ca <- (Al<=0.6, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #3339, #3357 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3341 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #3424, #3464 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3505 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #3356, #3462, #3463 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3362 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3492 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3363 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3437, #3551 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3366 `Ca <- (Ba<=0, K<=0.2, Mg<=0.6, Na<=0) [RHS<=2]` | #3499 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3370, #3590 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3371 `Ca <- (Ba<=0, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #3461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3406 `Ca <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=2]` | #3372, #3407, #3623, #3624 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3377 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3381, #3531 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3393 `Ca <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3394 `Ca <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.3) [RHS<=2]` | #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3517 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #3395 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3396, #3542 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3602 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #3425 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3435 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3553, #3557 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3436 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #3554 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3438 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #3556 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3439 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #3440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471, #3473, #3626 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3541 `Ca <- (ID<=6, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3477, #3549 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3494 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3501 `Ca <- (ID<=6, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3504 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #3628 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3507 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3511, #3625 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3579 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0, Type<=1) [RHS<=2]` | #3510, #3601 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3569 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #3526, #3527 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3565 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4200 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #3633, #4207 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4029 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3635, #3674, #3703, #3823, #4024 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3637 `Ca <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.4) [RHS<=1]` | #3704, #3707, #3793 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3802 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #3638, #3705, #3792, #3798, #3970, #4027, #4138, #4141, #4142, #4162 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4000 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.6) [RHS<=1]` | #3639, #3742, #3796, #4121, #4196, #4212 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3640 `Ca <- (Al<=0.4, ID<=4, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3789 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3641, #3741, #3743, #3790, #3967 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3643 `Ca <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.4, Si<=0.2) [RHS<=1]` | #3642, #3706, #3791, #3968 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3644 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3662, #3831 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3645 `Ca <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=1]` | #3825, #3826, #3955, #3969 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3646, #3950, #3981 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3647 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3648, #3974 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #4234 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3655 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #3716, #3830, #4071, #4261 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4018 `Ca <- (ID<=6, K<=0.1, Si<=0) [RHS<=1]` | #3657, #3712, #3713, #4013, #4120, #4157 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3661 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3818, #4193 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4075 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3664, #3678, #4080, #4194 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3666 `Ca <- (Al<=0.6, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3684, #3980 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3669 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.6, Si<=0.4) [RHS<=1]` | #4073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4124 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]` | #3670, #3693, #3696, #3749, #3800, #3960, #3976, #4008, #4020, #4076, #4127, #4166, #4167, #4195, #4265 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #3671 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4136 `Ca <- (Al<=0.5, ID<=4, K<=0.6, Mg<=0, Na<=0.5) [RHS<=1]` | #3672, #3673, #4137 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3675 `Ca <- (ID<=5, K<=0.6, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #3961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3677 `Ca <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3676, #3679, #3788, #3794 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #3964 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3680, #3683 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3979 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=1]` | #3681, #4079, #4081, #4116 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3971 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3682, #3977 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3770 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #3686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3691 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #3993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4126 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #3692 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3695 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3799, #4023, #4164 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3698 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3747, #4010 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3949 `Ca <- (ID<=6, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3806, #3954 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3715 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #4181 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3935 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.5) [RHS<=1]` | #3719, #4038, #4039 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4042 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #3720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3723 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3722, #3724 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3725 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #3854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3910 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #3726, #3727, #3850, #3883, #3941, #4043, #4189, #4243 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #3942 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #3836, #4269 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3997 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #3730, #3999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4003 `Ca <- (Al<=0.6, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #3731, #4168, #4170, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4210 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #3735, #3737 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4205 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #3738, #3748 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4206 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #3739, #3783 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3752 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3874, #3880 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3753 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #4128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3754 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #3876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4250 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.1, Si<=0.3) [RHS<=1]` | #3755, #3878, #3906 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4096 `Ca <- (K<=0, Na<=0.3, Si<=0, Type<=3) [RHS<=1]` | #3758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3760 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #3764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3772 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #3773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3777 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4082 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3782, #3809 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3928 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #3786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #4011, #4028 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3803 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #3965 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3959 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #3805, #3815 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3957 `Ca <- (ID<=6, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3810, #3812 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3951 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3811, #3953 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4134 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3821 `Ca <- (Al<=0.6, ID<=4, K<=0.6, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3814, #3958 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4030 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3816, #3952 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3819 `Ca <- (Al<=0.5, ID<=6, K<=0.2, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3817, #3824 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4019 `Ca <- (ID<=6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3820 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4202 `Ca <- (Al<=0.6, ID<=1, K<=0.4, Si<=0.6) [RHS<=1]` | #3833, #4118, #4213, #4214 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3835 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837, #4267 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4258 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #3838, #3873, #3891, #4051 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #3843, #3882, #4044 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3845 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #3862, #4222, #4228 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3847 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #3864, #3865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3848, #3851, #3858 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #4057 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3937 `Ca <- (Al<=0.6, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #3855, #4049 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3856 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #3861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4055, #4172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3866 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3868 `Ca <- (Al<=0.6, K<=0.6, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=1]` | #4066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3869 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.1) [RHS<=1]` | #4177, #4178 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3909 `Ca <- (K<=0.6, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #3870, #3939, #4040, #4133, #4155, #4253, #4259 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3884 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.4) [RHS<=1]` | #3889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3894 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.5) [RHS<=1]` | #3886, #3888 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4062 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #3887 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4054 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #3892 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3899 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #4266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900, #4275, #4276 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4148 `Ca <- (K<=0.1, Mg<=0.6, Na<=0, Type<=0) [RHS<=1]` | #3904 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3908, #4147, #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4153 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #3912, #4171 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4154 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3913 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3915 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3922, #4151 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3938 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #4272 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4260 `Ca <- (Fe<=0, ID<=1, K<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #3946 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3985 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #4229 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4012 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #4060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4021 `Ca <- (ID<=2, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=1]` | #4022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4031 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.6) [RHS<=1]` | #4140 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4045 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #4224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4069 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #4047, #4067, #4070, #4176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4244 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #4048 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4052 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=1]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4173 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4103 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=1]` | #4106, #4107 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4209 `Ca <- (Al<=0.6, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #4119, #4163 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4130 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4131 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4132 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #4192 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4182 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #4184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4183 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=1]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4187 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #4215, #4273 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4198 `Ca <- (Al<=0.6, ID<=2, K<=0, Si<=0.6) [RHS<=1]` | #4211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4226 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #4237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4232 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4245 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #4247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4429 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #4283, #4286, #4376 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4288 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #4316, #4326, #4478 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4297 `Ca <- (Al<=0.6, ID<=6, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #4604, #4640 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4307 `Ca <- (Al<=0.6, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4433 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4309, #4317, #4492, #4583, #4615 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #4310 `Ca <- (Al<=0.1, ID<=3, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0]` | #4522, #4670 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4311 `Ca <- (Al<=0.1, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4361, #4401, #4409, #4460, #4461 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4312 `Ca <- (Al<=0.6, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #4585, #4626, #4644 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4659 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #4319 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4637 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4323, #4324, #4330 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4332 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4333, #4365, #4366, #4370, #4373, #4379, #4380, #4395, #4396, #4397, #4405, #4411, #4412, #4414, #4422, #4423, #4427, #4441, #4443, #4455, #4457, #4466, #4467, #4468, #4470, #4475, #4476, #4527, #4528, #4529, #4530, #4568, #4571, #4580, #4582, #4593, #4601, #4627, #4628 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 0 | #4334 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4375, #4383, #4424 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4374 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4465, #4602, #4620, #4623 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #4382 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4575 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4531 `Ca <- (ID<=1, K<=0.6, Na<=0.1, Si<=0.1) [RHS<=0]` | #4403, #4532, #4649, #4652 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4415 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #4600, #4662 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4473 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4440, #4445 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4603 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #4448, #4449, #4618 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #4450 `Ca <- (Al<=0.1, ID<=6, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0]` | #4592 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4474 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4452, #4453, #4481 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4456 `Ca <- (Al<=0.1, ID<=6, K<=0, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #4581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4629 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #4480, #4490, #4633 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4484 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #4608, #4610 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4535 `Ca <- (ID<=6, K<=0, Na<=0.3, Si<=0) [RHS<=0]` | #4605, #4636 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4666 `Ca <- (Al<=0.1, K<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0]` | #4537, #4539, #4546, #4564, #4565 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #4551 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0, Type<=1) [RHS<=0]` | #4552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4577 `Ca <- (Ba<=0, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #4578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4606 `Ca <- (ID<=6, K<=0, Mg<=0.5, Na<=0.3, Si<=0.1) [RHS<=0]` | #4624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4653 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #4656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4677 `Ba <- (RI<=0.6) [RHS<=3]` | #4674, #4676, #4678, #4680 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4684 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4686 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.6) [RHS<=2]` | #4720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4716 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #4687, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4745 `Ba <- (Mg<=0.6, Na<=0.1, Type<=4) [RHS<=2]` | #4690, #4702 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4691 `Ba <- (Al<=0.2, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4694, #4743 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4695 `Ba <- (Al<=0.2, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4742, #4748 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4697 `Ba <- (K<=0, Mg<=0.6) [RHS<=2]` | #4741 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4758 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4703 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4732 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.6) [RHS<=2]` | #4707, #4738, #4759, #4764, #4766, #4773, #4796, #4799 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4710 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4711 `Ba <- (K<=0.4, Si<=0.6, Type<=4) [RHS<=2]` | #4811 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4779, #4822 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4728, #4751 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4788 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4717, #4736 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4781, #4809 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4722 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #4784, #4823 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4723 `Ba <- (K<=0.6, Na<=0) [RHS<=2]` | #4821 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4790 `Ba <- (ID<=6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4726, #4765 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4808 `Ba <- (Ca<=2, K<=0.6, Si<=0.5) [RHS<=2]` | #4737 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4744, #4778 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4754 `Ba <- (Al<=0.5, Ca<=2, Si<=0.6, Type<=3) [RHS<=2]` | #4793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4792 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4755, #4780 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4761 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #4772, #4774 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4763 `Ba <- (Al<=0.4, Ca<=2, K<=0) [RHS<=2]` | #4791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4795 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #4775, #4798 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4786 `Ba <- (K<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #4806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4824 `Ba <- (Al<=0.6, ID<=6, Na<=0) [RHS<=1]` | #4875, #4949, #5081 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #4826 `Ba <- (Al<=0.1, ID<=3, Na<=0.6) [RHS<=1]` | #4941, #5078 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4925, #4971 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4886, #4994, #5043 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4953 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #4831, #4896, #4924, #4962, #4964, #5006, #5028, #5035, #5036, #5037, #5039, #5040 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4842 `Ba <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.4) [RHS<=1]` | #4833, #4922 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4992, #4995 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4837 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #4881, #4991, #5002, #5016, #5020, #5047 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4841 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=1]` | #4869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4848 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #5071 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4981, #5046 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4879 `Ba <- (Al<=0.6, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4923 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4950 `Ba <- (Ca<=0, Na<=0.6, Type<=3) [RHS<=1]` | #4852, #4853, #4860, #4861, #4871, #4915, #4917, #4944, #4945, #4951, #4952 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4858 `Ba <- (Al<=0, K<=0.6, Na<=0.6, Si<=0.5) [RHS<=1]` | #4961, #5049 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4862 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #5059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4863, #4970, #4990, #5073, #5088 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4864 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865, #4996 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4866 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4, Type<=2) [RHS<=1]` | #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4899 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4870 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #4982 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #4927 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4882 `Ba <- (K<=0, Si<=0, Type<=4) [RHS<=1]` | #4993, #5066 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5056 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #4884 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5019 `Ba <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4888, #4979, #5087 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5070 `Ba <- (Al<=0.6, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #4889, #5089 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4890 `Ba <- (Al<=0.1, Ca<=0, Si<=0) [RHS<=1]` | #4891, #4929, #4932, #4933, #4965, #5054 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4974 `Ba <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=1]` | #4892, #4972 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4894 `Ba <- (Ca<=2, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4983 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4897 `Ba <- (Ca<=1, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=1]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978, #5018 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5031, #5079 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4905 `Ba <- (ID<=6, K<=0.1, Mg<=0.6) [RHS<=1]` | #4926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #5005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4910 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.6) [RHS<=1]` | #4931, #5007, #5042 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4955 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #4916, #4976, #5068 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5082 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #4918 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4919 `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5074 `Ba <- (Al<=0.6, Ca<=3, ID<=4, Na<=0.5) [RHS<=1]` | #4921, #5076 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5014 `Ba <- (Al<=0, Mg<=0.6, Si<=0.5, Type<=1) [RHS<=1]` | #4935, #5025, #5044 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4985 `Ba <- (Ca<=0, ID<=6, Si<=0.5) [RHS<=1]` | #4936, #4986, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #4942, #5077, #5085 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4940 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5083, #5084 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4946 `Ba <- (K<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #4954, #5009 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4948 `Ba <- (Al<=0.6, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #5038, #5055 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4956 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4957 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4958 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #4963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #5032, #5033, #5072 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4960 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #5034 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5061 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #4966, #5041, #5060 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4969 `Ba <- (Ca<=2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4977 `Ba <- (Ca<=2, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #5080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #5004 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5045 `Ba <- (Al<=0.2, Ca<=2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #5015, #5021, #5048 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #5023 `Ba <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #5024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5027 `Ba <- (Al<=0.1, ID<=6, Mg<=0.6) [RHS<=1]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5090 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #5124, #5213, #5249 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5091 `Ba <- (Al<=0, ID<=6, Na<=0.5) [RHS<=0]` | #5127, #5149, #5244, #5266 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5093 `Ba <- (Al<=0.3, ID<=2, Na<=0) [RHS<=0]` | #5096, #5104, #5125, #5126, #5129, #5134, #5143, #5170, #5171, #5175, #5176, #5184, #5185, #5231, #5250, #5251, #5253, #5254, #5255, #5257, #5263 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5094 `Ba <- (Al<=0.3, ID<=6, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5135, #5137, #5146, #5167, #5168, #5169, #5207, #5209, #5248 | sbilanciata × 9 |
| RHS=Ba, soglia 0 | #5097 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #5222, #5230, #5232 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5223 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #5098, #5100, #5101, #5102, #5103, #5114, #5115, #5118, #5119, #5120, #5121, #5122, #5123, #5128, #5131, #5132, #5133, #5136, #5139, #5140, #5148, #5152, #5155, #5160, #5161, #5162, #5164, #5165, #5174, #5178, #5179, #5180, #5188, #5190, #5191, #5192, #5193, #5194, #5195, #5196, #5205, #5210, #5211, #5214, #5216, #5217, #5220, #5224, #5225, #5233, #5236, #5237, #5238, #5239, #5264, #5265, #5274 | condizione ridondante × 57 |
| RHS=Ba, soglia 0 | #5099 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #5163 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5258 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #5105, #5144, #5145, #5215, #5261, #5269 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5106 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #5158 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5109 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.2) [RHS<=0]` | #5116, #5157, #5183, #5197, #5201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5204 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.6, Na<=0) [RHS<=0]` | #5110, #5228, #5246 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #5111 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #5112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5113 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #5186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5138 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #5212 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5141 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5142, #5272 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5218 `Ba <- (Al<=0.3, ID<=2, K<=0.6, Si<=0.1) [RHS<=0]` | #5147, #5208, #5271 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5226 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #5151, #5153, #5166, #5234, #5235 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5156 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #5182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5177, #5262 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5203 `Ba <- (Al<=0.1, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #5181, #5221, #5273 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5189 `Ba <- (Al<=0.2, Mg<=0.6, Si<=0, Type<=1) [RHS<=0]` | #5202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5206 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0) [RHS<=0]` | #5227, #5247 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5219 `Ba <- (Al<=0, ID<=6, K<=0.6, Si<=0.6) [RHS<=0]` | #5268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5242 `Ba <- (Al<=0, ID<=6, K<=0.3) [RHS<=0]` | #5240, #5245 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5243 `Ba <- (Al<=0.1, ID<=6, K<=0) [RHS<=0]` | #5241, #5270 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #5252 `Ba <- (Al<=0.3, ID<=6, Na<=0.3, Si<=0.1) [RHS<=0]` | #5259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5282 `Fe <- (Ba<=6) [RHS<=1]` | #5278, #5280, #5281, #5284 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5289 `Fe <- (Al<=0.6, ID<=4, Na<=0.5) [RHS<=0]` | #5286, #5432 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5359 `Fe <- (ID<=5, K<=0.6, Na<=0.3) [RHS<=0]` | #5288, #5431 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5290 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #5366, #5370 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5291 `Fe <- (Al<=0.6, Na<=0.4, Si<=0.4) [RHS<=0]` | #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5292 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #5293, #5368, #5385 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5296 `Fe <- (Al<=0.2, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5307, #5312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5297 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #5350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5338 `Fe <- (Al<=0.6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5302, #5317, #5332, #5395 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5396 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #5303, #5316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5304 `Fe <- (ID<=6, K<=0.3, Si<=0.6) [RHS<=0]` | #5376, #5377 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5313, #5336, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #5330, #5337 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #5331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5409 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #5320, #5352, #5421 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5423 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #5322, #5405 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5327 `Fe <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5365, #5407 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5374, #5378 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5341 `Fe <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=0]` | #5348, #5392 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5435 `Fe <- (Na<=0, Si<=0.6, Type<=1) [RHS<=0]` | #5342, #5367, #5387 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5343, #5364, #5382, #5391, #5425 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #5346 `Fe <- (ID<=6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5360, #5383 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5351 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #5406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5353, #5422 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5354 `Fe <- (ID<=6, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #5355 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5411 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #5358 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5371 `Fe <- (Ca<=2, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #5369, #5386 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5375 `Fe <- (Ca<=2, ID<=4, K<=0.6) [RHS<=0]` | #5379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5381 `Fe <- (Al<=0.2, Mg<=0.6, Type<=1) [RHS<=0]` | #5420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5393 `Fe <- (Al<=0.5, ID<=6, Mg<=0.5) [RHS<=0]` | #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5418 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #5429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5447 `Type <- (Ba<=6) [RHS<=6]` | #5442, #5444, #5445, #5446 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 5 | #5459 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #5449, #5451, #5457, #5462 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5546 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #5492, #5494, #5502, #5515, #5517, #5530, #5536, #5540, #5547 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5508 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #5534 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5516 `Type <- (Al<=0, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=2]` | #5535, #5537 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #5524 `Type <- (K<=0, Mg<=0, Na<=0) [RHS<=2]` | #5521, #5549, #5552 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #5582 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #5553, #5556 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #5592 `Type <- (Ca<=2, ID<=6, Na<=0.5) [RHS<=1]` | #5555, #5559, #5566 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #5558 `Type <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5565, #5591 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560, #5586, #5594, #5596 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5561 `Type <- (ID<=2, Si<=0.6) [RHS<=1]` | #5577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5562 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #5573, #5579 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5568 `Type <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5585, #5595 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5578 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #5571 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5575 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #5593 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5599, #5721 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5602 `Type <- (ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0]` | #5621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5604 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #5617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5606 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #5619, #5749 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #5607 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #5620, #5679, #5750, #5755 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5647 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.6) [RHS<=0]` | #5608, #5610, #5660, #5701, #5711 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5609 `Type <- (Al<=0.4, ID<=6, K<=0, Mg<=0.2, Si<=0.1) [RHS<=0]` | #5714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5736 `Type <- (Al<=0.6, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #5613, #5659, #5742 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5616 `Type <- (ID<=1, K<=0.6, Na<=0.6) [RHS<=0]` | #5633, #5747 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5618 `Type <- (ID<=2, K<=0, Na<=0.6) [RHS<=0]` | #5726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5732 `Type <- (Al<=0.6, ID<=1, K<=0.4, Mg<=0.6) [RHS<=0]` | #5623, #5697, #5703 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5624 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #5708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5629 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.6) [RHS<=0]` | #5628, #5651, #5652, #5724 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5634 `Type <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0]` | #5751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5636 `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=0.6) [RHS<=0]` | #5650, #5758 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5637 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #5642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5638 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.6) [RHS<=0]` | #5653, #5759 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #5639 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #5664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5643 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #5739 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5648 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5649 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=0.6) [RHS<=0]` | #5692 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5654 `Type <- (ID<=6, K<=0, Mg<=0, Na<=0.6) [RHS<=0]` | #5675, #5688, #5689, #5691 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5657 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #5662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5661 `Type <- (ID<=6, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #5700 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5702 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5677 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #5690 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5738 `Type <- (Al<=0.2, ID<=6, K<=0, Mg<=0.2) [RHS<=0]` | #5712 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5745 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #5715 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5722 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #5723, #5733, #5734, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #5725 `Type <- (Ca<=1, ID<=6, K<=0, Mg<=0) [RHS<=0]` | #5740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5752 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4672 | `Ba <- (Al<=0.6) [RHS<=3]` | 2120 |
| 4677 | `Ba <- (RI<=0.6) [RHS<=3]` | 3705 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 63.32%; il minimo è 63.32%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3426 regole riduce il termine quadratico di circa **2.8 volte** ((5763/3426)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1941 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_1/soglia_6/rfd_potate_glass_107_1_soglia_6.csv`
