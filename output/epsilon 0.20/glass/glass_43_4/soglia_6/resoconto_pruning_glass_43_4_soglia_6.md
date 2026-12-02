# Potatura semantica delle RFD — glass_43_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_43_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3892 |
| RFD rimosse | 1871 |
| Riduzione | 32.5% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3892 |
| Cluster con più di una RFD | 719 |
| Cluster da una sola RFD | 3173 |
| RFD con donor set vuoto (non fuse) | 2645 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.19x |

## Lettura del risultato

La riduzione è 32.5% (1871 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 719 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 6 regole; rappresentante scelta: #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3275 | `Ca <- (Ba<=0, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | 5 | 158 | 0.4759 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3414 | `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | 4 | 165 | 0.4747 | 0.0000 | **rappresentante** |

La regola #3275 ha 5 attributi LHS contro 4 di #3414, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 10 regole; rappresentante scelta: #4020 `Ca <- (ID<=1, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4020 | `Ca <- (ID<=1, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | 4 | 5 | 0.3667 | 0.0000 | **rappresentante** |
| 4118 | `Ca <- (ID<=1, K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | 4 | 6 | 1.5000 | 0.1667 | sbilanciata (somma distanze 1.5000 contro 0.3667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4020 ha la somma di distanze minima (0.3667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4118 (1.5000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.6 | #92 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #104 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #112 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #117 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #191 `Mg <- (ID<=1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #118 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #119, #129, #135, #185, #196, #199 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #131 `Mg <- (Ca<=2, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #132 `Mg <- (ID<=1, K<=0, Na<=0.6, Si<=0.6) [RHS<=0.5]` | #139, #153 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #136 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #174 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #140 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1) [RHS<=0.5]` | #141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #159 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #171 `Mg <- (Al<=0.6, ID<=2, K<=0, Na<=0.6, Si<=0.5) [RHS<=0.5]` | #173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #220 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #228 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #222, #229, #240 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #235 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #245 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #261 `Mg <- (ID<=2, K<=0, Si<=0.1) [RHS<=0.3]` | #268, #301, #307 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #298 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #305 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #267, #295, #299, #320 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #322 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #269, #302, #303, #316 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275, #276, #291 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #296 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #384 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #326, #327, #328 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #370 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #357, #358, #368, #369, #374, #394 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #558 `Al <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.6]` | #473, #560, #567 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #652 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #474, #527, #530, #559, #562, #568 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #526 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #479 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #590 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #494, #501, #522 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #495, #500, #523, #524, #613, #688 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #503 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #606, #647, #714 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #564 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #505, #646, #668, #713 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #653, #673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #608 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #507, #509, #610, #654, #674, #676 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #660, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #520 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #548, #549, #555, #693 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #532 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #669, #687, #712 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #544 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.6]` | #547, #623, #701 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #574 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #622, #690 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #576 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #612 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #595 `Al <- (Ba<=0, Ca<=3, ID<=6, Mg<=0.6, Na<=0, Type<=0) [RHS<=0.6]` | #705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #615, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #677 `Al <- (Ba<=0, ID<=6, Mg<=0, Na<=0.5, Si<=0.5) [RHS<=0.6]` | #694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #797 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #719, #811 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #795 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1, Si<=0, Type<=0) [RHS<=0.5]` | #720 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #745, #774 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #759, #812, #862, #867, #877, #880 | condizione ridondante × 6 |
| RHS=Al, soglia 0.5 | #748 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Si<=0.1) [RHS<=0.5]` | #851, #913 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #756 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #773 `Al <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #823, #904 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #903 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #830, #831, #884 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #854 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Mg<=0.1, Si<=0.4) [RHS<=0.5]` | #911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1168 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1175, #1181 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1204 `Si <- (Al<=0.1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1205, #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1237, #1247, #1269 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1238 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.2, Na<=0.3) [RHS<=0.5]` | #1252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1366 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1584, #1688, #1689 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1367 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #1407, #1496, #1540, #1644 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1418 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1896 `K <- (Ca<=2, ID<=2, Na<=0.4) [RHS<=0.6]` | #1369, #1740, #1897 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1405 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #1371, #1525 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1434, #1527, #1531, #1539, #1646, #1693, #1696, #1769 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1373 `K <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1528, #1745 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1374, #1532 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1375, #1376, #1379, #1530, #1542, #1543, #1560, #1615, #1617, #1619, #1642, #1643, #1648, #1650, #1654, #1694, #1695, #1699, #1771, #1890, #1891 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1652 `K <- (Al<=0.6, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1378, #1889 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1662 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1380, #1480, #1710, #1716 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426, #1814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1708 `K <- (Ca<=1, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1382, #1429, #1431, #1775 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1383 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #1819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1384, #1401, #1420, #1421, #1717, #1736, #1755, #1764, #1820 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1385 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1387, #1545, #1558, #1735, #1806, #1888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1388, #1811, #1828, #1836 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1390 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1393 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #1451, #1518, #1846, #1879 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1394 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1395, #1785 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1515 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1414, #1439, #1440, #1444, #1473, #1477, #1478, #1483, #1486, #1510, #1521, #1522, #1572, #1594, #1659, #1756, #1760, #1762, #1767, #1799, #1803, #1804, #1822, #1842, #1843, #1845, #1852, #1877, #1880 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.6 | #1403 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #1719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1564, #1720 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1408 `K <- (Ca<=1, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1499, #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1658 `K <- (Al<=0.5, Ca<=1, ID<=3, Si<=0.6) [RHS<=0.6]` | #1410, #1546 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1411 `K <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #1433, #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1412, #1491, #1666, #1825 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1413 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #1514, #1606, #1683, #1722 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1513 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1419, #1520, #1550, #1678, #1791, #1869 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422, #1425 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1424 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1428 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #1596, #1597, #1757 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1707 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1430 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1504 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #1432, #1495, #1529, #1641, #1645 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1574 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #1435 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1436 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #1682, #1776 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1441 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1624, #1874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1442 `K <- (Ca<=1, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1581, #1674, #1781, #1862, #1865 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1445, #1511, #1569, #1591, #1758, #1787 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1446 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1668, #1854, #1858, #1871 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1447 `K <- (Ca<=0, Mg<=0.4, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1450, #1455, #1712, #1718, #1815, #1818 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1456, #1503, #1607, #1608, #1630, #1669, #1730, #1855 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1631, #1675, #1863 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1457, #1684, #1731 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1458 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #1493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1494 `K <- (Al<=0.6, Ba<=0, ID<=1, Mg<=0.4) [RHS<=0.6]` | #1462, #1830 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1465 `K <- (Ba<=1, ID<=6, Si<=0) [RHS<=0.6]` | #1557, #1837, #1838 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1559, #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1470 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.6]` | #1793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1792 `K <- (Ca<=2, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #1471, #1580, #1582, #1782 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1677 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1475, #1866 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1592 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1476, #1554, #1576, #1578, #1579, #1590, #1593, #1796 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1761 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1479, #1583, #1589, #1603, #1636, #1783, #1794 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1571 `K <- (Al<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1600 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588, #1726 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1748 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #1489, #1665, #1744, #1833, #1835 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #1492 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #1801, #1802, #1831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1653 `K <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1497, #1884, #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1508 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1549, #1551, #1721, #1724, #1868 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1553, #1900 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1570, #1786 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1524 `K <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.6]` | #1892 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1533 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #1853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1711 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1535, #1841 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1536 `K <- (Al<=0.2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1647, #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1544 `K <- (Ca<=1, ID<=5, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1620, #1772, #1887 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1621, #1697, #1770 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1848 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1548, #1640, #1676, #1901 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1738 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #1562, #1706, #1816 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1817 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1565, #1705 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1575, #1595, #1779, #1795 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1670 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1577, #1780, #1859 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1850 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #1601, #1629, #1784 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1715 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #1602, #1637, #1638, #1732, #1766 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1613 `K <- (Ba<=1, ID<=3, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1812 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1618, #1622 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1657 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=0.6) [RHS<=0.6]` | #1623 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1671, #1856 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1634 `K <- (Ba<=1, Mg<=0.2, Na<=0.4, Si<=0) [RHS<=0.6]` | #1635, #1686, #1765, #1844, #1875, #1878, #1883 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1789 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #1655, #1778 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1656 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #1727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1661 `K <- (Ca<=0, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1681, #1709, #1737, #1847 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1667 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1673 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1691 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1690, #1746 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1788 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1723, #1725 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1747 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #1824, #1829 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1805 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #1807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1918, #1939, #1970, #1973, #1975, #1991, #2031, #2038, #2048 | condizione ridondante × 9 |
| RHS=K, soglia 0.5 | #1903 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #1909, #1941, #1968, #1981, #2039, #2049 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #1904 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #1979, #2008 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1930, #2050 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1944 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.5]` | #1907, #1928, #1956, #1969, #1977, #1983, #2040, #2041, #2054 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #1927 `K <- (Al<=0.1, Ba<=0, ID<=6, Mg<=0.6, Na<=0.2) [RHS<=0.5]` | #1908, #1978, #1989, #2021 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1926, #1972 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1921 `K <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0) [RHS<=0.5]` | #1925, #1943, #1974, #1976 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1992 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #1940, #1996, #2020, #2029, #2032, #2043 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2055 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #2090, #2131, #2145, #2189, #2192 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #2056 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #2057, #2112, #2123, #2184, #2188 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2196 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2066, #2190 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2070 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2127, #2150, #2178 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #2201 `K <- (Al<=0, ID<=3, Na<=0.5) [RHS<=0.3]` | #2228, #2229, #2237, #2242, #2245, #2291, #2300, #2303 | condizione ridondante × 8 |
| RHS=K, soglia 0.3 | #2202 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #2212, #2225 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2220, #2221, #2244, #2283, #2284, #2290, #2293, #2294, #2299 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #2216 `K <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #2230, #2264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2304 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #2362, #2386, #2387, #2457, #2465 | condizione ridondante × 5 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2311, #2331, #2442, #2445, #2449, #2459 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2372 `K <- (Ca<=2, ID<=6, Na<=0, Si<=0.3, Type<=0) [RHS<=0.2]` | #2466, #2469, #2470 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #2515 `K <- (Ca<=2, ID<=1, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #2549, #2564, #2573 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2656, #2681 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2686, #2699, #2700 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #2636 `Ca <- (Mg<=0.6, Na<=0.3) [RHS<=6]` | #2677 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2640 `Ca <- (Al<=0.6, K<=0.3, Si<=0.2) [RHS<=6]` | #2652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2641 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #2643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2645 `Ca <- (ID<=6, K<=0.5, Si<=0.6) [RHS<=6]` | #2698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2646 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #2653, #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #2650 `Ca <- (Al<=0.2, Ba<=0, Si<=0.6) [RHS<=6]` | #2657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2651 `Ca <- (ID<=4, Na<=0.6) [RHS<=6]` | #2659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2668 `Ca <- (Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2688 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2670 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.6) [RHS<=6]` | #2683, #2692 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2676 `Ca <- (Al<=0.5, Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2684 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.6) [RHS<=6]` | #2685, #2695, #2696 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2701 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #2809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2807 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #2703, #2812 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2804 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #2704, #2777 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2708 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2709 `Ca <- (Al<=0, Na<=0.6, Si<=0.6) [RHS<=5]` | #2741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2781 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #2713, #2726, #2780, #2782 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2779, #2823 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2717 `Ca <- (Mg<=0.6, Na<=0) [RHS<=5]` | #2753, #2756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2722 `Ca <- (Al<=0.3, K<=0, Si<=0.6) [RHS<=5]` | #2773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2796 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2723, #2755, #2788, #2801 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2724 `Ca <- (Mg<=0.6, Si<=0.5, Type<=2) [RHS<=5]` | #2768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2725, #2826 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2750 `Ca <- (ID<=6, K<=0.1) [RHS<=5]` | #2727 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2728 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #2746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2730, #2789 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786, #2790 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2787, #2791 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2819 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #2733, #2740, #2792 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2736 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #2774 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2742 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #2738 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2743 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #2771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2776 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2758, #2799, #2827 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2763 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #2785 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2765 `Ca <- (Al<=0.4, ID<=6, Si<=0.5) [RHS<=5]` | #2764, #2766 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2793, #2803 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2802 `Ca <- (K<=0.6, Na<=0.4, Si<=0.4) [RHS<=5]` | #2828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2808 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #2815 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2810 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #2816 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2832 `Ca <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=4]` | #2908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2874 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #2834, #2918, #2944 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2836 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2841 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2837 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.2) [RHS<=4]` | #2894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2845, #2870, #2912, #2913, #2924, #2928, #2936, #2937 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #2864 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #2840, #2876, #2910, #2915 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2906, #2922 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #2873 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #2844, #2853, #2896, #2916, #2917, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2846 `Ca <- (Al<=0.1, K<=0.2, Na<=0.6, Si<=0.4) [RHS<=4]` | #2877, #2903 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2847 `Ca <- (Al<=0.2, K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2857, #2883 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2850, #2879, #2923 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2919 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2851 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2852 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2861 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #2856, #2900, #2914, #2939 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2858 `Ca <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=4]` | #2872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2867 `Ca <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2905, #2907, #2925, #2931 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #2878 `Ca <- (Al<=0.5, K<=0.5, Na<=0.6, Si<=0.3, Type<=0) [RHS<=4]` | #2880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2897 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=4) [RHS<=4]` | #2881, #2926 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2882 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #2893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2884 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #2885, #2940 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2938 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2952 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #2948, #2950, #3115 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2949 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2951, #3159 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2953, #2974, #3113, #3116, #3184 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #2962, #3056, #3197 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #2957 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.1) [RHS<=3]` | #2960, #3118, #3176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2959 `Ca <- (Al<=0.1, Mg<=0.6, Na<=0.6) [RHS<=3]` | #2980, #3144 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2963 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3092, #3162 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2966 `Ca <- (ID<=3, K<=0.6, Si<=0.3) [RHS<=3]` | #3104 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2967 `Ca <- (ID<=6, K<=0.5, Si<=0.2) [RHS<=3]` | #3011, #3102 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2971 `Ca <- (Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #2992 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3062 `Ca <- (Al<=0, Mg<=0.6, Si<=0.6) [RHS<=3]` | #2972, #3186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3077 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #2973, #3200 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3161 `Ca <- (Ba<=0, K<=0.2, Mg<=0.6, Na<=0.4) [RHS<=3]` | #2975 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #2977, #3111, #3112 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3198 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #2978 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2979 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #2982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #2983, #3045, #3170 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2985 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.5) [RHS<=3]` | #2984, #2986, #3069 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2987 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #3122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3033 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #2990 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3039 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Si<=0.5) [RHS<=3]` | #2991 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #2994, #3049 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2996 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #3070 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3147 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #2997, #3028 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3002 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #2999, #3003, #3074, #3150 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3004, #3127, #3130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3005 `Ca <- (Al<=0.6, ID<=6, K<=0.1, Na<=0.6) [RHS<=3]` | #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3008 `Ca <- (Al<=0.1, ID<=6, K<=0.2, Na<=0.6) [RHS<=3]` | #3093, #3163, #3193 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #3195 `Ca <- (ID<=6, Na<=0.3, Si<=0.5) [RHS<=3]` | #3012, #3013, #3105 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3153 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #3014 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3017, #3134 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3020 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #3018, #3023, #3024, #3025, #3125 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3126 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3019, #3190 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3022 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #3040, #3178 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3064 `Ca <- (Al<=0.3, K<=0.6, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3029, #3030 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3036 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=1) [RHS<=3]` | #3032, #3085, #3206, #3207 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #3037 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Si<=0.3) [RHS<=3]` | #3179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3043 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.1) [RHS<=3]` | #3041, #3096, #3148, #3151 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3042 `Ca <- (K<=0.6, Mg<=0.6, Na<=0) [RHS<=3]` | #3100, #3209 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3185 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.6) [RHS<=3]` | #3044, #3106, #3114, #3183, #3205 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3046, #3047, #3075, #3076, #3078, #3082, #3084, #3110, #3117, #3181 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #3154 `Ca <- (Ba<=0, K<=0.4, Mg<=0.6, Si<=0.1) [RHS<=3]` | #3048, #3050 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3073, #3142 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3063 `Ca <- (Al<=0.3, K<=0.6, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3131 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3065, #3189 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3124 `Ca <- (Al<=0.2, Na<=0.6, Si<=0.5, Type<=0) [RHS<=3]` | #3066, #3191 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3141 `Ca <- (Al<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3067 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3128 `Ca <- (Al<=0.5, Na<=0, Si<=0.5, Type<=1) [RHS<=3]` | #3068 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3119 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #3072 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3079 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3080 `Ca <- (ID<=6, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3101 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3094 `Ca <- (Al<=0.2, ID<=6, Si<=0.5, Type<=0) [RHS<=3]` | #3164, #3165 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3095 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #3166, #3167 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3098 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #3157 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3107 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3168, #3169, #3171 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3173 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3132, #3139 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3160 `Ca <- (Ba<=0, K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3307, #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3222 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3495 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3223 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3227 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3329, #3365 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3596 `Ca <- (Al<=0.6, ID<=6, K<=0.1, Si<=0.3) [RHS<=2]` | #3228 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3235 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #3366, #3499 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3397 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237, #3269, #3354 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3620 `Ca <- (Ba<=0, ID<=6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3240, #3403, #3550, #3622 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3284, #3346, #3450, #3456, #3457, #3483 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3417 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3244, #3245, #3388, #3453, #3561, #3576, #3608 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3249, #3279, #3281, #3291, #3337, #3338, #3452, #3466, #3529 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #3251 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #3345, #3423 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3255 `Ca <- (ID<=6, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #3559 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3348 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #3257, #3445 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3350 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3258, #3444, #3509 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3261, #3273, #3384, #3437, #3491, #3493, #3551 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3263 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3600 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3265, #3325, #3427, #3575 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3438 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #3266, #3556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3543 `Ca <- (ID<=6, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #3270, #3372, #3392, #3406, #3407, #3545, #3623, #3624 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3481 `Ca <- (Al<=0.1, ID<=6, K<=0.2, Na<=0.3) [RHS<=2]` | #3271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3548 `Ca <- (ID<=6, K<=0.6, Na<=0.2, Si<=0.3) [RHS<=2]` | #3272, #3297, #3476 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3441, #3492, #3494, #3497 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #3290 `Ca <- (Al<=0.6, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #3280, #3628 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3283 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #3286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3288 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #3293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3389 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3289 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3467 `Ca <- (K<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #3292 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3520 `Ca <- (Al<=0.6, ID<=1, Si<=0.4) [RHS<=2]` | #3295, #3301, #3368, #3405, #3522, #3538, #3586, #3589 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3298 `Ca <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.6) [RHS<=2]` | #3369 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3299, #3630 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3305 `Ca <- (Al<=0.6, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #3300 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3302 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #3401, #3593 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3500 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #3304, #3323, #3544, #3594 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3377 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3306, #3381, #3531 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3562 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3309, #3528 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3310, #3569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3566 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #3311 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3312, #3360, #3375, #3378, #3383, #3498, #3564, #3570, #3571, #3610 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #3607 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #3315, #3508, #3605 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3319 `Ca <- (Ba<=1, Fe<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3321 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3524 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=2]` | #3322, #3523, #3526, #3527, #3530 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328, #3558 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3330, #3532 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3332 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.1, Na<=0.6, Type<=2) [RHS<=2]` | #3496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3560 `Ca <- (Al<=0.6, Mg<=0, Na<=0.6, Type<=0) [RHS<=2]` | #3333, #3431 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3334 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3335, #3533 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3347 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3435, #3443, #3553, #3557 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3361 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3370, #3501, #3590 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3371 `Ca <- (Ba<=0, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #3461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3373 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3472 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3376 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=2]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3386 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #3580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3387 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3474 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3393 `Ca <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3394 `Ca <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.3) [RHS<=2]` | #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3396, #3542 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3402 `Ca <- (Al<=0.1, ID<=4, Na<=0.3, Si<=0.6) [RHS<=2]` | #3404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3408 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #3436, #3554 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3505 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #3424, #3587, #3601 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3588 `Ca <- (Ba<=0, K<=0.4, Mg<=0, Si<=0.1) [RHS<=2]` | #3426 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3430 `Ca <- (ID<=6, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3439 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #3440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3448 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #3617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3455 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #3459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3625 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3473, #3507, #3511, #3555, #3626 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3521 `Ca <- (Al<=0.1, ID<=3, Si<=0.6) [RHS<=2]` | #3480 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3484 `Ca <- (Ba<=0, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #3488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3565 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3568 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.6, Type<=0) [RHS<=2]` | #3578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3629 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3584 `Ca <- (Al<=0.2, ID<=6, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3585 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3633, #3641, #3691, #3692, #3730, #3741, #3743, #3790, #3967, #3993, #3997, #3999, #4126, #4200, #4207 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #3635 `Ca <- (Al<=0.4, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3636, #3703 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3647 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3637, #3648, #3704, #3707, #3793, #3817, #3818, #3819, #3822, #3974 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3638, #3705, #3792, #3802, #3970, #4162 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3796 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3639 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4205 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #3640, #3748 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3642 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3643, #3706, #3791, #3815, #3968 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3644 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4007 `Ca <- (Al<=0.2, ID<=6, Na<=0.2, Si<=0.1) [RHS<=1]` | #3645, #3733, #3825, #3826, #3955, #3969, #4009, #4203, #4204 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3646 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=1]` | #3981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3649 `Ca <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #3828, #3963 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3785, #3925, #3927, #4046, #4089, #4150, #4179, #4234, #4241, #4268, #4270 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #3654 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1]` | #3919, #3921 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3661 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3676 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3664 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=1]` | #4194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3666 `Ca <- (Al<=0.6, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3684, #3980 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3667 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.1, Si<=0.3) [RHS<=1]` | #3977, #4193 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3668 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0, Si<=0.3) [RHS<=1]` | #3751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3669 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3677, #3679, #4073 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4124 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]` | #3670, #3693, #3976, #4076, #4127, #4195 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3671 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3674, #4031 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3698 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3678, #3747, #4010, #4075, #4080 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3680 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3682, #3683, #3788 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3979 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=1]` | #3681 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3770 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #3686, #3772, #3774, #3776, #3783, #3784, #4225 | sbilanciata × 5; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4221 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3687, #4185 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3688 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4017 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #3690, #3709, #3768, #3775, #3988 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3695 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3799, #4023, #4164 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3696 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3800, #4008, #4166, #4265 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #3699 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #3732 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3949 `Ca <- (ID<=6, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3954, #3956 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3715 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #4181 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3935 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.5) [RHS<=1]` | #3719, #3990 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3720 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3721, #3758, #3771, #3777, #4015, #4084 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3723 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3722, #3848, #3851 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3724 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3725 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #3854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3942 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #3836, #3869, #4069, #4070, #4176, #4177, #4178, #4269 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #4000 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.6) [RHS<=1]` | #3731, #4003, #4168, #4170, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3735 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #4141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4011 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #3736 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4210 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #3737, #3738, #4140 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4206 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #3739 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4199 `Ca <- (Al<=0.3, ID<=6, K<=0, Si<=0.3) [RHS<=1]` | #3740 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4020 `Ca <- (ID<=1, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3749, #3833, #3960, #4118, #4167, #4202, #4213, #4214, #4260 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4255 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3750, #3918 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3874 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3752, #3880 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3754 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #3753, #3876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3878 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3755, #3906 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4148 `Ca <- (K<=0.1, Mg<=0.6, Na<=0, Type<=0) [RHS<=1]` | #3756, #3881, #3902, #3903, #3904, #4229 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #3759 `Ca <- (Ba<=0, K<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #4104, #4183, #4230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3762 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3763, #3766, #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #4012 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #3765, #4060, #4218 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3773 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #4219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3928 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #3786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3971 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3794, #3964 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #4028, #4081 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3803 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #3965 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3805 `Ca <- (ID<=6, K<=0.6, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #3959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3806 `Ca <- (ID<=6, K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3810 `Ca <- (Al<=0.6, ID<=6, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4134 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3813, #3827 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3821 `Ca <- (Al<=0.6, ID<=4, K<=0.6, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3814, #3823, #3958 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4119 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #3816, #4209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3985 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #3834, #3844, #4068, #4236, #4257 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3835 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4105 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837, #4267 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3884, #3889 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3842, #3885 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3843 `Ca <- (Al<=0.1, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.5) [RHS<=1]` | #4232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3846 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Na<=0.2, Si<=0.3) [RHS<=1]` | #3862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3847 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #3864, #3865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3937 `Ca <- (Al<=0.6, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #3855, #3868, #4049, #4066 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #4057 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3857, #3860, #3866, #4064, #4172 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3858 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #3861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4061 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #3859, #4274 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3863 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #4063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3872, #3922, #4130 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4258 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #3873, #4226, #4237 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3875 `Ca <- (Al<=0.3, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #3912 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4254 `Ca <- (Al<=0.6, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #3879, #3901 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #3882, #4044 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3894 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.5) [RHS<=1]` | #3886, #3888 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3896 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.6, Si<=0.2) [RHS<=1]` | #4071, #4261 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3897 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #4072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3908, #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3909 `Ca <- (K<=0.6, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #3910, #4215 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4154 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3913, #4278 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4277 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3914, #3915 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3938 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #4272 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3943 `Ca <- (Fe<=0, ID<=1, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3946 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3950 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3951 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4022 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3952, #4030, #4163 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3966 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=1]` | #3982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #3972, #4192 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4047, #4067 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #4041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4038 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Si<=0.4) [RHS<=1]` | #4039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4045 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #4224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4048 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #4054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4050 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=1]` | #4175 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4052 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=1]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4173 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4062 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #4129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4077 `Ca <- (Al<=0.5, Ba<=0, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #4114 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4079 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #4116, #4142 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4086 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4090 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #4156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4103 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=1]` | #4106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4128 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #4266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4131 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4174 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4151 `Ca <- (Al<=0.1, K<=0.6, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #4271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4152 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1]` | #4153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4182 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #4184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4196 `Ca <- (Al<=0.1, ID<=3, K<=0.6, Si<=0.6) [RHS<=1]` | #4212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4222 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4245 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #4247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4275 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4653 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #4288, #4311, #4316, #4323, #4324, #4326, #4330, #4361, #4401, #4409, #4460, #4478, #4637, #4656 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4290 `Ca <- (Al<=0.3, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #4297, #4312, #4604, #4626, #4640, #4644 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #4334 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4309, #4317, #4336, #4349, #4382, #4433 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4635 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0]` | #4325, #4579 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4332 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4333, #4357, #4359, #4365, #4366, #4374, #4380, #4385, #4389, #4395, #4397, #4403, #4404, #4406, #4411, #4412, #4414, #4422, #4423, #4427, #4438, #4439, #4465, #4468, #4472, #4475, #4480, #4490, #4493, #4495, #4527, #4528, #4529, #4530, #4532, #4568, #4570, #4571, #4580, #4581, #4582, #4593, #4601, #4602, #4619, #4620, #4623, #4628, #4629, #4633, #4668, #4669 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 0 | #4373 `Ca <- (Al<=0.6, ID<=2, K<=0, Mg<=0.1, Na<=0.6) [RHS<=0]` | #4467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4375 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4383, #4424 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4627 `Ca <- (Al<=0.2, ID<=1, K<=0, Si<=0.6) [RHS<=0]` | #4379, #4396, #4405, #4466, #4476 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #4410 `Ca <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #4443, #4455, #4470, #4606, #4624, #4625 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4452 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #4440, #4453 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4473 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4445, #4522, #4610, #4670 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4477 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #4446 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4617 `Ca <- (ID<=3, K<=0.5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #4447 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4603 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #4448, #4449, #4575, #4577, #4578, #4618 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4488 `Ca <- (Al<=0.2, ID<=6, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #4454, #4501, #4609 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4481 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4484, #4621 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4646 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #4497, #4509, #4647 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4503 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4510 `Ca <- (Al<=0, Mg<=0, Na<=0.3, Si<=0.2, Type<=1) [RHS<=0]` | #4538, #4547, #4562, #4665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4666 `Ca <- (Al<=0.1, K<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0]` | #4537, #4546, #4559 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4539 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #4565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4540 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4558 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #4564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4567 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #4584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4677 `Ba <- (RI<=0.6) [RHS<=3]` | #4674, #4676, #4678, #4680 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4681 `Ba <- (Al<=0.6, ID<=6, Na<=0.6) [RHS<=2]` | #4819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4682 `Ba <- (Ca<=0, Si<=0.6) [RHS<=2]` | #4685, #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #4684 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4717, #4719, #4736, #4781, #4788, #4793, #4809 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4686 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.6) [RHS<=2]` | #4720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4687 `Ba <- (Al<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #4750 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4813 `Ba <- (Al<=0.2, Na<=0) [RHS<=2]` | #4688, #4803, #4821 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4690 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4702, #4745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #4691 `Ba <- (Al<=0.2, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4792 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692, #4782 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4694, #4743 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4695 `Ba <- (Al<=0.2, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4742, #4748, #4755 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4758 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4703 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4734 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #4705 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4732 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.6) [RHS<=2]` | #4707, #4738, #4764 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4710 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4806 `Ba <- (Ca<=3, K<=0.2, Si<=0.6) [RHS<=2]` | #4711, #4807 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4714 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #4727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4765 `Ba <- (Ca<=2, ID<=6, Si<=0.6) [RHS<=2]` | #4726, #4790 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4783 `Ba <- (Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4737, #4808, #4811 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4740 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #4776, #4777, #4778 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4741 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #4763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4805 `Ba <- (Ca<=2, Na<=0.4, Si<=0.5) [RHS<=2]` | #4747, #4789 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4754 `Ba <- (Al<=0.5, Ca<=2, Si<=0.6, Type<=3) [RHS<=2]` | #4812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4799 `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]` | #4759, #4774, #4796 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4760 `Ba <- (Al<=0.1, Ca<=4, K<=0.1) [RHS<=2]` | #4773 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4767 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=2]` | #4779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4785, #4786 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4798 `Ba <- (Al<=0, Ca<=3, Type<=3) [RHS<=2]` | #4775 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #4826, #4827, #4927, #4941, #5064, #5078 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4832, #4886, #4900, #4908, #4994, #5043 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4852, #4853, #4860, #4861, #4862, #4871, #4896, #4910, #4915, #4917, #4924, #4931, #4944, #4945, #4950, #4951, #4952, #4953, #4962, #4964, #4966, #5006, #5007, #5028, #5035, #5036, #5037, #5039, #5040, #5041, #5042, #5059, #5061 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4833, #4864 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4839 `Ba <- (Al<=0.6, Na<=0.1, Si<=0.4) [RHS<=1]` | #4868, #4898, #5051 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4841 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=1]` | #4869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4919 `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4842, #4920, #4922, #5080 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4844 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #5023, #5024, #5072 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4846 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #5021, #5045, #5048 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4901, #4903, #5046, #5087 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855, #4980 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4892 `Ba <- (Ca<=2, K<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4857, #4972, #4974 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #4865 `Ba <- (Ca<=2, Mg<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899, #4906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4872 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #4921 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #5073 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4977 `Ba <- (Ca<=2, ID<=6, Na<=0.5, Si<=0.6) [RHS<=1]` | #4888, #4978, #4979, #4981, #5018, #5019 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4889 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.6, Si<=0.1, Type<=1) [RHS<=1]` | #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4958, #4960, #4963, #5034 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #5056 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #4897, #4973 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5017, #5031 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4990 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4904 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4905 `Ba <- (ID<=6, K<=0.1, Mg<=0.6) [RHS<=1]` | #4926, #5065 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #4982, #5010 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #4975, #5005 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4969, #4998 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4918 `Ba <- (Al<=0.6, ID<=2, Mg<=0.6, Na<=0.6) [RHS<=1]` | #5079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4946 `Ba <- (K<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #4923, #4997 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4928 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #5038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #5077, #5085 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4940 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5083, #5084 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4948 `Ba <- (Al<=0.6, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4983, #5055 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #5009 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4956 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4957 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #5032, #5033 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4967 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #4989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4999 `Ba <- (Al<=0.4, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #5000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #5012, #5013, #5088 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5027 `Ba <- (Al<=0.1, ID<=6, Mg<=0.6) [RHS<=1]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5074 `Ba <- (Al<=0.6, Ca<=3, ID<=4, Na<=0.5) [RHS<=1]` | #5075, #5076 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5090 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #5092, #5102, #5105, #5109, #5114, #5116, #5123, #5124, #5136, #5138, #5148, #5152, #5155, #5157, #5172, #5177, #5183, #5197, #5201, #5212, #5213, #5215, #5216, #5217, #5243, #5249, #5256, #5262, #5272 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #5094 `Ba <- (Al<=0.3, ID<=6, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5135, #5146, #5167, #5169, #5207, #5209, #5248 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #5108 `Ba <- (Al<=0.1, K<=0.3, Na<=0.6, Si<=0.1) [RHS<=0]` | #5200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5110 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #5228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5137 `Ba <- (Al<=0.3, ID<=5, K<=0.6, Na<=0.6, Si<=0.1) [RHS<=0]` | #5168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5141 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5218 `Ba <- (Al<=0.3, ID<=2, K<=0.6, Si<=0.1) [RHS<=0]` | #5144, #5145, #5147, #5208, #5258, #5271 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5156 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #5182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5204 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.6, Na<=0) [RHS<=0]` | #5206, #5227, #5246, #5247 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #5252 `Ba <- (Al<=0.3, ID<=6, Na<=0.3, Si<=0.1) [RHS<=0]` | #5259, #5260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5261 `Ba <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5281 `Fe <- (RI<=0.6) [RHS<=1]` | #5278, #5280, #5282, #5284 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5288 `Fe <- (Al<=0.6, ID<=5, Na<=0.3) [RHS<=0]` | #5286, #5289 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5291 `Fe <- (Al<=0.6, Na<=0.4, Si<=0.4) [RHS<=0]` | #5292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5293 `Fe <- (Al<=0.4, Na<=0.6, Si<=0.4) [RHS<=0]` | #5368, #5385, #5390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5307 `Fe <- (Al<=0.2, Ca<=1, Na<=0.6) [RHS<=0]` | #5296, #5312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5299, #5314, #5330, #5337, #5364, #5382, #5391, #5404, #5425 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5342, #5367, #5387 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5317 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #5302, #5332, #5338 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5303 `Fe <- (Mg<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5304, #5360, #5383 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305, #5436 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5415 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #5311, #5366, #5370 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5313, #5336, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #5331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5409 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #5320, #5352, #5421 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5423 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #5322, #5363, #5405 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5343 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5327 `Fe <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5345, #5356 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5328 `Fe <- (Al<=0.2, Ca<=0, Si<=0.6) [RHS<=0]` | #5362, #5424 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5365 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5334 `Fe <- (Al<=0.5, ID<=6, Si<=0.1) [RHS<=0]` | #5346, #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5374, #5375, #5378, #5379 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5341 `Fe <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=0]` | #5348, #5392 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5344 `Fe <- (Ca<=0, K<=0.6, Si<=0.3, Type<=3) [RHS<=0]` | #5388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5351 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #5406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5353, #5422 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5354 `Fe <- (ID<=6, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5376, #5377, #5407, #5426 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #5355, #5413 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5411 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #5358 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5359 `Fe <- (ID<=5, K<=0.6, Na<=0.3) [RHS<=0]` | #5431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5371, #5386 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5381 `Fe <- (Al<=0.2, Mg<=0.6, Type<=1) [RHS<=0]` | #5420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5393 `Fe <- (Al<=0.5, ID<=6, Mg<=0.5) [RHS<=0]` | #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5430 `Fe <- (Ca<=1, ID<=5, Na<=0.6) [RHS<=0]` | #5432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5445 `Type <- (RI<=0.6) [RHS<=6]` | #5442, #5444, #5446, #5447 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #5449 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5451, #5457, #5459 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #5582 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #5553, #5558, #5565 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #5566 `Type <- (Ba<=1, ID<=6, Na<=0.5) [RHS<=1]` | #5555, #5559 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5556 `Type <- (Al<=0.6, Ca<=1, ID<=3) [RHS<=1]` | #5568, #5571, #5585 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560, #5586 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #5577 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #5561, #5581 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5562 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #5579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5591 `Type <- (Ca<=2, ID<=3, Na<=0.6) [RHS<=1]` | #5595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5592 `Type <- (Ca<=2, ID<=6, Na<=0.5) [RHS<=1]` | #5596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5599 `Type <- (ID<=1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5681, #5747 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5600 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #5627, #5636, #5650, #5752, #5756, #5757, #5758 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #5601 `Type <- (ID<=2, Mg<=0, Na<=0.6) [RHS<=0]` | #5655, #5702, #5761 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5602 `Type <- (ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0]` | #5630, #5638, #5653, #5680, #5755, #5759 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5603 `Type <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=0]` | #5616, #5633 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5605 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #5667, #5668, #5669 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5606 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #5619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5607 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #5620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5611, #5612 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5724 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #5613, #5659, #5690, #5736 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5621 `Type <- (ID<=2, K<=0.6, Na<=0.2) [RHS<=0]` | #5634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5623 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0]` | #5703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5637, #5651, #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5629 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.6) [RHS<=0]` | #5642, #5652, #5754 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5697, #5721, #5732 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5646 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #5658, #5666, #5707, #5709, #5717, #5719, #5744 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5657 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #5662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5665 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5677 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #5741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5704 `Type <- (Al<=0, ID<=5, K<=0.4, Si<=0.6) [RHS<=0]` | #5682, #5684, #5705, #5706, #5713 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5745 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #5715 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5276 | `Fe <- (Al<=0.6) [RHS<=1]` | 1017 |
| 5282 | `Fe <- (Ba<=6) [RHS<=1]` | 1435 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 72.88%; il minimo è 72.88%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3892 regole riduce il termine quadratico di circa **2.2 volte** ((5763/3892)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 2645 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_4/soglia_6/rfd_potate_glass_43_4_soglia_6.csv`
