# Potatura semantica delle RFD — glass_86_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_86_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 7027 |
| RFD rimosse | 4621 |
| Riduzione | 39.7% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 7027 |
| Cluster con più di una RFD | 1667 |
| Cluster da una sola RFD | 5360 |
| RFD con donor set vuoto (non fuse) | 4278 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.75x |

## Lettura del risultato

La riduzione è 39.7% (4621 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1667 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 14 regole; rappresentante scelta: #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7194 | `Ca <- (Ba<=1, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | 5 | 1004 | 1.0198 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 7253 | `Ca <- (K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=3]` | 4 | 985 | 1.2221 | 0.0734 | sbilanciata (somma distanze 1.2221 contro 1.0347) |
| 7255 | `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | 4 | 1063 | 1.0347 | 0.0000 | **rappresentante** |

La regola #7194 ha 5 attributi LHS contro 4 di #7255, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 15 regole; rappresentante scelta: #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6859 | `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=4]` | 4 | 1080 | 1.9404 | 0.1442 | sbilanciata (somma distanze 1.9404 contro 0.6491) |
| 6938 | `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 4 | 1044 | 0.6491 | 0.0000 | **rappresentante** |
| 6939 | `Ca <- (K<=0.8, Mg<=0.7, Si<=0.9, Type<=4) [RHS<=4]` | 4 | 1005 | 0.8281 | 0.0412 | sbilanciata (somma distanze 0.8281 contro 0.6491) |
| 6961 | `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=4]` | 4 | 1035 | 1.2851 | 0.0861 | sbilanciata (somma distanze 1.2851 contro 0.6491) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6938 ha la somma di distanze minima (0.6491). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6859 (1.9404). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #15 `Na <- (ID<=7, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #17, #21, #38 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #42, #44, #45 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #23 `Na <- (Al<=0.1, Ba<=0, K<=0, Si<=0.1, Type<=0) [RHS<=0.9]` | #61 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #65 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=0.9, Si<=0.1) [RHS<=0.8]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #69, #79, #91 | condizione ridondante × 3 |
| RHS=Na, soglia 0.8 | #73 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #101, #104 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #125 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #110 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #355 `Mg <- (Al<=0, ID<=9, Si<=0.2, Type<=0) [RHS<=0.9]` | #238, #244, #250, #279, #284, #322, #367, #408, #431, #433, #441, #445, #455, #459, #478, #479 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.9 | #368 `Mg <- (Al<=0.8, Ca<=0, ID<=9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #254, #256, #257, #258, #272, #287, #369, #370, #394, #468 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #421 `Mg <- (Al<=0.9, Ca<=0, K<=0.2, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #259, #261, #340, #342, #343, #345, #348, #429, #484 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #266 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #292 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #274 `Mg <- (Al<=0.2, Ca<=1, ID<=9, K<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #410 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #281, #339, #344, #425, #483 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #282 `Mg <- (Al<=0.2, Ca<=1, K<=0.1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #316 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #290, #315 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #291 `Mg <- (Al<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.9) [RHS<=0.9]` | #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #293 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #454 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #302 `Mg <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #451 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #307, #380, #480 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #310 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #312 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #400 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #313 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #395 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, ID<=9, Na<=0.9, Si<=0.9) [RHS<=0.9]` | #320, #486 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #388 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #373, #391 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #381, #477 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #382 `Mg <- (Al<=0.3, Ca<=1, ID<=9, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #383, #384 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #386 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #609 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #493, #549, #588, #592, #594, #615, #667, #672, #674 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #516 `Mg <- (Ca<=5, Fe<=0, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #595 `Mg <- (Ca<=0, ID<=7, Na<=0.6, Si<=0.2) [RHS<=0.8]` | #517, #518, #519, #532, #533, #580, #581, #582, #583, #584, #586, #598, #600, #603, #605, #607 | condizione ridondante × 16 |
| RHS=Mg, soglia 0.8 | #552 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #525, #566, #587, #653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #597 `Mg <- (Al<=0.9, Ba<=0, Ca<=0, ID<=4, Na<=0.9, Si<=0.9) [RHS<=0.8]` | #553, #555, #599, #601, #604, #643 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #747 `Mg <- (Ca<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #680, #691, #692, #694, #698, #700, #730, #736, #737, #739, #740, #741, #744, #756, #794, #795 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682, #746, #758, #780, #783, #791 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.7 | #726 `Mg <- (Al<=0, ID<=5, Si<=0.2) [RHS<=0.7]` | #709, #776, #781, #790, #792 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.7 | #722 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #723 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #745 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #727 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #754, #761, #788 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #755 `Mg <- (Al<=0.9, Ba<=0, Ca<=0, ID<=4, Na<=0.9, Si<=0.8) [RHS<=0.7]` | #728, #757 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #750 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #785 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #786, #789 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #851 `Mg <- (Ca<=0, ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #806, #807, #808, #821, #829, #830, #832, #833, #834, #845, #870, #873, #875 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882, #1011 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #884, #971, #986, #1012 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #970 `Mg <- (Ca<=0, ID<=3, Na<=0.8, Si<=0.3) [RHS<=0.5]` | #894, #895, #899, #910, #911, #914, #918, #933, #934, #935, #937, #938, #939, #948, #950, #951, #957, #960, #962, #963, #973, #975, #976, #977, #979, #980, #981, #982, #1001, #1006, #1007, #1033 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.5 | #1010 `Mg <- (Al<=0, Ca<=1, ID<=3, Na<=0.2) [RHS<=0.5]` | #912, #966, #1023 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #916 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1049 `Mg <- (Ca<=0, ID<=3, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #1036, #1038, #1082 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.4 | #1075 `Mg <- (Al<=0.7, ID<=1, Si<=0.1) [RHS<=0.4]` | #1051, #1078 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1079 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1102 `Mg <- (Ca<=0, ID<=2, Na<=0.3, Si<=0.3) [RHS<=0.3]` | #1091, #1097, #1098, #1106, #1107, #1132, #1133, #1185 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #1113 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #1092, #1117, #1153, #1161, #1179, #1183 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #1110 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1162 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #1116, #1148, #1154, #1180 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #1119 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1124 `Mg <- (Fe<=0, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #1150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1159 `Mg <- (Al<=0.1, ID<=4, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1128, #1160, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1155, #1166 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #1251 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #1189, #1190, #1191, #1192, #1213, #1219, #1239, #1240, #1257 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1258 `Mg <- (Al<=0, ID<=5, Na<=0.2, Si<=0.2) [RHS<=0.2]` | #1205, #1260 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #1317 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=0.2) [RHS<=0.1]` | #1318, #1324 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #1320 `Mg <- (Al<=0.4, ID<=1, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #1329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #1325 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #1327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1640 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1350, #1620 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1378, #1465, #1479, #1527, #1637 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1379, #1467, #1468, #1481, #1529, #1638 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1478, #1587 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1356 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=0.9]` | #1477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1360, #1522 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1405, #1430, #1455, #1491, #1559, #1609, #1654 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #1557 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #1365, #1367, #1531, #1538, #1539, #1553, #1562, #1564, #1565 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1528 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426, #1536 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1400, #1493, #1547 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1369 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #1399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374, #1469 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1569 `Al <- (Ca<=1, ID<=9, K<=0.5, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1376, #1427, #1571 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1381, #1398 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1383, #1464, #1526, #1554 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1384 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1511, #1540, #1566, #1659 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1389 `Al <- (Ca<=0, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=0.9]` | #1392, #1394, #1413, #1673, #1675, #1676 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1395 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1606 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1401 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1605, #1608 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514, #1665 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1404 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #1503, #1674 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1501, #1578 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1408 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #1409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1414, #1441, #1509, #1623 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1417, #1652 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1418 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #1629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1420 `Al <- (Ba<=1, K<=0.4, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.9]` | #1421, #1424, #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1497, #1575 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1432 `Al <- (ID<=9, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=0.9]` | #1561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1434 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #1548, #1598 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1610 `Al <- (ID<=7, K<=0.9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1436, #1439, #1489, #1657 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1442 `Al <- (K<=0.9, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #1443, #1624, #1625 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1444, #1552, #1572, #1628 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1451 `Al <- (K<=0, Mg<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #1457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1453, #1545 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1459 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #1621 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1470 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1487, #1541, #1542 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1476 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1471, #1472, #1474, #1544 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1473, #1520, #1585 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1475 `Al <- (ID<=7, K<=0.9, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1482 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1615 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1483 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1584 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1484, #1586 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1498 `Al <- (Na<=0.9, Si<=0, Type<=0) [RHS<=0.9]` | #1568, #1648 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1521 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1581 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1512, #1580, #1611, #1613, #1646, #1677, #1678 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1576 `Al <- (K<=0.9, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1549, #1653 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1649 `Al <- (ID<=1, Na<=0.3, Type<=1) [RHS<=0.9]` | #1591, #1670 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1594 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1596 `Al <- (ID<=4, K<=0.9, Na<=0.1) [RHS<=0.9]` | #1662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1738 `Al <- (Ba<=0, K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.8]` | #1680, #1777, #1787 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1773 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #1681, #1788 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1737 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #1682, #1760, #1789 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1685 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #1745, #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1844 `Al <- (ID<=9, K<=0.3, Na<=0.1, Si<=0.9) [RHS<=0.8]` | #1687, #1695 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1696 `Al <- (ID<=9, K<=0, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #1690, #1699, #1846 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1692 `Al <- (Ca<=2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #1698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1702 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #1732, #1763, #1870, #1887, #1907 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1704, #1739, #1811, #1847, #1848, #1886, #1888, #1898, #1905, #1906 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1722, #1735, #1736, #1762, #1790 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #1892 `Al <- (ID<=3, K<=0.9, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1710, #1910 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1724, #1734, #1792, #1896 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1723, #1733, #1791, #1895 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1715 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1891, #1894, #1897, #1912 | sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #1719 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #1765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1720 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #1725, #1766, #1831, #1834, #1925 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1793 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #1727, #1768 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1728 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1769, #1828 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1729 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1812, #1849 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1853, #1916, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1882 `Al <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.2, Na<=0.7, Si<=0.1) [RHS<=0.8]` | #1744 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1751 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #1860 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1757 `Al <- (Ca<=0, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #1781, #1920, #1922 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1770, #1810, #1855, #1913, #1926 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1794 `Al <- (Ca<=2, K<=0, Mg<=0.9, Na<=0) [RHS<=0.8]` | #1884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1796 `Al <- (Ba<=0, ID<=9, K<=0.7, Mg<=0, Na<=0.3) [RHS<=0.8]` | #1904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1820, #1852, #1915, #1927 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1845, #1854, #1917 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #1835 `Al <- (K<=0.9, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #1823, #1861 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1843 `Al <- (K<=0.3, Mg<=0.9, Si<=0, Type<=0) [RHS<=0.8]` | #1827, #1830 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1909 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #1857 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1908 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1858, #1911 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1893 `Al <- (ID<=9, K<=0.9, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #1903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2028 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #1934, #1935, #2034 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #1936, #1939, #2019, #2032, #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1937 `Al <- (Ba<=0, K<=0.2, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #2006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1943 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #1998, #2001, #2123 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1944 `Al <- (Ba<=1, ID<=2, Mg<=0, Si<=0.1) [RHS<=0.7]` | #1999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2023 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #1945, #2016 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1946 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #2096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1950 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #1953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1954 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #2014, #2122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1955 `Al <- (Ba<=1, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.7]` | #2081, #2142, #2206 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2069, #2093, #2133, #2134, #2145, #2146, #2208, #2209, #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #1958 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #2151, #2183 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1959 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #1980, #2036 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1971, #1981, #2037, #2167 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1963 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1972, #1982, #2038, #2159, #2189 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2058 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #1964, #2052, #2135, #2147, #2156, #2168, #2191, #2192, #2227 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1965 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2165, #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2112 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #1969, #2163 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1973 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2164, #2203 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1989 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #2149, #2223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2108 `Al <- (ID<=9, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1992 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1993 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.6, Type<=0) [RHS<=0.7]` | #2020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2153 `Al <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1994, #2022 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2053, #2097 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111, #2150, #2166, #2201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2013 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #2197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2025 `Al <- (Ba<=1, Mg<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #2087, #2124 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2090 `Al <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #2027, #2127 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2040 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0, Na<=0.2) [RHS<=0.7]` | #2204, #2217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2043 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0, Na<=0.3) [RHS<=0.7]` | #2185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #2054, #2148, #2169, #2194 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2211 `Al <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2073, #2109, #2195 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2107 `Al <- (ID<=9, K<=0.9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2074, #2103, #2213 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2101 `Al <- (ID<=1, K<=0.9, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #2079, #2114, #2210 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2083, #2085, #2105, #2157, #2158, #2224, #2229 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2098 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #2084, #2225 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2086 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2095 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #2154, #2170 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2100 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #2155 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2188 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #2121, #2144 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2140 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #2141, #2205 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2160 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2162 `Al <- (ID<=9, K<=0.9, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2187 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2230, #2231, #2233, #2239, #2246, #2306, #2309, #2311, #2355, #2394, #2528 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2263 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #2232, #2236, #2266, #2305, #2313, #2317, #2318, #2421, #2433, #2437, #2474, #2525 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.6 | #2254 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #2259, #2286, #2409, #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2370 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #2256, #2258, #2288 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2257 `Al <- (ID<=2, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #2403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2297 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #2262, #2399, #2475, #2502, #2538, #2542 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2267, #2268, #2402, #2404, #2407, #2456, #2481, #2482, #2521 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2280 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2467, #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2315, #2316, #2328 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2292 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #2308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2472, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2298 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #2373, #2466 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2388 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2310 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #2420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2331 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2340 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2392, #2434 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2345 `Al <- (Ba<=0, ID<=9, Mg<=0, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.6]` | #2439, #2445 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2496 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2346, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2347 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.6]` | #2442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2356 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #2348, #2443, #2501, #2529 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2498 `Al <- (Ba<=0, ID<=9, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #2349, #2398, #2444 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446, #2513 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2359 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #2351, #2397, #2432, #2447, #2483, #2506, #2530, #2531 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2389 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2354 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #2391 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2366 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #2411 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2408 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2520 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #2393, #2541 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2495 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #2395, #2396 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2436 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #2524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2458 `Al <- (ID<=4, K<=0, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #2459, #2468, #2469 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2492 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2497 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #2511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2670 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2553, #2580, #2695, #2696, #2707 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #2690 `Al <- (ID<=1, K<=0.9, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2556, #2624, #2674, #2702, #2730, #2761, #2767, #2768, #2783 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2659 `Al <- (ID<=2, K<=0, Na<=0.1) [RHS<=0.5]` | #2572, #2573, #2576, #2579, #2609, #2610, #2614, #2687, #2727 | condizione ridondante × 9 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2740 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2587, #2732, #2744 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2589 `Al <- (Ca<=2, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #2599, #2721, #2723, #2754, #2756 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #2590 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #2717, #2722, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2600 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #2718, #2757 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2602 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2728, #2760 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2613 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #2620, #2660, #2683, #2684 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2658 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #2622, #2657, #2678, #2692, #2731 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #2623 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.1, Si<=0.9) [RHS<=0.5]` | #2654, #2770 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2625 `Al <- (Ba<=0, ID<=1, K<=0, Na<=0.9, Si<=0.6) [RHS<=0.5]` | #2675, #2706, #2743, #2782 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2632 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #2646, #2650, #2653, #2655, #2662, #2699, #2701, #2745, #2751, #2769 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #2649 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #2709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2679 `Al <- (ID<=9, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.5]` | #2676, #2689, #2729 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2749 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2698 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2705 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Mg<=0.1, Si<=0.4) [RHS<=0.5]` | #2781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2748 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #2763, #2784 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2882, #2906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2794 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2883, #2907 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2799 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.4]` | #2891, #2903 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2812 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #2893 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2815 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #2842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2838 `Al <- (Ba<=0, ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0.4]` | #2867, #2872, #2874, #2935 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #2911 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.4]` | #2868 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2884 `Al <- (ID<=9, K<=0, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.4]` | #2886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2937 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #2969, #2975, #2976 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #2967 `Al <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0.3]` | #2951, #2978, #2994 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3100 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #3124, #3170 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3101 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #3115, #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3296 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #3103, #3116 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3106, #3107 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3108 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3109, #3111, #3113, #3117, #3119, #3147, #3161, #3215, #3216, #3221, #3259, #3261, #3262 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #3269 `Si <- (Al<=0.9, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3112, #3123, #3267 | sbilanciata × 3 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3333 `Si <- (Al<=0, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0.9]` | #3132, #3200, #3334, #3337 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3173 `Si <- (Al<=0.1, Ca<=0, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #3142, #3146, #3150, #3151, #3152, #3153, #3155, #3159, #3160, #3176, #3185, #3287, #3289, #3298, #3300, #3301 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3165 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3193, #3194, #3244, #3248, #3249, #3278, #3291, #3303, #3310, #3311 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #3168 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3240, #3250, #3307 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3204 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3206 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3264 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3254 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #3304 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3535 `Si <- (ID<=5, K<=0.3, Na<=0) [RHS<=0.8]` | #3351, #3364, #3374, #3515, #3536 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3634 `Si <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.8]` | #3352, #3372 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3366 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3355 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #3431 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3423 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #3361, #3380, #3382, #3386, #3435, #3519, #3529, #3566, #3568, #3569, #3571, #3595, #3598 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607, #3610 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3429 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.3, Na<=0.3) [RHS<=0.8]` | #3388, #3462, #3468, #3625 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3390 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #3397, #3398, #3401, #3484, #3488, #3541, #3551, #3552, #3554, #3558, #3570, #3584 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.8 | #3391 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3453, #3485, #3591 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3392 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #3483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3629 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #3394, #3530 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3465 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3395, #3430, #3469 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3399 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #3400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3563 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3404, #3491 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3456, #3489, #3592 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3618, #3627 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3501 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3621 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3550 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3559 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3638 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #3642, #3658, #3667, #3672, #3681, #3684, #3704 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #3680 `Si <- (Ba<=0, Ca<=1, ID<=2, K<=0, Na<=0.2) [RHS<=0.7]` | #3666, #3702, #3703 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3715 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #3734, #3736, #3737, #3739, #3745, #3747, #3757, #3761, #3763 | condizione ridondante × 9 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3755, #3756 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3720 `Si <- (ID<=1, K<=0, Na<=0.1) [RHS<=0.6]` | #3723, #3725, #3729 | condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #3775 `Si <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0) [RHS<=0.5]` | #3770, #3778, #3801, #3805, #3819, #3823, #3838, #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3804, #3816, #3829 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #3875 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0) [RHS<=0.4]` | #3854, #3855, #3856, #3858, #3861, #3865, #3866, #3867, #3871, #3872, #3873, #3881, #3887 | condizione ridondante × 13 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3937, #3938, #3939, #4020 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #3998 `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]` | #3940, #3942, #3950, #3958, #3979, #3999, #4018, #4029 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #4004 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #3941, #3960, #4000, #4003, #4007, #4010, #4011, #4017 | sbilanciata × 8 |
| RHS=K, soglia 0.9 | #3965 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #3946, #3966, #3967, #3969, #3986, #3987 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3982 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #3947, #4025, #4028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3949 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #4019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3951 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.9, Type<=3) [RHS<=0.9]` | #3955, #3975, #3990 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3952 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=0.9]` | #3994 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3956 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #3953, #3989, #3992, #3993 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3954 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=0.9]` | #3974, #3977 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #4002 `K <- (Al<=0.3, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.9]` | #3959, #4014 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3964 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #4009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3981 `K <- (Ca<=0, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3968, #3988, #3996, #4015 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #4024 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3971, #4026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3976 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #3978, #3991 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3983, #4023 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3985 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.9]` | #4001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4005 `K <- (Al<=0.9, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4008 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #4013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4022 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4034 `K <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #4184 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4035 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #4199, #4200 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4161 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4088 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #4041, #4218, #4220, #4246 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4129, #4284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4135 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #4045, #4084, #4134, #4207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4047, #4057, #4114, #4120, #4189 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4247 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.9) [RHS<=0.8]` | #4048, #4053 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4049 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #4158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4124 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #4050, #4125 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4059, #4235, #4255 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4055, #4107, #4116, #4186 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4178, #4179, #4192 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4112, #4113, #4121, #4190, #4224, #4226 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4193 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=0.8]` | #4068, #4069, #4251, #4274 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4091 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #4070, #4269 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4266 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4170 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4079 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4080, #4083, #4172 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4272 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #4081 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4082 `K <- (Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.8]` | #4176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4092 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #4086, #4093, #4136, #4153, #4211, #4212, #4245 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4111 `K <- (Ca<=1, ID<=7, Si<=0.9) [RHS<=0.8]` | #4087, #4103, #4259 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4090 `K <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4151, #4219, #4267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4167 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4095, #4157, #4206 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4101, #4130, #4202 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4099 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #4233, #4254 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4102 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4142, #4244 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4248 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.8]` | #4108 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4115 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=0.8]` | #4173, #4225, #4228 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4117 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #4181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4118 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #4182, #4187 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4119 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.8]` | #4154, #4159, #4188 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4234 `K <- (Ca<=2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4126, #4131 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4127 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #4133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4128 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #4216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4139 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4140 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4141 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4144, #4210, #4257, #4268 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4147, #4155 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4148 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #4160, #4162 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4240, #4262 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4156 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4164 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4231 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4165, #4232, #4250 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4249 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4168, #4238 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4270 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4171, #4198 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4180 `K <- (Al<=0.9, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4209, #4252, #4253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4260 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4236 `K <- (Al<=0.5, Ca<=4, Si<=0, Type<=4) [RHS<=0.8]` | #4237, #4239 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4285, #4286, #4333, #4572 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4291, #4411, #4412, #4413, #4500, #4513, #4520, #4521, #4544, #4653 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4445 `K <- (Ca<=1, ID<=9, Si<=0.1) [RHS<=0.7]` | #4292, #4293, #4414, #4416, #4427, #4501, #4516, #4519, #4553, #4654 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4354, #4488 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4430, #4652, #4659, #4712 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4297 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4355, #4487, #4658, #4711 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4298, #4598 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4439 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4299 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4434 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4300, #4630 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4529 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4301, #4663 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4302 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #4470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4622 `K <- (Al<=0.3, Ba<=0, Ca<=2, ID<=9, Si<=0.4) [RHS<=0.7]` | #4303, #4336, #4590 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4514 `K <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4304, #4509, #4655 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4376 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4633 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4308 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #4455, #4581 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4586, #4697 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4381 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #4316, #4318, #4383, #4549 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4317, #4319, #4577 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4321, #4631 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4680 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4326 `K <- (Al<=0.9, Ba<=0, ID<=4, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4502, #4534 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4330 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.6, Type<=4) [RHS<=0.7]` | #4435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4337, #4473, #4612 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4684 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=0.9) [RHS<=0.7]` | #4338, #4688 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4685 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #4339, #4690 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4686 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=0.9) [RHS<=0.7]` | #4340, #4625 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4687 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4341, #4689 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4342 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #4393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4349 `K <- (Ca<=1, Mg<=0.9, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #4344, #4404, #4433, #4474, #4646, #4692 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4346 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4390, #4664, #4716 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4350, #4397, #4407, #4647, #4693 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4387, #4505, #4706, #4724 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4398, #4399, #4635, #4677 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4400, #4402, #4403, #4719 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4624 `K <- (Ba<=0, Ca<=4, ID<=1) [RHS<=0.7]` | #4363, #4446, #4463, #4533, #4619 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4523 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #4365, #4574, #4576 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4366, #4575 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4378 `K <- (Ba<=0, Ca<=2, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4601, #4629 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4368 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4369 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.7]` | #4604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4656 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=0.7]` | #4370, #4421, #4526, #4528, #4559, #4606, #4714 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4371, #4665 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4617 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #4372, #4626, #4627 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4374 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4384 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.9) [RHS<=0.7]` | #4578 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4385 `K <- (Al<=0.9, Ba<=0, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4550 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4389, #4444, #4452 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4391 `K <- (Al<=0.9, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #4442, #4443 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4673 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4395, #4636 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4722 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #4401, #4695, #4734 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4406 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4437 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4410 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=0.9) [RHS<=0.7]` | #4449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4540 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=0.9) [RHS<=0.7]` | #4415 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4459 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4545 `K <- (Al<=0.3, Ca<=1, ID<=9, Si<=0.4) [RHS<=0.7]` | #4424, #4425, #4429, #4469, #4657 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4494 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=0.7]` | #4432, #4479 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4438 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4566, #4571 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4448 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #4493, #4517 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4450 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #4454, #4518 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4460, #4594 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4461 `K <- (Al<=0.5, Na<=0.9, Si<=0, Type<=4) [RHS<=0.7]` | #4481, #4649 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4464, #4715 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4475, #4478, #4480, #4640, #4662, #4676, #4704 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4477 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4661 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4496 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.7]` | #4638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4497 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4727 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #4503, #4597 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4506 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #4507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4508 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4651 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4510, #4511, #4512, #4616 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4515 `K <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4527 `K <- (Ba<=1, Mg<=0.1, Na<=0.8, Si<=0) [RHS<=0.7]` | #4718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4537 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #4532 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4535 `K <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4536, #4599 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4538 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4541 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=0.9) [RHS<=0.7]` | #4621 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4615 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4557 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4567, #4570 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4670 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #4558, #4591, #4592, #4593, #4595 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4561 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4564, #4569, #4600, #4674 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4562 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4660 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4563 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4568, #4603 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4565 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4579 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=0.7]` | #4623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4589 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4608 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #4667, #4668, #4694 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4699 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4642 `K <- (Al<=0.4, Ca<=4, Si<=0, Type<=4) [RHS<=0.7]` | #4632, #4634 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4703 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #4681 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4682 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #4698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #5131, #5486 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4738 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #5286 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #4942, #5490 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5006 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4742 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5159 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5190, #5191, #5349 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4869 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #4744, #5369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5229 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=0.6]` | #4745, #4747, #4748, #5086, #5220, #5221, #5238 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4968, #5091, #5103, #5214, #5339 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #4749 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4922, #5049 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4750 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4752, #5089, #5225, #5228 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #4751 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #5087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4753 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #4754, #4756, #5118 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4993 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4755, #4759, #4988, #5223, #5294 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4969 `K <- (Al<=0.2, Ca<=2, ID<=9, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4757, #4760, #4841, #5296 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4758, #4761, #4765, #4766, #4768, #4842, #4930, #4975, #5055 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4762, #5098, #5129, #5216, #5265, #5476 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4912 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #4763 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4778 `K <- (Ba<=0, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #4764, #4974 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4769 `K <- (Al<=0.1, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #4767, #4970 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4770 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.9) [RHS<=0.6]` | #5316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4820, #4822, #4824, #5004 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4785 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #4773, #4829, #4952, #5025, #5145, #5239, #5351, #5451 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #5148, #5397 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4775 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #5111, #5285 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5140 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #4776, #4777, #5340, #5417, #5479 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5000, #5016, #5276, #5390, #5488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4852, #4949, #4960, #4962, #5160, #5368, #5449, #5450, #5467, #5468 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #4827, #4859, #4961, #5170, #5207, #5332 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4791 `K <- (Al<=0, Ba<=0, Mg<=0.9, Type<=3) [RHS<=0.6]` | #5247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #5250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5396 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4794, #5022, #5237, #5251 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4825, #5499 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4800 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4799, #4801, #4984, #4989, #5426 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4835, #5231 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4806 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4995, #5211, #5213 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4917 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #4807, #4914, #4919, #5168, #5403 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4809 `K <- (Al<=0.6, Ba<=0, Si<=0, Type<=3) [RHS<=0.6]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5268 `K <- (Al<=0.9, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4865, #4886, #5360 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4816 `K <- (Al<=0, Ba<=1, Ca<=2, Na<=0.5, Type<=4) [RHS<=0.6]` | #5003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4817 `K <- (Al<=0, Ba<=0, Ca<=2, Na<=0.6, Type<=3) [RHS<=0.6]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4950, #5330 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5334 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #4823, #5005 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4826 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #5073, #5075, #5169, #5325 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4828 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4830 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4831 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #4925, #5291, #5293 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4832, #4833, #4870, #5104 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4909, #5126 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4838 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #5088, #5092, #5227, #5295 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #4840, #4871, #4913, #4928, #5284, #5408 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4843 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #5164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4846 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #4884, #5024, #5076, #5259, #5376, #5418 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4847 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #4868, #5065, #5313, #5320, #5324, #5400, #5424 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4861, #5431 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4853 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #5432 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4855 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5149, #5457 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4954 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #5030, #5062, #5326 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4858, #5177, #5180, #5437, #5438 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4897 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #4862, #5018, #5271, #5307 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5019 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #4863, #4885, #5267, #5304, #5305, #5306, #5342 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5015, #5266 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #4887, #5174 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4981, #5366 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5359 `K <- (Ca<=2, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #4889, #5041, #5269 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4890 `K <- (Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5401 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #4891, #4904, #5033, #5314, #5319, #5321, #5323, #5377, #5378, #5380 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #4893 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #5365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4899 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #4894, #4900, #5070, #5072, #5151, #5155, #5156, #5245, #5246, #5256, #5257, #5258, #5379, #5381, #5420, #5421, #5422, #5469, #5471, #5474, #5475 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4895 `K <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #5363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5254 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5029 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5071 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4908 `K <- (Al<=0.5, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #5123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4918 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #5370 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5415 `K <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.2) [RHS<=0.6]` | #4920, #5051 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5411 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #4921, #5371, #5372 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4927 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #4929, #5233, #5482 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4932 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #5012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4933 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #4934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4935 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5172, #5270 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4936 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #5116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5208 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #4948, #4956, #5200, #5357, #5461 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4951 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4953 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5009, #5262, #5458 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5108 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=0.9) [RHS<=0.6]` | #4965, #5052 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #4967, #5212, #5427 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4971, #4972, #5119, #5120, #5477 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4973 `K <- (Al<=0.8, Ca<=3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5253 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #4977 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4978 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5459 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4983, #5178 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5385 `K <- (Ca<=1, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #4985, #5356, #5384 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4994 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5014 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #4999, #5101, #5102, #5105, #5218, #5338, #5388 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5336 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #5001, #5099, #5222, #5224, #5337 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5183 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5007, #5184, #5187 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5331 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #5008, #5255 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5010 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5185, #5364 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5236 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #5107, #5416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5361 `K <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #5036, #5045, #5343 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5037, #5040, #5348 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5465 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5038 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5039 `K <- (Al<=0.8, Ca<=2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5182 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5042, #5442 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5043, #5345, #5346 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5044 `K <- (Al<=0.5, Ca<=3, Mg<=0.6, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #5347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5048 `K <- (Al<=0.9, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5217, #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5053, #5429 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5386 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #5054 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5059 `K <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #5264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #5060, #5362 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5061 `K <- (Al<=0.8, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #5064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5066, #5067 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5068 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #5141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5453 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #5077 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #5197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5478 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5097, #5282, #5283 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5100 `K <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5134 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5125, #5492 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5132 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5127, #5489 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5277 `K <- (Ba<=0, Na<=0.3, Si<=0) [RHS<=0.6]` | #5143, #5158, #5196 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5171 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #5273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5173 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5179 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5181 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5470 `K <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.5) [RHS<=0.6]` | #5188 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5192 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5440, #5446 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5448 `K <- (Ca<=0, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5201 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5226 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #5219, #5230, #5292, #5341 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5234 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #5297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5350 `K <- (Al<=0, Ba<=1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5260 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5263 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5353 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5404, #5410 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5367 `K <- (Ca<=2, Mg<=0.3, Na<=0.3, Si<=0.3, Type<=5) [RHS<=0.6]` | #5436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5375 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #5428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5500 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #5546 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5723 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5502 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #5503, #5559, #5592, #5741 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5603 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=8, Na<=0.2) [RHS<=0.5]` | #5509, #5510, #5624, #5628, #5689 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5738 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5511, #5626, #5693, #5740 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5747 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #5513, #5558 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5629, #5630, #5642, #5704, #5705, #5715, #5716, #5733, #5737 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5522 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #5615, #5676, #5703 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5523 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #5581, #5652, #5669, #5698, #5699, #5702, #5719, #5720 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5525 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #5529, #5535, #5543, #5561, #5633 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5710 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5536, #5596, #5679, #5680, #5682, #5685 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #5734 `K <- (Al<=0.1, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #5537 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5640 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5544, #5621, #5692 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5547 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #5557, #5590, #5597, #5706 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5579 `K <- (Ba<=1, Mg<=0.7, Na<=0.1, Si<=0, Type<=3) [RHS<=0.5]` | #5583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5600 `K <- (Ba<=0, Ca<=1, ID<=3, Na<=0.1) [RHS<=0.5]` | #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5606 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #5660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5608 `K <- (Al<=0.1, ID<=4, Na<=0.3, Type<=0) [RHS<=0.5]` | #5724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5650 `K <- (Al<=0.8, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #5668, #5701, #5722 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5707 `K <- (Ba<=0, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5754 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #5917 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5765, #5804 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5794 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #5852, #5858, #5914 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #5831 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #5918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5893 `K <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.1) [RHS<=0.4]` | #5897, #5900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5930 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #5946, #5960, #5983 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5938, #5939, #5955, #5956, #6035, #6037, #6043, #6055 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5989 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #6047, #6053, #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6113, #6238, #6245, #6256 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6468, #6469 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #6461 `Ca <- (Ba<=0, Si<=0.9) [RHS<=9]` | #6464, #6466 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #6470 `Ca <- (Al<=0.4) [RHS<=8]` | #6482, #6483 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #6479 `Ca <- (Al<=0.9, Na<=0.9) [RHS<=8]` | #6474, #6477 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6487 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6485 `Ca <- (ID<=9, K<=0.4, Na<=0.8) [RHS<=7]` | #6486, #6501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6530 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9) [RHS<=7]` | #6488, #6490, #6515, #6516, #6540 | sbilanciata × 5 |
| RHS=Ca, soglia 7 | #6542 `Ca <- (Al<=0.2, Mg<=0.9) [RHS<=7]` | #6491 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6494 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #6522, #6533 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6518 `Ca <- (K<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6498, #6517 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6524 `Ca <- (K<=0.2, Na<=0.7) [RHS<=7]` | #6503, #6504 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6529, #6531, #6538 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #6512 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6528, #6541 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571, #6603 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601, #6631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6565, #6572, #6609, #6623 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6550, #6604 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6552 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #6551, #6556 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6559 `Ca <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=6]` | #6630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6614 `Ca <- (K<=0.5, Na<=0.9, Si<=0.9) [RHS<=6]` | #6560, #6608, #6613 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6581 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #6561, #6569, #6605 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #6574 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #6566, #6621 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6567, #6634 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6576, #6590, #6592, #6598 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6607 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=6]` | #6585, #6615, #6633 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6596 `Ca <- (Al<=0.9, Ba<=0, Na<=0.9, Si<=0.8) [RHS<=6]` | #6594, #6595, #6617, #6618 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6599, #6600 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6611 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.9) [RHS<=6]` | #6610, #6624, #6628 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6612 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.9) [RHS<=6]` | #6627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6636 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #6695, #6699, #6804 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6689 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #6637, #6737 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6638, #6739, #6800, #6806, #6807 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6796 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #6639, #6740 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640, #6808 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6823 `Ca <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=5]` | #6641, #6738 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6644, #6650, #6673, #6717, #6763, #6789, #6830 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6710 `Ca <- (Na<=0, Si<=0.7) [RHS<=5]` | #6647 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667, #6744, #6745 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6653, #6654, #6748, #6760, #6801, #6826, #6827, #6828 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6658 `Ca <- (Al<=0.2, K<=0.9, Si<=0) [RHS<=5]` | #6698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6659 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #6672, #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6750, #6783, #6785, #6802 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6781 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6777 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6666, #6674, #6684, #6786 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6723 `Ca <- (Al<=0.9, ID<=9, Si<=0.2) [RHS<=5]` | #6668, #6821 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6669 `Ca <- (ID<=9, K<=0.4, Si<=0.3) [RHS<=5]` | #6724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6670 `Ca <- (ID<=9, K<=0.3, Si<=0.9) [RHS<=5]` | #6715, #6747 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6762 `Ca <- (Al<=0.5, Na<=0.4, Si<=0.7, Type<=1) [RHS<=5]` | #6675, #6752 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6677 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #6680, #6683 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6761 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #6678, #6751 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6755, #6765 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6681, #6685, #6794, #6825 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6790 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #6682, #6767 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6686, #6694, #6769 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688, #6693 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6692 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6770 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6703 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6711 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #6719, #6787, #6832 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6714 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #6779 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6754, #6758 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6720 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #6753 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6833 `Ca <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=5]` | #6721, #6793 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6725 `Ca <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=5]` | #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6756 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #6766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6831 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #6764, #6768 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6778 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=5]` | #6792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6811, #6813, #6814 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6845 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0) [RHS<=4]` | #6835, #6856 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6837, #6902, #6971, #7014 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #6904 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #6838, #6967, #7016 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6968 `Ca <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=4]` | #6840, #6905, #7017 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | #6846, #6848, #6857, #6859, #6885, #6886, #6919, #6933, #6939, #6961, #6963, #6985, #6987, #7009 | condizione ridondante × 7; sbilanciata × 7 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6976, #6977 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6852 `Ca <- (Mg<=0.9, Si<=0.1, Type<=4) [RHS<=4]` | #6861, #6906, #6965, #6970 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6858 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | #6860, #6962 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6949 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.4, Type<=1) [RHS<=4]` | #6862, #6907 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7013 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #6866 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913, #6975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6972 `Ca <- (K<=0, Na<=0.4, Si<=0.9) [RHS<=4]` | #6871 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6877 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=4]` | #6920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6903 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #6878, #6941, #6959 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6880 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #6993, #6994 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6883 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6981 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.9) [RHS<=4]` | #6889, #6930 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #6895 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6953 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=4]` | #6896, #6899 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6898 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6901 `Ca <- (Al<=0.9, ID<=9, Si<=0) [RHS<=4]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6946 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.5, Type<=0) [RHS<=4]` | #6914 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6964 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #6922 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6937 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6936 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #6966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6990 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6954, #6979 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7027 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #7022, #7024, #7316 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7025, #7071, #7231, #7322, #7388, #7439, #7468 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7026, #7029, #7069, #7072, #7315 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7277 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #7028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7031 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7032, #7142 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7161, #7331, #7335 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7160, #7274, #7324, #7376, #7417, #7424, #7425 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7271 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #7042, #7275 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7298 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.6, Type<=2) [RHS<=3]` | #7045, #7046, #7166, #7170, #7411, #7473 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7368 `Ca <- (Al<=0.7, K<=0.8, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7163, #7176, #7252, #7412 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7256 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=3]` | #7049, #7172, #7321, #7413, #7433 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7261, #7396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7052 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #7051, #7118, #7405 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7128, #7382 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7054 `Ca <- (ID<=1, K<=0.4, Si<=0.9) [RHS<=3]` | #7461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7055 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #7193, #7295 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7156, #7267, #7294, #7385, #7401, #7404, #7406 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7154, #7265, #7395 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7059 `Ca <- (ID<=3, K<=0.9, Si<=0.3) [RHS<=3]` | #7125, #7129, #7292, #7383, #7429 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7122, #7158, #7269, #7287, #7428 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7140 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #7061, #7445 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7362, #7375 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7196, #7199, #7357, #7358, #7381, #7419, #7426 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7235 `Ca <- (Al<=0.9, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=3]` | #7065, #7090, #7273 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7466 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=0.9) [RHS<=3]` | #7066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7067, #7165, #7280, #7281, #7283 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7409 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7068, #7171 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7075 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #7073, #7279, #7285 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7076 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #7082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7365 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7077, #7081, #7083, #7127, #7169, #7360, #7476 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7367 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7079, #7470 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7084 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #7085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7086 `Ca <- (Al<=0.4, K<=0, Na<=0.4, Si<=0.9) [RHS<=3]` | #7214 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7087 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #7343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7089 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7291 `Ca <- (ID<=9, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #7092, #7452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7093, #7168, #7420, #7479 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7094, #7095, #7167, #7174, #7175, #7177, #7194, #7253, #7264, #7278, #7297, #7408, #7475 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7197 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #7096, #7354 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7131, #7135, #7137, #7212 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7356 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #7099, #7341, #7377, #7391, #7427 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7184 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7217 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7104 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #7207 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7107 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #7210, #7211 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7208, #7218 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223, #7350 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7119 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.8) [RHS<=3]` | #7288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7293 `Ca <- (ID<=9, K<=0.9, Na<=0.5, Si<=0.3) [RHS<=3]` | #7124, #7430 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7126, #7229, #7318 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7136 `Ca <- (Al<=0, K<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7138 `Ca <- (Al<=0.1, K<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7204 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7402 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.7) [RHS<=3]` | #7155, #7266 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7403 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Si<=0.5) [RHS<=3]` | #7157, #7268, #7400 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7270 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #7159, #7407 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7336, #7380, #7423, #7471 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7254 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=3]` | #7173, #7180, #7186, #7464 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7179 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #7282 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7182, #7185, #7364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7300 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.2, Type<=4) [RHS<=3]` | #7183, #7369 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7190 `Ca <- (Al<=0.9, ID<=7, Si<=0) [RHS<=3]` | #7459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7361, #7370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7201 `Ca <- (Al<=0.3, K<=0.9, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7203 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7206 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7486 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #7213, #7347 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7233 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=3]` | #7227, #7299, #7416, #7436, #7440, #7474 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7302, #7415, #7435, #7477 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7237 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7241, #7242, #7243, #7247, #7296, #7305, #7309, #7310, #7414 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7307 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=3]` | #7246, #7304, #7306, #7312, #7313 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #7317 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #7248, #7249, #7250, #7251, #7319, #7323 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #7263 `Ca <- (ID<=9, K<=0.3, Na<=0) [RHS<=3]` | #7460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7289 `Ca <- (ID<=9, K<=0.3, Na<=0.8, Si<=0.7) [RHS<=3]` | #7290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7478 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7442 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.6) [RHS<=3]` | #7320, #7432, #7438 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7330 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.9, Type<=4) [RHS<=3]` | #7325, #7329 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7333 `Ca <- (Al<=0.8, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7337 `Ca <- (Al<=0.8, Na<=0.9, Si<=0, Type<=0) [RHS<=3]` | #7390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7485 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #7338 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7366 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7378 `Ca <- (Mg<=0.9, Na<=0, Si<=0.9, Type<=3) [RHS<=3]` | #7422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7389 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7398 `Ca <- (Al<=0.1, ID<=9, K<=0.3, Si<=0.7) [RHS<=3]` | #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7449 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7458 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #7454 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7480 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7696, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7490 `Ca <- (Al<=0, ID<=4, Na<=0.9) [RHS<=2]` | #8030, #8033, #8035, #8098, #8238, #8244 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7491 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #7549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7492 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #7887 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7495 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #7496, #7906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7499 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7785, #7862, #8056, #8124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7500 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7851, #7982, #8193 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7915 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #7501, #7831, #7853, #8059, #8198 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #8195 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.1, Type<=4) [RHS<=2]` | #7503, #7783, #7857, #7899 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7504, #7576, #7789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7919 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #7505, #7678, #7903, #8288 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7506, #7733, #7784, #7865, #8058, #8135, #8201 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7508, #7523, #7659, #7838, #8224, #8257, #8305, #8306 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7509, #7928, #8093, #8147 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8233 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7510 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7668 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7753, #8060, #8176, #8241 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8036 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=0.9) [RHS<=2]` | #7513, #8247 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8061 `Ca <- (ID<=9, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #7514, #7516, #7661, #7663, #8171, #8248 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8034 `Ca <- (Al<=0, ID<=9, K<=0.2, Na<=0.8) [RHS<=2]` | #7515, #7598 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7517 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0) [RHS<=2]` | #7521, #7522, #7552 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7519 `Ca <- (Ba<=1, ID<=9, Mg<=0, Si<=0.3) [RHS<=2]` | #7554, #7665, #8186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7660 `Ca <- (Al<=0.8, ID<=2, K<=0.9, Mg<=0.9, Si<=0.4) [RHS<=2]` | #7524, #8321 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7525, #7662, #8231, #8307 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8290 `Ca <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.8) [RHS<=2]` | #7526, #7579, #7731, #7905, #7971 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7818 `Ca <- (Fe<=0, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529, #7743 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7531, #7532, #7617, #7657 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8014 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #7533, #7634, #7658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8298 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7534, #7535, #7592, #7593, #7846, #7872, #7873, #8177 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7537 `Ca <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0) [RHS<=2]` | #7536, #7653, #7843, #7876, #8000, #8304 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7538 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #8001, #8042 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8213 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #7541, #8002 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7542 `Ca <- (Al<=0, K<=0.9, Na<=0.2, Type<=0) [RHS<=2]` | #7631 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7545 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #8020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7547, #7780, #8115, #8199 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7551 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #7553, #7555, #7922 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7557, #7564, #8073 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7558 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7811 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.9, Si<=0) [RHS<=2]` | #7559, #7920, #7925, #7979, #8072, #8077, #8079, #8080, #8081, #8236, #8259 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7814 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7560, #7563, #7703, #8076, #8216, #8285 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8219 `Ca <- (Al<=0.8, Mg<=0.7, Si<=0, Type<=1) [RHS<=2]` | #7561, #7709, #7712, #7713, #7714, #8223, #8312 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #8078, #8314 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7700 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7566, #7716 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7567 `Ca <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7751 `Ca <- (K<=0.9, Mg<=0.7, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7568, #7701, #7705, #7749, #7750, #7760, #7761, #7762, #8149, #8162 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7570 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7770 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #8215, #8258 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7583 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #7572, #7724 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7953 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8202 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #7575, #7791 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577, #7602, #7605, #7694, #8154, #8166 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7798 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #7578, #7732, #7799, #7823, #7897, #8015, #8138, #8280, #8281, #8286 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7580, #7767 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7958 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8200 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #7582 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7896 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.4, Si<=0) [RHS<=2]` | #7584, #8289 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7948 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.9) [RHS<=2]` | #7586, #7587, #7606, #7736 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7685 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7588, #7604, #7739, #7742, #7766 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7684 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7589, #7686, #7734, #7765, #8170 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8032 `Ca <- (Al<=0.4, ID<=9, K<=0, Na<=0.9) [RHS<=2]` | #7590, #7756, #8067 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7594, #8068 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8039 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #7595, #7596, #7597, #7754, #7820 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #8180 `Ca <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7755 `Ca <- (ID<=9, K<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #7601, #8071 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7609 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7608, #7679, #7680, #7681, #7682, #7690, #7763, #7959, #7960, #7961, #8167 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7968 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7610, #7612, #7614, #7615, #7740, #7942, #7967, #7970, #8165 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7611, #7675 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7613, #7693, #7966, #7969 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8004 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #7618 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8019 `Ca <- (K<=0.2, Na<=0, Si<=0.3, Type<=0) [RHS<=2]` | #7619, #7698 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7812 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #7620, #7715, #7978, #8016, #8085, #8272 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #8006 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #7622 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7623 `Ca <- (Al<=0.9, K<=0.1, Na<=0, Si<=0.4, Type<=1) [RHS<=2]` | #7636, #8046 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8010 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #7626, #7808 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7633 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #7638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7674 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7635, #8311 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7641 `Ca <- (Al<=0.7, ID<=9, Mg<=0, Na<=0.9) [RHS<=2]` | #7640, #7988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7642 `Ca <- (Al<=0, ID<=9, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8293, #8294 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7643 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7927, #7986, #8088, #8116 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7654, #7840, #7987, #8148 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7645 `Ca <- (Al<=0.5, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7989, #8089 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #7993, #8096, #8146 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7650 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7996, #8094 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7652 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7999 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8251 `Ca <- (Al<=0.8, ID<=9, K<=0, Si<=0.3) [RHS<=2]` | #7655 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7669 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #7656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8172 `Ca <- (ID<=6, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7664 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8240 `Ca <- (Al<=0.1, ID<=4, K<=0.9, Si<=0.5) [RHS<=2]` | #7666, #7886, #8066 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7672, #7764, #8153 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7676 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7738 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #7689, #7735, #7759, #8074, #8158, #8313 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7683 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7706, #7719, #8150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7692, #7695, #7741, #7768, #7769 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7691, #7826, #8267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7707 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.9, Type<=4) [RHS<=2]` | #7725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #8282 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7718 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #7720 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7722 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7723 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8291 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #8284 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8139 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7744, #7817, #7833, #7880, #8174, #8239 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7746, #7985 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8260 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7771, #7923, #7924, #8220, #8222, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #7787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8114 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773, #8190 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #7774, #8117, #8127, #8128, #8137 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7775, #7776, #7790, #8052, #8125, #8263 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7777 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #7779, #8208, #8209, #8264 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8265 `Ca <- (Al<=0.5, Ba<=1, K<=0.7, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7778, #8053, #8204, #8205, #8207 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #7781, #8129, #8136 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #7782, #8113, #8130 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7788 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #7965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7792 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #7821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7793 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #7794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8065 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #7795 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7797 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #7822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7805 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #7981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7809 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #7806, #8160 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7813 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #7921, #7983 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7830 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7825, #7861 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8123, #8206, #8266 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7828, #8050, #8054, #8120, #8270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7829 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7849, #7850, #8210 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8095 `Ca <- (Al<=0.7, ID<=9, K<=0.9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #7832, #7839, #7997, #8091, #8092 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7836, #7891, #8106, #8235, #8254 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8230 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #7841, #8255 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8141 `Ca <- (ID<=9, K<=0.1, Na<=0.1) [RHS<=2]` | #7844 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7878 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7845, #8297 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7864 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7852, #8126 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8055, #8057, #8118, #8122, #8131 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #8301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8102 `Ca <- (Al<=0.5, ID<=9, Si<=0) [RHS<=2]` | #7883, #8017, #8178, #8287 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7888 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #8185, #8300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7890 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #8175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944, #7954 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7895 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #8274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7908, #8069, #8070, #8181 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7911 `Ca <- (Al<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7977 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7929 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7926, #7990, #7991, #8090 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7930 `Ca <- (ID<=3, K<=0.6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7994 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7931 `Ca <- (ID<=9, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #7932, #7995 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7933 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7998 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7992, #8145 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7937 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=2]` | #7956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7938 `Ca <- (Al<=0.6, Ba<=2, Mg<=0, Na<=0.6, Si<=0.9) [RHS<=2]` | #7940, #7963, #8161 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8261 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #7939, #7957, #8086, #8320 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7943 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #7950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7951 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #7973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7952 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #7955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964, #8276 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7984 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8022 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #8045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8023 `Ca <- (K<=0, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #8316, #8317 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8083 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #8027, #8084 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8309 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8028, #8082 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #8037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8040 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8203, #8271 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8062 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #8253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8134 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #8119, #8133 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8152 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8157 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.1, Type<=4) [RHS<=2]` | #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #8278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8234 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #8227, #8232, #8249 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8229 `Ca <- (Al<=0.5, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #8252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8322 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #8324, #8430, #8436, #8451, #8620, #8783, #8913, #8954, #9060, #9069, #9075, #9109, #9191, #9221, #9293, #9294, #9326, #9454 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8325 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #9153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9151 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8327 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0) [RHS<=1]` | #9048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9129 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8329 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #8942 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8335, #8452 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8331 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #8453 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8362, #8454 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9065 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #8334, #8607 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8336 `Ca <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #9018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8337, #9019 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8338 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #8456, #8459, #8596 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9027 `Ca <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #8339, #8349, #8350, #8376, #8416, #8651, #8985, #9020, #9024 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8608 `Ca <- (Al<=0, ID<=9, Mg<=0.6, Na<=0.5) [RHS<=1]` | #8340, #9066, #9379 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8341 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #8460 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8367 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #8342, #8353, #8371, #8378, #8469, #8471, #8699, #9011, #9013, #9343 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #9292 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #8343, #8359, #8397, #8642, #8646, #8907, #8917, #8982, #9016, #9017, #9076, #9457 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #8344 `Ca <- (Al<=0.6, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #8346, #8361, #8604 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8614 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #8345, #8389, #8616, #9015, #9173, #9226, #9259, #9260, #9296 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8983 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #8348, #8352, #8360, #9028, #9043 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #8354 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #9025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9072 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #8355 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8356 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.3) [RHS<=1]` | #8458, #8598 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8358 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #9042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9237 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #8363, #8499, #8512, #8520, #9374 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9384 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #8364, #8513, #9045 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9385 `Ca <- (Al<=0, ID<=9, K<=0.2, Si<=0.2) [RHS<=1]` | #8365, #9046 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8366 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #8370, #8465, #8468, #8477, #8622, #8675, #8681, #8696, #8697, #8709, #9217, #9230, #9320, #9344, #9377, #9401, #9402, #9483 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #8372 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=0.9) [RHS<=1]` | #8470, #8707, #9108 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8374 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8375 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8415, #8667, #8685, #9002, #9040 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9391 `Ca <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #8380, #9232 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8690 `Ca <- (Al<=0.5, ID<=9, K<=0.2, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8381, #8688, #8689 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9382 `Ca <- (Al<=0.8, ID<=1, K<=0.3, Si<=0.9) [RHS<=1]` | #8382, #8433, #8522, #8523, #8525, #8621, #8680, #9007, #9029, #9231, #9240, #9321, #9373, #9394, #9397 | condizione ridondante × 10; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9001 `Ca <- (ID<=4, K<=0.9, Mg<=0.2, Na<=0.9, Si<=0.3) [RHS<=1]` | #8383, #8414, #8664, #8692, #9039 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8384 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8693, #8700 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #8698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8386 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8391 `Ca <- (ID<=5, K<=0.9, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #9174, #9227, #9262 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8392, #8676, #8683, #8702, #9256, #9257, #9275, #9298, #9299 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #8869 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8393, #9085, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8394 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8593 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #8395, #8443, #8647 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8421, #8641, #8656, #8996, #9014 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8398 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8399 `Ca <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.4) [RHS<=1]` | #8405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8988 `Ca <- (ID<=4, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8401, #8410, #8649, #8658, #9032 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9033 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.1, Si<=0.7) [RHS<=1]` | #8402, #9012 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9096 `Ca <- (ID<=2, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=1]` | #8403, #9175, #9178 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8404 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #8660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8994 `Ca <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8406, #8652, #9036 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8408, #8654, #9005, #9034, #9337 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8409 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.1, Na<=0.9, Si<=0.7) [RHS<=1]` | #8655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8412, #8980, #9031, #9261, #9264 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8413 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8661, #8665 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8417 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=1]` | #8671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8672 `Ca <- (Al<=0.2, ID<=8, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8418, #8420 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8419 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8422, #9334 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8424, #8575, #8579, #8586 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8462 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #8427, #8567, #8578, #9053 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9062 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #8429, #8494, #9063 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9242 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #8431, #9166 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8611, #9098, #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #9456 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #8435, #8617, #9073, #9180, #9327 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8437 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8517 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8439 `Ca <- (ID<=5, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8440 `Ca <- (ID<=6, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8441 `Ca <- (ID<=6, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8442, #8601, #9088, #9368 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8444 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8449 `Ca <- (ID<=9, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8445, #8633, #8636, #9091 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8447 `Ca <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8448 `Ca <- (ID<=9, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8638, #9089, #9362, #9363 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8455 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #8597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8473 `Ca <- (Al<=0, Ba<=1, K<=0.9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #9203 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8475 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #8478, #8757, #9148 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8935 `Ca <- (K<=0.9, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #8476, #8744, #8794, #8795, #8874, #8875, #8936, #8937, #8958, #8964, #9353, #9354, #9399 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8719 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8479, #8727, #9206 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8966 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #8480, #8489, #8752, #9250, #9461, #9478 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8481 `Ca <- (Al<=0, Ba<=1, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8867 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #8482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8484 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=0.9) [RHS<=1]` | #9404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8485 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8486 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8544, #8749 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8735, #8894 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8736 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8488, #8896 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8490 `Ca <- (Al<=0.3, Ba<=1, K<=0.4, Mg<=0.7, Si<=0.1) [RHS<=1]` | #9219, #9467 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9116 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.9) [RHS<=1]` | #8491, #8492, #9130, #9220, #9410 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8495 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=0.9, Si<=0.7) [RHS<=1]` | #8503, #8710, #9009 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9068 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #8497, #9077, #9328 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8500 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #9010 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9387 `Ca <- (Al<=0.1, ID<=9, K<=0, Si<=0.9) [RHS<=1]` | #8505 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9381 `Ca <- (Al<=0.2, ID<=9, K<=0, Si<=0.7) [RHS<=1]` | #8506, #9386 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9070 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #8507 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8508 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9390 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #8510 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9393 `Ca <- (Al<=0.2, ID<=2, K<=0.9, Si<=0.2) [RHS<=1]` | #8511 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9059 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #8519 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9398 `Ca <- (Al<=0.7, ID<=1, K<=0.9, Si<=0.4) [RHS<=1]` | #8524, #8892, #8975 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527, #8814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8821, #8839, #9123, #9302 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8535, #8826, #8854 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8853 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8530, #8820, #8830 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8831 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #8531, #9213 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8532 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=0.9, Type<=1) [RHS<=1]` | #8533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8865 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #8534 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8835 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.7) [RHS<=1]` | #8536, #8808, #9205 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8858 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.5) [RHS<=1]` | #8537, #8539, #8852, #8856 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8841 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8538 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8540 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8863 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=1]` | #8542 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8810 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8543, #9212 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9445 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8546, #8560 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8547 `Ca <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8879, #8883, #8911, #9311, #9407, #9418 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8787 `Ca <- (Al<=0.8, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8548, #8799 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #9244, #9309, #9310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8552 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.8, Si<=0, Type<=0) [RHS<=1]` | #8793, #9144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8887 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8553, #8797 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8554 `Ca <- (Ba<=1, Mg<=0.9, Na<=0, Si<=0.4, Type<=0) [RHS<=1]` | #8568, #8571, #8800, #8801, #8880, #8881, #8912 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8606 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #8555, #8564, #8570, #8728, #8968, #9049, #9051, #9182, #9193, #9198, #9224, #9422 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8556, #8721, #8729, #9083, #9463 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8559 `Ca <- (Ba<=0, K<=0.3, Mg<=0.9, Na<=0, Si<=0.6) [RHS<=1]` | #8726, #8775, #8842 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8561 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=1]` | #8798, #8918, #9157, #9313, #9415 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8562 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9434 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #8565, #9154 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9185 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #8573 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8576 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #8585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9183 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #8580 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8943 `Ca <- (Al<=0.1, Na<=0, Si<=0.6, Type<=1) [RHS<=1]` | #8588, #9235, #9425 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8945 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #8589, #9055, #9188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9190 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.4) [RHS<=1]` | #8591 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8619, #9044, #9295 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9267 `Ca <- (Al<=0, ID<=1, Si<=0.9) [RHS<=1]` | #8610 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8612 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #9171, #9239, #9258 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8615 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9101, #9176 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9103, #9297 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8623 `Ca <- (ID<=9, K<=0.9, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #8627, #8711, #9233, #9234 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8694 `Ca <- (Al<=0.8, ID<=5, K<=0, Mg<=0.9, Si<=0.6) [RHS<=1]` | #8628, #9276, #9277 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9378 `Ca <- (Al<=0.3, ID<=9, K<=0, Si<=0.3) [RHS<=1]` | #8630, #9383 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8631 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9004 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #8634, #8637, #8640, #9336 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8635 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8639 `Ca <- (Al<=0.3, ID<=9, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #8669, #9361 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8986 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8643, #8645, #8653, #8984 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8644 `Ca <- (Al<=0.9, ID<=9, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #9339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8648 `Ca <- (Al<=0.9, ID<=8, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #9332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8650 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8662 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8666, #8673 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8668 `Ca <- (Al<=0.9, ID<=9, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.5) [RHS<=1]` | #9357, #9358 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9392 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #8687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8691 `Ca <- (Al<=0.8, ID<=9, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #8708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8703 `Ca <- (Al<=0.5, ID<=9, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=1]` | #8706, #8992 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8712 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0, Si<=0.7) [RHS<=1]` | #9160, #9412 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8714 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8740, #8893, #9462 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9446 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0, Si<=0.5) [RHS<=1]` | #8718 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8782, #8804 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8723 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8807 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8731 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8733 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #8732, #8895 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8734 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #8813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #9470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8753 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.1) [RHS<=1]` | #8741, #9473 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9287 `Ca <- (K<=0.3, Mg<=0.9, Na<=0.3, Si<=0) [RHS<=1]` | #8742, #8743, #8780 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8746, #8897, #9471 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8751, #8845, #9146 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8756 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8761, #9147 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8760 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9325 `Ca <- (ID<=9, K<=0.9, Na<=0.1, Si<=0) [RHS<=1]` | #8763, #8802, #9442, #9448, #9449 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8768 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8764, #9150 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9120 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #8766 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8774 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.6, Na<=0, Si<=0.9) [RHS<=1]` | #9162, #9423 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9314 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9340 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #8786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9450 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.4, Si<=0) [RHS<=1]` | #8790 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9119 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #8791, #8792, #9251, #9356 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8805 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=1]` | #9204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #8811, #8812, #9216 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8857 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8818, #8825, #8833, #8849 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8819 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=1]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8823, #8832 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8834 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.8) [RHS<=1]` | #9211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8836 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8) [RHS<=1]` | #8843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9139 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #8837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #8844, #8848, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9416 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8850, #8851 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9218 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Si<=0.9, Type<=2) [RHS<=1]` | #8862, #9208 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8974 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #8868, #9023, #9452 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9084 `Ca <- (Al<=0.8, Fe<=0, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #8870, #8970, #8971, #9451 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8890, #8923, #8927, #8929 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8908, #8909, #9460 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8910, #8931, #9475, #9476 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8878 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8928 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8885 `Ca <- (K<=0.3, Mg<=0.9, Na<=0, Si<=0.9, Type<=0) [RHS<=1]` | #8919 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8899, #8916, #8925, #8930 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8924 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8921, #8922, #8926 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9322 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8891 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8903 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #8898, #9303 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8900 `Ca <- (Al<=0.2, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9481 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8905, #9477 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8906 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8915, #9301 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8914 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #9312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8933 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #9271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8934 `Ca <- (K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #9272, #9280, #9482 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8939 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.9, Type<=0) [RHS<=1]` | #9279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9285 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #8940, #9281 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8941 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #9286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8946 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #8951, #8952, #8987, #9099, #9329 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9243 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #8972 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8977 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9389 `Ca <- (Al<=0.3, ID<=9, K<=0.1, Si<=0.1) [RHS<=1]` | #8978 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8979 `Ca <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9105 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8990 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #9000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8993 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #9338 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8997 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #9333 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8999 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #9038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9008 `Ca <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #9022, #9026 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #9369 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9071 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0) [RHS<=1]` | #9079, #9366, #9436, #9437 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #9090 `Ca <- (Al<=0.3, ID<=9, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #9364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9095 `Ca <- (ID<=1, K<=0.8, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9107, #9172, #9265, #9278 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9097 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9170 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9106 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9263 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #9125, #9133, #9134, #9143, #9247, #9306 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9118 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #9249 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9121 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #9444, #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9131 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=1]` | #9132, #9155, #9307 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9159 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9164 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #9315 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9169 `Ca <- (Al<=0, Ba<=0, ID<=9, Mg<=0.6, Na<=0.9) [RHS<=1]` | #9255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9177 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #9179, #9266 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9199 `Ca <- (K<=0.2, Na<=0, Si<=0.2, Type<=0) [RHS<=1]` | #9200, #9225 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9207 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #9209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9246 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #9215 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #9365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9283 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9316 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #9317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9330 `Ca <- (ID<=2, K<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9335 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9359, #9360 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9345 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #9347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9346 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=1]` | #9348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9409 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9349, #9408 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9411 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0) [RHS<=1]` | #9350 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9421 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9351 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9371 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9484 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9403 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9485 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #9487, #9503, #9504, #9505, #9510, #9513, #9529, #9530, #9564, #9578, #9582, #9583, #9645, #9646, #9648, #9649, #9687, #9689, #9738, #9739, #9750, #9786, #9817, #9818, #9819, #9929, #9935, #9968, #9979, #9981, #9983, #9984, #9989 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9683 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #9489, #9539, #9610, #9710, #9759, #9864, #9871 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #9490 `Ca <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0]` | #9545, #9550, #9668 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9492 `Ca <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #9875, #9906 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9493 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #9498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9692 `Ca <- (Al<=0, ID<=1, Mg<=0.6, Na<=0.9) [RHS<=0]` | #9494, #9546, #9909 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9985 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #9495, #9531, #9541, #9552, #9591, #9592, #9732, #9761 | condizione ridondante × 8 |
| RHS=Ca, soglia 0 | #9497 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9509, #9567, #9696, #9735, #9918, #9967 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9507 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0]` | #9590, #9798, #9841 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9514 `Ca <- (Al<=0, ID<=5, Mg<=0.5, Na<=0.5, Si<=0.6) [RHS<=0]` | #9555, #9702, #9727 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9521 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9704, #9765, #9940 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9690 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9523, #9934 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9685 `Ca <- (Al<=0, ID<=2, Mg<=0.9, Na<=0.3) [RHS<=0]` | #9526, #9527, #9528, #9691, #9717, #9728, #9729, #9986, #9993 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9532 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9556, #9720, #9721, #9949, #9973 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9533 `Ca <- (Al<=0.1, ID<=6, Mg<=0, Na<=0.4, Si<=0.3) [RHS<=0]` | #9766, #9879, #9887, #9902, #9904, #9936 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9686 `Ca <- (Al<=0, ID<=3, Mg<=0.6, Na<=0.5) [RHS<=0]` | #9538, #9572, #9573, #9616, #9758 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #9542 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=0]` | #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9543 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.1, Si<=0.2) [RHS<=0]` | #9767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9878 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9548, #9733, #9855, #9905 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9566 `Ca <- (ID<=2, K<=0.9, Mg<=0, Na<=0.1) [RHS<=0]` | #9549, #9557, #9558, #9560, #9571, #9576, #9577, #9667, #9669, #9681, #9682, #9868, #9876, #9881, #9903, #9959, #9970, #9972 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #9964 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9551 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9562, #9595, #9596, #9597, #9600, #9602, #9603, #9604, #9607, #9608, #9618, #9636, #9637, #9638, #9639, #9640, #9641, #9642, #9651, #9657, #9660, #9662, #9673, #9674, #9675, #9677, #9695, #9697, #9698, #9699, #9725, #9726, #9744, #9745, #9746, #9752, #9754, #9757, #9774, #9806, #9807, #9811, #9812, #9813, #9815, #9823, #9833, #9863, #9890, #9891, #9901, #9922, #9950, #9997, #9998 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #9565 `Ca <- (ID<=1, K<=0.9, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9609 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9622, #9678, #9707 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9611 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #9643, #9659, #9676, #9713, #9862, #9880, #9939 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9684 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #9612 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9620 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #9711 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9624 `Ca <- (Al<=0.3, ID<=3, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0]` | #9652, #9656, #9706, #9715, #9743, #9775, #9776, #9777, #9860, #9866, #9894, #9920, #9945, #9946, #9947 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 0 | #9982 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #9647, #9655 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9773, #9913, #9956, #9988, #9991 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #9703 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #9856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9751 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9705, #9805, #9999 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9760 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #9708, #9857, #9858, #9869 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #9709 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #9742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9712 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #9872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9952 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #9764, #9978 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9975 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #9779, #9976 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9785 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9859 `Ca <- (Ba<=0, ID<=4, K<=0, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #9861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9870 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9873 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #9885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9877 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #9884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9882 `Ca <- (Ba<=0, ID<=4, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #9886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9916 `Ca <- (ID<=3, K<=0, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #9896, #9938, #9942, #9944 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10009 `Ba <- (Type<=9) [RHS<=3]` | #10001, #10003, #10005, #10006, #10007 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10156 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #10011, #10012, #10030, #10040, #10080, #10111, #10162, #10187 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10017, #10032, #10069 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10016 `Ba <- (Al<=0.7, Na<=0, Si<=0.9) [RHS<=2]` | #10231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10018 `Ba <- (ID<=9, Si<=0.2) [RHS<=2]` | #10035, #10055, #10056, #10082 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10203 `Ba <- (Al<=0.1, K<=0.7, Na<=0.9) [RHS<=2]` | #10022, #10095, #10124 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10122 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10026 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #10205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10029 `Ba <- (Al<=0.9, Si<=0.4, Type<=0) [RHS<=2]` | #10113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10247 `Ba <- (ID<=9, Na<=0.9, Si<=0.9) [RHS<=2]` | #10033 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10110 `Ba <- (Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #10036, #10057, #10208, #10214 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10045 `Ba <- (Al<=0.4, K<=0.7, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #10046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10048 `Ba <- (K<=0.1, Na<=0.9, Type<=2) [RHS<=2]` | #10200, #10201 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10049 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #10159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10053 `Ba <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=2]` | #10143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10163 `Ba <- (Si<=0.2, Type<=0) [RHS<=2]` | #10054 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10168 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.9) [RHS<=2]` | #10061, #10146, #10147 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10062 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #10248 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10220 `Ba <- (K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10067 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10072 `Ba <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.6) [RHS<=2]` | #10101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10073 `Ba <- (Al<=0.9, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10142 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10140 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10244 `Ba <- (K<=0.1, Si<=0.9) [RHS<=2]` | #10079 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10190 `Ba <- (Ca<=2, Na<=0.6, Si<=0.9, Type<=4) [RHS<=2]` | #10084 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10212 `Ba <- (Al<=0.9, Ca<=3, Mg<=0.9, Na<=0.5) [RHS<=2]` | #10085 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10090 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10094 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10148 `Ba <- (Al<=0.1, K<=0) [RHS<=2]` | #10096 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10121 `Ba <- (Al<=0.9, K<=0.6, Si<=0.4) [RHS<=2]` | #10099 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10100 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #10125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10219 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10105 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10106 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10170 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10118 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5) [RHS<=2]` | #10204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10119 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0.9) [RHS<=2]` | #10213 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10123 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10128 `Ba <- (Al<=0.2, K<=0.9, Na<=0.7, Si<=0.7) [RHS<=2]` | #10130, #10131 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10132, #10141, #10149, #10151 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10136 `Ba <- (K<=0.9, Na<=0.9, Si<=0.9, Type<=3) [RHS<=2]` | #10137, #10139, #10167, #10249 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10144 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.2) [RHS<=2]` | #10157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10158 `Ba <- (K<=0.1, Mg<=0.9, Na<=0.9) [RHS<=2]` | #10173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10165 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.9) [RHS<=2]` | #10196, #10226 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10175 `Ba <- (Al<=0.1, Ca<=1, K<=0.7) [RHS<=2]` | #10177, #10197, #10223 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10209 `Ba <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=2]` | #10227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10210 `Ba <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #10228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10222 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10282, #10362, #10641 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10255 `Ba <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1]` | #10342, #10366, #10659 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10278 `Ba <- (Al<=0.9, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10256, #10270, #10528 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10257 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.9, Type<=4) [RHS<=1]` | #10292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10263, #10264, #10383, #10390, #10413, #10573, #10639, #10671, #10675 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10262 `Ba <- (Al<=0.1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10277, #10490 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10268 `Ba <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10487, #10523, #10550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10269 `Ba <- (Ca<=2, ID<=9, Mg<=0.9, Na<=0.2) [RHS<=1]` | #10287, #10388, #10606 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10272 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10276 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #10527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10324, #10597, #10602, #10630, #10656 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10280, #10562, #10567, #10569, #10623 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10493 `Ba <- (ID<=9, K<=0.9, Si<=0.1) [RHS<=1]` | #10281, #10554 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10302, #10322, #10323, #10428, #10467, #10621, #10650, #10652, #10653, #10654, #10655 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #10509 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10304, #10306, #10503 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10511 `Ba <- (Al<=0.9, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #10305, #10329, #10334 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10561, #10622 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10311 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10312 `Ba <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10500 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10314 `Ba <- (Al<=0.8, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10364, #10464 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10315, #10316, #10522, #10658 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10317 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #10529, #10530, #10552 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10325 `Ba <- (Al<=0.1, ID<=4, Na<=0.9, Type<=0) [RHS<=1]` | #10459, #10460 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10683 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #10326, #10457, #10461 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10330 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #10688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10518 `Ba <- (K<=0.9, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10355 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10443 `Ba <- (Al<=0.2, Ca<=2, Mg<=0.9, Si<=0.2) [RHS<=1]` | #10356 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10640 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10358, #10359, #10360, #10386, #10501, #10660 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10363 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10367, #10463, #10465, #10466, #10470 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10686 `Ba <- (Al<=0.8, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10372, #10373, #10685, #10689 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10387, #10633 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10375, #10382, #10450, #10519, #10687 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10408 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #10447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10409 `Ba <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10449, #10507 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10521 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10453 `Ba <- (Al<=0.4, ID<=9, K<=0.1) [RHS<=1]` | #10456, #10563, #10579, #10629, #10632 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10577 `Ba <- (ID<=1, K<=0.9, Na<=0.6) [RHS<=1]` | #10462 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10468 `Ba <- (Al<=0.4, ID<=9, Na<=0.7, Si<=0.9) [RHS<=1]` | #10502 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10557 `Ba <- (Al<=0.6, ID<=9, Si<=0.3) [RHS<=1]` | #10471, #10560, #10651 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10495 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10496 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10544 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #10603 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10649 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10605, #10609, #10611, #10612 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10661 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10681 `Ba <- (Ca<=2, ID<=3, Na<=0.5) [RHS<=1]` | #10638, #10670 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10673 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10744 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #10694, #10695, #10757, #10766, #10767, #10770, #10852, #10859, #10863, #10903, #10913, #10914 | condizione ridondante × 12 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10696, #10754, #10755, #10769 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #10699 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #10701, #10745, #10752, #10753, #10768, #10783, #10797, #10828, #10884, #10887 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10733 `Ba <- (Al<=0.1, ID<=9, K<=0.7, Na<=0.1) [RHS<=0]` | #10751 | condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #10943 `Fe <- (Type<=9) [RHS<=1]` | #10937, #10939, #10940, #10941 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #10945 `Fe <- (Al<=0.2, ID<=9, Na<=0.9) [RHS<=0]` | #11038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10946, #10989, #11039 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11089 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #10947, #10990, #11033, #11040 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #11109, #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10949 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #11162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10950 `Fe <- (ID<=3, Si<=0) [RHS<=0]` | #11161 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10951 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #10952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10968 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #10953, #10954, #10957, #10975, #10983, #10999, #11011, #11061, #11114 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #10984 `Fe <- (Al<=0.4, Mg<=0.9, Si<=0.2) [RHS<=0]` | #10955, #10969, #10976 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #10956, #11012, #11122 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10958 `Fe <- (Mg<=0.1, Na<=0.9) [RHS<=0]` | #11118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11013, #11054 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10970, #11136 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11068 `Fe <- (Al<=0.2, Ca<=1, Na<=0.9) [RHS<=0]` | #10962, #10966, #10981, #11030, #11042, #11043, #11059, #11111 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11102 `Fe <- (ID<=9, Mg<=0.9, Na<=0.8) [RHS<=0]` | #10963, #10987, #11063, #11100 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #10972, #10980, #10997, #11010, #11103, #11112, #11121, #11146, #11150 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10973 `Fe <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0]` | #11143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #11015, #11049 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #10979, #11116 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #10982 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11079 `Fe <- (K<=0.1, Mg<=0.9, Na<=0.9) [RHS<=0]` | #10986, #11073, #11138 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10988 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #11093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10991, #11120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11056 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #10992 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11066 `Fe <- (ID<=9, K<=0.2, Si<=0.9) [RHS<=0]` | #10993, #10995, #11037, #11065, #11142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #10994, #11004, #11062, #11064 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11130 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #10996, #11117, #11127, #11128, #11132, #11164, #11165 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11000 `Fe <- (Al<=0.7, Ca<=1, Na<=0, Si<=0.9) [RHS<=0]` | #11001, #11029, #11096, #11106 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11003 `Fe <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=0]` | #11002, #11006 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11129 `Fe <- (ID<=9, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0]` | #11005, #11045, #11110 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11007 `Fe <- (Al<=0.2, Mg<=0.9, Type<=1) [RHS<=0]` | #11041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086, #11092 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11134 `Fe <- (Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=0]` | #11009, #11016, #11044, #11137, #11139, #11144 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11018 `Fe <- (Al<=0.3, ID<=9, Mg<=0.9) [RHS<=0]` | #11046 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11084 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #11019, #11051, #11108 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11020 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #11021, #11141 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11025, #11067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11069 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #11035, #11090 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11036 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #11082 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11077 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #11047, #11088, #11123, #11125 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11157 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #11048, #11155 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11058 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #11098, #11166 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060, #11149 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11071 `Fe <- (Ca<=1, ID<=9, Mg<=0.9, Type<=0) [RHS<=0]` | #11131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11076 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #11124, #11126 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11099 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11115 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.9) [RHS<=0]` | #11104, #11113 | sbilanciata × 2 |
| RHS=Type, soglia 6 | #11176 `Type <- (Ba<=9) [RHS<=6]` | #11171, #11173, #11174, #11175 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11177 `Type <- (K<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11179, #11185, #11188, #11191 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #11178 `Type <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=5]` | #11180, #11189, #11192 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #11198 `Type <- (Al<=0, K<=0.5, Si<=0) [RHS<=4]` | #11195, #11196, #11197, #11199, #11201, #11202, #11203, #11204, #11205, #11207, #11209, #11212, #11213 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 4 | #11206 `Type <- (Al<=0.2, Mg<=0.4, Na<=0, Si<=0.3) [RHS<=4]` | #11200, #11208 | condizione ridondante × 2 |
| RHS=Type, soglia 3 | #11214 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #11216, #11217, #11218, #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 2 | #11223 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #11220, #11221, #11229, #11238, #11247, #11257, #11258, #11263, #11271, #11288 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #11237 `Type <- (Al<=0, K<=0, Si<=0) [RHS<=2]` | #11222, #11224, #11225, #11226, #11228, #11231, #11233, #11235, #11240, #11241, #11243, #11245, #11249, #11251, #11256, #11259, #11261, #11262, #11264, #11266, #11267, #11268, #11272, #11274, #11281, #11283, #11284, #11285, #11289, #11290, #11291, #11292, #11293 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 2 | #11239 `Type <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=2]` | #11227, #11252, #11254, #11269, #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #11232 `Type <- (Al<=0, Ca<=2, Na<=0.3, Si<=0) [RHS<=2]` | #11230, #11234, #11236, #11242, #11248, #11250, #11255, #11260, #11265, #11270, #11276, #11279, #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 4 |
| RHS=Type, soglia 2 | #11246 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #11278 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #11286 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #11253, #11275 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11387 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #11294, #11313, #11326, #11401 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11295 `Type <- (ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1]` | #11302, #11388 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11315 `Type <- (ID<=3, K<=0.9, Na<=0.8) [RHS<=1]` | #11296, #11297, #11310, #11327, #11331, #11335, #11389, #11407 | sbilanciata × 8 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11372, #11375, #11395, #11397 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11299 `Type <- (Al<=0.9, ID<=9, Na<=0) [RHS<=1]` | #11316, #11328, #11391, #11406 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11376, #11396 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11325, #11386, #11408 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11304 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #11305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11306 `Type <- (Al<=0.2, ID<=6, Na<=0.7) [RHS<=1]` | #11349 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11307 `Type <- (Al<=0.8, Ca<=1, ID<=3) [RHS<=1]` | #11369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11336, #11347, #11390 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11356 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #11311, #11324, #11385 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11321, #11339, #11348, #11398, #11399 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11344, #11346, #11362, #11404 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11366 `Type <- (Al<=0.9, ID<=1) [RHS<=1]` | #11319, #11342, #11358, #11378 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11329 `Type <- (Al<=0, Ca<=3, Na<=0, Si<=0) [RHS<=1]` | #11322, #11323, #11341, #11355, #11359, #11363, #11411, #11412 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11377 `Type <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.5) [RHS<=1]` | #11330, #11354 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11374 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #11332, #11371 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11393 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11337, #11345 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11338 `Type <- (Ca<=1, ID<=9, Na<=0.6, Si<=0.4) [RHS<=1]` | #11392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11382, #11410 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11368 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #11360, #11361 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11370 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #11383, #11394 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11384, #11400 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11550 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #11413, #11535, #11553, #11562, #11633, #11639 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11551 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #11414, #11634 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11424 `Type <- (ID<=1, Si<=0) [RHS<=0]` | #11415, #11418, #11421, #11431, #11432, #11433, #11438, #11439, #11455, #11456, #11460, #11461, #11463, #11464, #11465, #11469, #11471, #11472, #11475, #11477, #11478, #11481, #11483, #11487, #11488, #11493, #11494, #11497, #11498, #11499, #11501, #11502, #11504, #11505, #11506, #11513, #11514, #11515, #11517, #11518, #11520, #11531, #11532, #11539, #11541, #11542, #11543, #11545, #11546, #11547, #11559, #11560, #11561, #11564, #11565, #11568, #11570, #11571, #11572, #11573, #11574, #11575, #11577, #11578, #11581, #11582, #11584, #11585, #11586, #11587, #11588, #11590, #11594, #11595, #11596, #11597, #11598, #11599, #11600, #11601, #11603, #11606, #11610, #11611, #11612, #11614, #11619, #11620, #11629, #11632, #11637, #11645, #11646, #11647 | condizione ridondante × 94 |
| RHS=Type, soglia 0 | #11554 `Type <- (ID<=3, K<=0.4, Na<=0.2) [RHS<=0]` | #11416, #11635, #11641 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11642 `Type <- (ID<=5, Na<=0.1, Si<=0.7) [RHS<=0]` | #11417, #11555, #11636, #11644 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #11557 `Type <- (ID<=2, K<=0.9, Na<=0.2) [RHS<=0]` | #11419, #11538, #11563, #11638 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #11420 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #11422, #11500 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11522 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11423 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11556 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #11425, #11430, #11440, #11529, #11579 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11450 `Type <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11426, #11434, #11527 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11428 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #11436, #11442, #11452, #11457, #11510, #11549, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11429 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11437, #11454 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11435 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #11486, #11492, #11616 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11443 `Type <- (ID<=3, Mg<=0, Na<=0.7, Si<=0.9) [RHS<=0]` | #11453, #11523, #11530 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11444 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #11448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11447 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.9) [RHS<=0]` | #11508, #11621 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11449 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=0.9) [RHS<=0]` | #11509, #11622 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11511 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #11458, #11484, #11485, #11495, #11589, #11615 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11459 `Type <- (Al<=0, ID<=5, K<=0.4, Na<=0.9) [RHS<=0]` | #11468, #11470, #11496, #11533, #11544, #11592, #11593, #11608, #11625 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11466 `Type <- (Al<=0.2, ID<=8, K<=0.4, Na<=0) [RHS<=0]` | #11519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11473 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #11474, #11548 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11476 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #11479 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11482 `Type <- (Ca<=2, ID<=3, K<=0, Mg<=0.2, Si<=0.3) [RHS<=0]` | #11534, #11540 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11618 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #11489, #11491, #11623 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11503 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #11580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11567 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #11507, #11558, #11591, #11607, #11617 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11526 `Type <- (Al<=0.3, ID<=5, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11521, #11524 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11525 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11537, #11566, #11613, #11626 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11569 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11602 `Type <- (ID<=5, K<=0.4, Mg<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11624 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #11627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6459 | `Ca <- (Type<=2) [RHS<=9]` | 2208 |
| 6462 | `Ca <- (Na<=0.9) [RHS<=9]` | 2039 |

Copertura: Cov(A→B) = 75.24%, Cov(B→A) = 85.24%; il minimo è 75.24%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 7027 regole riduce il termine quadratico di circa **2.7 volte** ((11648/7027)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4278 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_1/soglia_9/rfd_potate_glass_86_1_soglia_9.csv`
