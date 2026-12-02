# Potatura semantica delle RFD — glass_22_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_22_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1287 |
| RFD rimosse | 224 |
| Riduzione | 14.8% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1287 |
| Cluster con più di una RFD | 99 |
| Cluster da una sola RFD | 1188 |
| RFD con donor set vuoto (non fuse) | 1011 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.38x |

## Lettura del risultato

La riduzione è 14.8% (224 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 99 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 2 regole; rappresentante scelta: #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 517 | `Ca <- (K<=0.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=3]` | 4 | 14 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 569 | `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | 3 | 14 | 0.0000 | 0.0000 | **rappresentante** |

La regola #517 ha 4 attributi LHS contro 3 di #569, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 9 regole; rappresentante scelta: #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 595 | `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | 4 | 6 | 0.5000 | 0.0000 | **rappresentante** |
| 679 | `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | 4 | 5 | 1.2000 | 0.1667 | sbilanciata (somma distanze 1.2000 contro 0.5000) |
| 680 | `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=2]` | 4 | 5 | 1.4000 | 0.1667 | sbilanciata (somma distanze 1.4000 contro 0.5000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #595 ha la somma di distanze minima (0.5000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #680 (1.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.3 | #22 `Na <- (Al<=0, ID<=1, Si<=0.1) [RHS<=0.3]` | #12, #13, #14, #15, #16, #20 | condizione ridondante × 6 |
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #502 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=3]` | #499, #537, #538, #539, #577, #578 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #500 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #505, #530, #573 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #507 `Ca <- (Mg<=0.3, Si<=0.3, Type<=0) [RHS<=3]` | #510, #555, #558, #567, #579 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #551 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #509 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #517 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #544 `Ca <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=3]` | #518, #545, #547, #583 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #533 `Ca <- (Al<=0.2, Mg<=0.3, Si<=0.1) [RHS<=3]` | #574 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #542 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=3]` | #585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #543 `Ca <- (K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #587 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.3, Type<=1) [RHS<=3]` | #588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #594 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #630, #631, #632, #661, #679, #680, #698, #708 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #597 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1) [RHS<=2]` | #697 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #599 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #652 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #647, #649, #673, #684, #685, #686, #703, #719 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #716 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #607, #650, #659 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #610 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #611, #676 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #665 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #622, #670, #671, #672, #706, #707, #711, #712 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #688 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #623, #625, #626, #629 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #633 `Ca <- (ID<=3, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #634, #668, #702 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #692 `Ca <- (Al<=0.3, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=2]` | #701 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723, #854, #877 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #725 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #808 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #729 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #813, #814, #848 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #759, #788, #807, #824, #859, #860 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #736 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #818, #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #740 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #749 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #750, #751, #756, #794, #795, #796, #797, #798, #836 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #828 `Ca <- (K<=0.2, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #757, #778, #785, #842, #887 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #769 `Ca <- (ID<=2, K<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #782 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.3) [RHS<=1]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #791 `Ca <- (Al<=0.3, ID<=1, Si<=0.2) [RHS<=1]` | #783, #847, #850 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #784 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #789 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #820, #822 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #790, #864 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #805 `Ca <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #810, #857 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #809 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #865 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #978 `Ca <- (ID<=3, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #888, #980 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #985 `Ca <- (Al<=0.3, ID<=1, K<=0.3, Si<=0.1) [RHS<=0]` | #889, #893, #1029 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #988 `Ca <- (Al<=0.2, ID<=1, K<=0.3, Si<=0.2) [RHS<=0]` | #895 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1036, #1040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1043 `Ba <- (Ca<=0, Si<=0.3) [RHS<=2]` | #1061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #1066, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1065 `Ba <- (Na<=0.3, Si<=0) [RHS<=2]` | #1097 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1073 `Ba <- (K<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1075, #1089 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1096 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1114, #1207 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1115 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=1]` | #1142 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1145, #1187 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1158, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1139 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #1191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1147 `Ba <- (Al<=0, Ca<=1, Mg<=0.3) [RHS<=1]` | #1178, #1180 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1148 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.3) [RHS<=1]` | #1161, #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1218 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #1225, #1227, #1228, #1245, #1250, #1271, #1281, #1286, #1293 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1221, #1257, #1277, #1301 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1278 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.3) [RHS<=0]` | #1238 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1279 `Ba <- (Al<=0.3, ID<=2, K<=0.3, Si<=0.1) [RHS<=0]` | #1242, #1275, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1303 `Ba <- (Al<=0.1, Ca<=1, ID<=3, Si<=0.1) [RHS<=0]` | #1246 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1254 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=0]` | #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1260 `Ba <- (Al<=0.1, Ca<=1, K<=0, Mg<=0.3, Si<=0.3) [RHS<=0]` | #1302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312, #1315 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #1347 `Fe <- (ID<=3, K<=0.3) [RHS<=0]` | #1327, #1360 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1335 `Fe <- (ID<=3, Na<=0.1) [RHS<=0]` | #1364 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1337, #1359, #1372 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1380 `Type <- (Al<=0.3, Mg<=0, Na<=0) [RHS<=2]` | #1387, #1399, #1405, #1408, #1409, #1410, #1417, #1418, #1423, #1428, #1431 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #1397 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #1419 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1439, #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1447 `Type <- (ID<=3, Mg<=0.3) [RHS<=1]` | #1441, #1442 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1467, #1505 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1457 `Type <- (ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1461, #1501 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1459 `Type <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=0]` | #1460, #1500, #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1469 `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0]` | #1474, #1475, #1490, #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #1471 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #1493 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1483 `Type <- (Al<=0.3, Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1495 `Type <- (ID<=2, K<=0.3, Mg<=0) [RHS<=0]` | #1492, #1497 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1036 | `Ba <- (Ca<=3) [RHS<=3]` | 585 |
| 1042 | `Ba <- (Type<=3) [RHS<=3]` | 394 |

Copertura: Cov(A→B) = 62.00%, Cov(B→A) = 91.82%; il minimo è 62.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1287 regole riduce il termine quadratico di circa **1.4 volte** ((1511/1287)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1011 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_2/soglia_3/rfd_potate_glass_22_2_soglia_3.csv`
