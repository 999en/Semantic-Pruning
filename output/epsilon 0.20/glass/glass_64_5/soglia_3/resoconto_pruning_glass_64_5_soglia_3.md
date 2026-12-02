# Potatura semantica delle RFD — glass_64_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_64_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1373 |
| RFD rimosse | 138 |
| Riduzione | 9.1% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1373 |
| Cluster con più di una RFD | 74 |
| Cluster da una sola RFD | 1299 |
| RFD con donor set vuoto (non fuse) | 1103 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.21x |

## Lettura del risultato

La riduzione è 9.1% (138 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 74 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 2 regole; rappresentante scelta: #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1165 | `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | 3 | 4 | 0.0000 | 0.0000 | **rappresentante** |
| 1180 | `Ba <- (Al<=0, Ca<=1, K<=0.3, Type<=3) [RHS<=1]` | 4 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1180 ha 4 attributi LHS contro 3 di #1165, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Fe, soglia RHS=0. Cluster di 3 regole; rappresentante scelta: #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1345 | `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | 3 | 115 | 0.2053 | 0.0000 | **rappresentante** |
| 1346 | `Fe <- (K<=0.3, Si<=0.3, Type<=1) [RHS<=0]` | 3 | 128 | 0.3672 | 0.1797 | sbilanciata (somma distanze 0.3672 contro 0.2053) |
| 1362 | `Fe <- (Ca<=1, K<=0.1, Si<=0.3) [RHS<=0]` | 3 | 117 | 0.2131 | 0.0256 | sbilanciata (somma distanze 0.2131 contro 0.2053) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1345 ha la somma di distanze minima (0.2053). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1346 (0.3672). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #50 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #53, #68 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #55 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #66 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #89 `Mg <- (ID<=2, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.2]` | #80, #85 | condizione ridondante × 2 |
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #270 `K <- (Al<=0, Ca<=1, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.3]` | #274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #338 `K <- (Al<=0.3, Na<=0, Si<=0.1, Type<=0) [RHS<=0.2]` | #324, #325, #341, #343, #356, #358, #366, #369 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #531 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1) [RHS<=3]` | #539, #577 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #537 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=3]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #546 `Ca <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=3]` | #547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #599 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #594 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #667 `Ca <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=2]` | #622, #663 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #697 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #630, #632, #698 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #808 `Ca <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #809, #858 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #810 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1036, #1040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1046 `Ba <- (ID<=3, Si<=0.2) [RHS<=2]` | #1090 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1056 `Ba <- (Al<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1057 `Ba <- (Al<=0.2, Si<=0.1, Type<=3) [RHS<=2]` | #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #1066, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1073 `Ba <- (K<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1075 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3) [RHS<=2]` | #1076, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1084 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #1088, #1107 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1087 `Ba <- (Al<=0.2, Ca<=2, K<=0.1) [RHS<=2]` | #1093 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1096 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1115 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=1]` | #1150 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1117 `Ba <- (Al<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #1191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1123 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #1142 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1137, #1178, #1184, #1195 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1145, #1187 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1136 `Ba <- (Al<=0.3, Na<=0, Type<=0) [RHS<=1]` | #1157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1162 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #1155, #1182 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1161 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #1170, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1163 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #1205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #1180 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1168 `Ba <- (Ca<=3, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #1173, #1175, #1186 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #1171 `Ba <- (Al<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1179 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1211 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #1212, #1273, #1289, #1290, #1298 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1229, #1249 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1219 `Ba <- (ID<=2, K<=0.3, Si<=0) [RHS<=0]` | #1240, #1259, #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1220 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1221 `Ba <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #1277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1223 `Ba <- (Al<=0, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1235, #1269, #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #1228 `Ba <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #1260, #1271, #1302 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1279 `Ba <- (Al<=0.3, ID<=2, K<=0.3, Si<=0.1) [RHS<=0]` | #1242, #1275, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1265 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0, Type<=1) [RHS<=0]` | #1272, #1282 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 1 | #1312 `Fe <- (RI<=0.3) [RHS<=1]` | #1309, #1313 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1323 `Fe <- (Al<=0.3, K<=0.2, Si<=0.3) [RHS<=0]` | #1344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1337 `Fe <- (K<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #1372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1346, #1362 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1373 `Fe <- (Al<=0, Type<=2) [RHS<=0]` | #1357 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #1397 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #1419 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1443, #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1455 `Type <- (Al<=0.3, ID<=2, Na<=0.3) [RHS<=0]` | #1458, #1461, #1466, #1471, #1472, #1482, #1483, #1491, #1493 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1460, #1505, #1507 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #1457 `Type <- (ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1462, #1481, #1506 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1501 `Type <- (Ca<=1, ID<=2, Na<=0.3) [RHS<=0]` | #1463 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1469, #1470, #1474, #1475, #1480, #1490, #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #1494 `Type <- (Al<=0.3, ID<=2, K<=0) [RHS<=0]` | #1496, #1498, #1499 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1312 | `Fe <- (RI<=0.3) [RHS<=1]` | 1449 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 671 |

Copertura: Cov(A→B) = 47.22%, Cov(B→A) = 100.00%; il minimo è 47.22%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1373 regole riduce il termine quadratico di circa **1.2 volte** ((1511/1373)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1103 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_5/soglia_3/rfd_potate_glass_64_5_soglia_3.csv`
