# Potatura semantica delle RFD — glass_22_1, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_22_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1410 |
| RFD rimosse | 101 |
| Riduzione | 6.7% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1410 |
| Cluster con più di una RFD | 47 |
| Cluster da una sola RFD | 1363 |
| RFD con donor set vuoto (non fuse) | 1217 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.15x |

## Lettura del risultato

La riduzione è 6.7% (101 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 47 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 2 regole; rappresentante scelta: #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1165 | `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | 3 | 3 | 0.0000 | 0.0000 | **rappresentante** |
| 1180 | `Ba <- (Al<=0, Ca<=1, K<=0.3, Type<=3) [RHS<=1]` | 4 | 3 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1180 ha 4 attributi LHS contro 3 di #1165, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Fe, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #1313 `Fe <- (Ba<=3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1309 | `Fe <- (Ca<=3) [RHS<=1]` | 1 | 203 | 0.2252 | 0.0433 | sbilanciata (somma distanze 0.2252 contro 0.1846) |
| 1313 | `Fe <- (Ba<=3) [RHS<=1]` | 1 | 208 | 0.1846 | 0.0000 | **rappresentante** |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 1 | 182 | 0.4049 | 0.1366 | sbilanciata (somma distanze 0.4049 contro 0.1846) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1313 ha la somma di distanze minima (0.1846). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1315 (0.4049). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #314 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #329, #334, #372, #380, #383 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1036, #1040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1046 `Ba <- (ID<=3, Si<=0.2) [RHS<=2]` | #1090 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1072 `Ba <- (Na<=0.2, Type<=0) [RHS<=2]` | #1079 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1073 `Ba <- (K<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1089 `Ba <- (Al<=0.1, Mg<=0.3, Type<=1) [RHS<=2]` | #1075, #1076 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1128, #1184, #1195 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1187 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1145 `Ba <- (Al<=0.3, ID<=3, Si<=0.3) [RHS<=1]` | #1189, #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1155 `Ba <- (K<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1199 `Ba <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #1180 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1171 `Ba <- (Al<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1179 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1220 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1221, #1242, #1257, #1275, #1277, #1279, #1301, #1303, #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #1223 `Ba <- (Al<=0, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1244, #1269 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1225 `Ba <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #1227, #1228, #1230, #1246, #1260, #1271, #1302 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1270 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3, Si<=0.1) [RHS<=0]` | #1248 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1273 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.3, Na<=0) [RHS<=0]` | #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312, #1315 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #1365 `Fe <- (K<=0.1, Na<=0.3, Type<=2) [RHS<=0]` | #1318 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1319 `Fe <- (Al<=0.3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1321 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #1356, #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #1344 `Fe <- (Al<=0.3, Si<=0.3, Type<=2) [RHS<=0]` | #1323, #1352 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1347 `Fe <- (ID<=3, K<=0.3) [RHS<=0]` | #1327, #1360 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1348 `Fe <- (K<=0, Na<=0.1) [RHS<=0]` | #1333, #1366 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1349 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #1370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1384 `Type <- (Al<=0, Ca<=3, Na<=0.1, Si<=0.1) [RHS<=2]` | #1389, #1393, #1420 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 2 | #1426 `Type <- (Al<=0, Mg<=0.2, Si<=0.1) [RHS<=2]` | #1391, #1403, #1404, #1416, #1427 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1439, #1451, #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1445 `Type <- (Al<=0.3, ID<=3) [RHS<=1]` | #1441, #1442 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1479 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #1456, #1460, #1468, #1469, #1470, #1474, #1475, #1490, #1500, #1504, #1505 | condizione ridondante × 11 |
| RHS=Type, soglia 0 | #1463 `Type <- (Ca<=2, ID<=3, K<=0, Si<=0.2) [RHS<=0]` | #1482, #1493, #1498 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1483, #1491, #1496 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1036 | `Ba <- (Ca<=3) [RHS<=3]` | 789 |
| 1042 | `Ba <- (Type<=3) [RHS<=3]` | 646 |

Copertura: Cov(A→B) = 77.73%, Cov(B→A) = 93.50%; il minimo è 77.73%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1410 regole riduce il termine quadratico di circa **1.1 volte** ((1511/1410)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1217 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_1/soglia_3/rfd_potate_glass_22_1_soglia_3.csv`
