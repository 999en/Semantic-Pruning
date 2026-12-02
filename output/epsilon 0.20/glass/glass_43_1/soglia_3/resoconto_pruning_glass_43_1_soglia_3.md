# Potatura semantica delle RFD — glass_43_1, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_43_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1290 |
| RFD rimosse | 221 |
| Riduzione | 14.6% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1290 |
| Cluster con più di una RFD | 106 |
| Cluster da una sola RFD | 1184 |
| RFD con donor set vuoto (non fuse) | 945 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.37x |

## Lettura del risultato

La riduzione è 14.6% (221 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 106 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1058 | `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | 3 | 34 | 0.0000 | 0.0000 | **rappresentante** |
| 1066 | `Ba <- (Al<=0.1, Ca<=1, Si<=0.3) [RHS<=2]` | 3 | 35 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1082 | `Ba <- (Al<=0.1, Ca<=3, Si<=0.3, Type<=3) [RHS<=2]` | 4 | 33 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1082 ha 4 attributi LHS contro 3 di #1058, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1432 | `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | 3 | 8 | 0.1429 | 0.0000 | **rappresentante** |
| 1451 | `Type <- (ID<=3, Na<=0.3, Si<=0.3) [RHS<=1]` | 3 | 6 | 0.4286 | 0.1429 | sbilanciata (somma distanze 0.4286 contro 0.1429) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1432 ha la somma di distanze minima (0.1429). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1451 (0.4286). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #63 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #31, #67 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #68 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.3) [RHS<=0.3]` | #54 | condizione ridondante × 1 |
| RHS=Al, soglia 0.3 | #139 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #170 `Al <- (Ba<=0, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.3]` | #172 | condizione ridondante × 1 |
| RHS=Al, soglia 0.2 | #194 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #214, #219 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #296 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #252 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #285, #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #329 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #372, #378, #380 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #502 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=3]` | #499 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #505 `Ca <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=3]` | #541, #573 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #507 `Ca <- (Mg<=0.3, Si<=0.3, Type<=0) [RHS<=3]` | #555, #579 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #524 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #508, #525, #526, #527, #535, #561 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #590 `Ca <- (Na<=0.3, Si<=0.2, Type<=0) [RHS<=3]` | #513 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #515 `Ca <- (K<=0.1, Na<=0.3, Si<=0.3, Type<=3) [RHS<=3]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #591 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #517 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #546 `Ca <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=3]` | #518, #547 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #520 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #519, #532, #544 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #562 `Ca <- (Al<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=3]` | #528 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #537 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=3]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #542 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=3]` | #543, #572, #584 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #553 `Ca <- (Ba<=2, Mg<=0, Na<=0.1) [RHS<=3]` | #554, #589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #577 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=3]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #593, #655, #656, #665, #669, #692, #712 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #631, #698, #699, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #596 `Ca <- (Ba<=1, ID<=3, Mg<=0, Si<=0.3) [RHS<=2]` | #701 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #598 `Ca <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #604, #607, #641, #648, #676, #677, #678 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #667 `Ca <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=2]` | #622, #663 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #623 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #672, #706 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #671 `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #625, #707 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #630 `Ca <- (Ba<=1, K<=0.3, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=2]` | #632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #684 `Ca <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #647, #719 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #717 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #652 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #709 `Ca <- (Al<=0.1, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #658 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #724 `Ca <- (Al<=0, Ba<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #735, #832, #834, #836, #838, #862, #864 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #726 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #847 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #737, #820, #821, #823 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #756 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=1]` | #794 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #872 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #757, #887 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #816 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #759, #788, #797, #813, #824, #825, #849, #850, #853, #854, #869, #878, #880, #882 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #760 `Ca <- (Ba<=1, ID<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #776 `Ca <- (ID<=3, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #814 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #842 `Ca <- (Al<=0.2, K<=0.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #876 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #789 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #808 `Ca <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #830, #856 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #809 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #930 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #890, #892, #893, #897, #935, #941, #969, #974, #984, #993, #995, #996, #997, #1000, #1020, #1023 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 0 | #991 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #918, #920, #921, #992 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1036, #1040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1045, #1096 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1049, #1091 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1051 `Ba <- (K<=0, Mg<=0.3) [RHS<=2]` | #1084 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1067 `Ba <- (K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1053, #1073 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1054 `Ba <- (Ca<=3, Mg<=0.3, Na<=0.2) [RHS<=2]` | #1074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1056 `Ba <- (Al<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1057 `Ba <- (Al<=0.2, Si<=0.1, Type<=3) [RHS<=2]` | #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #1066, #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1065 `Ba <- (Na<=0.3, Si<=0) [RHS<=2]` | #1085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1075 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3) [RHS<=2]` | #1089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1207 `Ba <- (Ca<=2, ID<=3, Na<=0.3) [RHS<=1]` | #1114, #1152 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #1115 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=1]` | #1150 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1119 `Ba <- (Al<=0.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #1198 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1123 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #1142 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1184, #1195 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1125 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #1185, #1196 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1145, #1187 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1127 `Ba <- (Al<=0.3, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1138 `Ba <- (K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1172 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1162 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #1155, #1182 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #1180 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1208 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #1253, #1257 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1214 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #1215, #1282, #1288 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1301 `Ba <- (Al<=0.3, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1221, #1277 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1279 `Ba <- (Al<=0.3, ID<=2, K<=0.3, Si<=0.1) [RHS<=0]` | #1242, #1275, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1260 `Ba <- (Al<=0.1, Ca<=1, K<=0, Mg<=0.3, Si<=0.3) [RHS<=0]` | #1302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1344 `Fe <- (Al<=0.3, Si<=0.3, Type<=2) [RHS<=0]` | #1323, #1352 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1360 `Fe <- (ID<=3, Mg<=0.3) [RHS<=0]` | #1327, #1347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1364 `Fe <- (ID<=3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1397 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #1419 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1439, #1451, #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1461 `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]` | #1455, #1501 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1460, #1500, #1505 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1466, #1503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1459 `Type <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=0]` | #1467, #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1463 `Type <- (Ca<=2, ID<=3, K<=0, Si<=0.2) [RHS<=0]` | #1482, #1493 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1469, #1470, #1474, #1475, #1490, #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1506 `Type <- (ID<=1, Na<=0.3, Si<=0.3) [RHS<=0]` | #1481 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1483 `Type <- (Al<=0.3, Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1494 `Type <- (Al<=0.3, ID<=2, K<=0) [RHS<=0]` | #1498, #1499 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1313 | `Fe <- (Ba<=3) [RHS<=1]` | 1224 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 969 |

Copertura: Cov(A→B) = 79.95%, Cov(B→A) = 99.37%; il minimo è 79.95%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1290 regole riduce il termine quadratico di circa **1.4 volte** ((1511/1290)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 945 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_1/soglia_3/rfd_potate_glass_43_1_soglia_3.csv`
