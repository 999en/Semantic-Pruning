# Potatura semantica delle RFD — glass_43_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_43_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 6506 |
| RFD rimosse | 5142 |
| Riduzione | 44.1% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 6506 |
| Cluster con più di una RFD | 1255 |
| Cluster da una sola RFD | 5251 |
| RFD con donor set vuoto (non fuse) | 4532 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.21x |

## Lettura del risultato

La riduzione è 44.1% (5142 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1255 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=0.9. Cluster di 10 regole; rappresentante scelta: #3998 `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3958 | `K <- (Al<=0.9, Ca<=1, Na<=0.9, Si<=0.9, Type<=4) [RHS<=0.9]` | 5 | 390 | 0.4630 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3998 | `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]` | 4 | 400 | 0.4668 | 0.0000 | **rappresentante** |
| 3999 | `K <- (Ca<=1, Na<=0.8, Si<=0.9, Type<=4) [RHS<=0.9]` | 4 | 389 | 0.5689 | 0.0275 | sbilanciata (somma distanze 0.5689 contro 0.4668) |

La regola #3958 ha 5 attributi LHS contro 4 di #3998, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 56 regole; rappresentante scelta: #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8609 | `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | 4 | 4 | 1.2000 | 0.0000 | sbilanciata (somma distanze 1.2000 contro 0.0000) |
| 8619 | `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | 4 | 4 | 1.2000 | 0.0000 | sbilanciata (somma distanze 1.2000 contro 0.0000) |
| 9102 | `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | 4 | 4 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #9102 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #8609 (1.2000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #30 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #15, #17, #21, #38 | condizione ridondante × 4 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #16, #18, #32, #41, #43 | condizione ridondante × 5 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #42, #44 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #25 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #45 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #31 `Na <- (ID<=4, K<=0.2, Mg<=0, Si<=0.1) [RHS<=0.9]` | #37 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #88 `Na <- (Al<=0.5, ID<=4, Mg<=0, Si<=0.1) [RHS<=0.8]` | #64 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #124 `Na <- (Al<=0.1, ID<=8, Si<=0) [RHS<=0.7]` | #119, #120, #123, #132, #133 | condizione ridondante × 5 |
| RHS=Na, soglia 0.6 | #156 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #137, #138, #140, #151, #152, #157, #158, #162, #171, #173 | condizione ridondante × 10 |
| RHS=Na, soglia 0.6 | #141 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=0.9, Si<=0.1) [RHS<=0.6]` | #142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #183 `Na <- (Al<=0.1, ID<=9, K<=0.1, Mg<=0.1, Si<=0) [RHS<=0.5]` | #184, #185, #186, #192, #206 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 0.4 | #211 `Na <- (Al<=0.1, ID<=9, Mg<=0, Si<=0) [RHS<=0.4]` | #209 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #229 `Na <- (Al<=0.1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #220 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #447 `Mg <- (Al<=0.5, ID<=9, K<=0.1, Si<=0) [RHS<=0.9]` | #236, #237, #278, #288, #304, #305, #331, #350, #372, #375, #378, #379, #398, #456 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #267 `Mg <- (Al<=0, ID<=9, K<=0, Na<=0.9) [RHS<=0.9]` | #238, #269, #279, #284, #322, #408, #409, #431, #432, #433, #444, #450 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.9 | #241 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #293, #489 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #250 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #415 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #260, #346, #428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #266 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #292 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #455 `Mg <- (Al<=0, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.9]` | #291, #376 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #454 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #301, #390, #400 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #382 `Mg <- (Al<=0.3, Ca<=1, ID<=9, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #302, #371 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #480 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #307, #380, #381 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #453 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #311 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #312 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #313, #385, #386 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #317 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #319 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #355, #443, #445, #459, #479 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #324 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #327, #470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #414 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=0.9, Si<=0.4) [RHS<=0.9]` | #342, #343, #344, #345, #419, #462 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #360 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #367, #406 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #469 `Mg <- (Ca<=1, K<=0.2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #488 `Mg <- (Ca<=1, ID<=9, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #490, #491 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #493 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #516, #542, #549, #588, #592, #594, #609, #615, #642, #672, #674 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4; sbilanciata × 2 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #614, #650, #652 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #511 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #531 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #512 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #528, #530, #546 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #513 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #529, #547 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #514 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #523 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #524 `Mg <- (Al<=0.1, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.8]` | #521 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #552 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #525, #566, #587, #653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #541 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #651 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #667, #673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #657 `Mg <- (Ca<=1, K<=0.3, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682, #791 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #684 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #713 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #753, #754 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #781 `Mg <- (Al<=0, ID<=4, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #709, #790, #792 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #720, #746, #758, #773, #774, #780, #783, #793 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #785 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #721 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #722 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #723 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #745, #776 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #727 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #786, #788, #789 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882, #1011 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1002 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #883, #917, #984, #992, #995 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #884, #971, #986, #1012 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #944 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #890, #898, #922, #930, #932 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1010 `Mg <- (Al<=0, Ca<=1, ID<=3, Na<=0.2) [RHS<=0.5]` | #912, #966, #1023 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #916, #927, #1018, #1022 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #925 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #928, #1021 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1051 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #1070, #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1072 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.4]` | #1086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1073 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #1085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1150, #1153, #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1117 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #1140 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1119 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1127, #1175 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1188 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1128 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1146, #1155, #1166 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #1179 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #1154 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1162 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #1159, #1183 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1257 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #1189, #1190, #1219 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #1260 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #1205 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1217 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #1249 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1246 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #1230, #1231, #1266 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #1299 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #1275 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1383, #1464, #1471, #1526, #1544, #1620, #1640 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1378, #1465, #1479, #1527, #1637 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1379, #1467, #1468, #1481, #1529, #1638 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1353 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #1373, #1385, #1438, #1462, #1513, #1517, #1555, #1556, #1582, #1618, #1619, #1642, #1668 | condizione ridondante × 13 |
| RHS=Al, soglia 0.9 | #1355 `Al <- (ID<=9, K<=0.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #1478, #1586 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1356 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=0.9]` | #1477, #1484, #1584 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519, #1525, #1587 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522, #1549, #1576, #1653 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1390, #1634 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1564 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #1365, #1367, #1483, #1531, #1538, #1539, #1562, #1565, #1622 | sbilanciata × 6; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1528 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1376, #1426, #1427, #1482, #1569 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1497 `Al <- (Na<=0, Si<=0.9, Type<=0) [RHS<=0.9]` | #1368, #1393, #1400, #1424, #1493, #1547, #1548, #1575 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #1369 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #1399, #1607 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1371 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #1594 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374, #1377, #1570 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382, #1432, #1433, #1459, #1503, #1561, #1621 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1381, #1398, #1404 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1384, #1511, #1540, #1566, #1659 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1405, #1430, #1455, #1491, #1498, #1559, #1568, #1589, #1609, #1648, #1654 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514, #1665 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1406 `Al <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1414, #1442, #1623 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1408, #1443, #1501, #1578, #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1409, #1412, #1441, #1444, #1475, #1480, #1509, #1543, #1552, #1572, #1574, #1624, #1628 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1410 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #1626, #1629 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1411, #1417 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1449 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #1419, #1423, #1425, #1457, #1510, #1546 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1434 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #1420, #1421, #1502 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1436, #1554, #1610, #1657 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1439 `Al <- (Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1489, #1553, #1557 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1451, #1453, #1545, #1674 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1639 `Al <- (Ca<=0, ID<=9, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #1463, #1532, #1534, #1563, #1643, #1644, #1645 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1469, #1474, #1476 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1542 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1470, #1487, #1541 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1473, #1523, #1585 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1485 `Al <- (Ba<=0, ID<=8, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1614, #1615 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1486 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1603 `Al <- (Ca<=1, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1505 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1521 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1581 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1512, #1580, #1646, #1677, #1678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1518 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #1588 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1571 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1596 `Al <- (ID<=4, K<=0.9, Na<=0.1) [RHS<=0.9]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1671 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1611, #1613 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1773 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #1681, #1788 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1703 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #1682, #1711, #1737, #1760, #1789, #1796, #1797, #1798, #1904 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1683, #1812, #1849 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1685 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #1690, #1699, #1726, #1745, #1746, #1782, #1815, #1899 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1702, #1704, #1732, #1763, #1811, #1847, #1848, #1870, #1873, #1886, #1887, #1888, #1898, #1905, #1906, #1907 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1705, #1714, #1722, #1723, #1724, #1733, #1734, #1735, #1736, #1762, #1790, #1791, #1792, #1858, #1908, #1911 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1715 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1891, #1894, #1895, #1896, #1897, #1912 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1721 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #1804, #1827, #1830, #1840, #1843 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1806, #1831, #1834, #1853, #1877, #1889, #1916, #1919 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1742, #1776, #1778, #1826, #1837, #1839, #1842, #1865, #1867, #1900 | condizione ridondante × 10 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1764, #1845, #1854, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1770, #1810, #1926 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1771 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #1823, #1835, #1861 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1820 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #1852, #1915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1959 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #1934, #1937, #1980, #1990, #2006, #2028, #2034, #2036, #2043, #2185, #2204 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #2140 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #1936, #1939, #2205 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1943 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #1952, #1998, #2001, #2019, #2021, #2084, #2098, #2123, #2141, #2154, #2225 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1945, #2012, #2023, #2083, #2085, #2104, #2157, #2158, #2224, #2229 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #1949, #2054, #2138, #2148, #2150, #2166, #2169, #2194, #2201 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #2100 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #1954, #1964, #1989, #2014, #2122, #2149, #2155, #2191, #2223 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2133, #2134, #2145, #2146 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1957 `Al <- (Ba<=0, ID<=2, K<=0.3, Na<=0.2) [RHS<=0.7]` | #2071, #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1958 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #2151, #2183 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1971, #1981, #2037, #2167, #2187, #2202 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1963 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1982, #2038, #2196 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1965 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2165, #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1972 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1969, #2159, #2160, #2163, #2189 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1973 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2164, #2203 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2153 `Al <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1992, #1994, #2022 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2041 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2052, #2053, #2058, #2079, #2097, #2101, #2135, #2147, #2156, #2168, #2192, #2210, #2227 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1997 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Si<=0) [RHS<=0.7]` | #2152 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2099 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2015 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2016, #2105 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2017, #2103, #2107, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2018, #2086 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2092 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #2024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2109, #2195, #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2188 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #2144 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2230, #2233, #2236, #2296, #2317, #2458, #2468, #2469, #2472, #2474, #2539, #2541 | condizione ridondante × 12 |
| RHS=Al, soglia 0.6 | #2298 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #2231, #2232, #2263, #2305, #2306, #2313, #2318, #2373, #2392, #2393, #2394, #2421, #2433, #2434, #2466 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2331 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2234, #2340 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2333 `Al <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.6]` | #2235, #2341 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2245 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #2239, #2246, #2257, #2290, #2309, #2311, #2355, #2403, #2436, #2524, #2528 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2254, #2256, #2258, #2259, #2267, #2286, #2288, #2370, #2402, #2409, #2456, #2481, #2512 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2260 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #2378, #2405, #2418 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2297, #2310, #2399, #2420, #2475, #2502, #2538, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2268, #2315, #2391, #2404, #2407, #2482, #2492, #2503, #2504, #2521 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489, #2494 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2280 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2467, #2484, #2510 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2388 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2520 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #2312, #2314 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2316 `Al <- (Ba<=0, ID<=5, K<=0.3, Na<=0.1, Si<=0.9) [RHS<=0.6]` | #2328, #2354 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2332 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #2345, #2349, #2395, #2396, #2398, #2439, #2444, #2445, #2483, #2495, #2498, #2505, #2506, #2508, #2514 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.6 | #2491 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #2346, #2440, #2496 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2497 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #2347, #2442 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2348 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2389, #2390 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2356 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #2443, #2501 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2381, #2408, #2519 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2602 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2549, #2728, #2750, #2760 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2575, #2576, #2609, #2740 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2658 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #2574, #2600, #2614, #2704, #2718, #2757, #2762 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2587, #2732, #2744 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2613 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #2580, #2620, #2624, #2660, #2674, #2683, #2684, #2695, #2696, #2702, #2707, #2743, #2761, #2763, #2768, #2783, #2784 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #2590 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #2651, #2717, #2722, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #2678 `Al <- (ID<=1, K<=0, Na<=0.9, Si<=0.3) [RHS<=0.5]` | #2622, #2625, #2657, #2692, #2706, #2731, #2782 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2749 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2649, #2698, #2709 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2682 `Al <- (ID<=9, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #2685, #2691, #2697, #2708, #2724 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2737 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #2705, #2781 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2742, #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2789 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #2786, #2856, #2863, #2865 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #2794 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2868, #2883, #2907, #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2812 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #2838, #2839, #2876, #2922, #2923 | condizione ridondante × 5 |
| RHS=Al, soglia 0.4 | #2815 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #2842, #2867, #2872, #2874, #2935 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2937 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #2969, #2976 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3292 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3100, #3145, #3149, #3174, #3206, #3267, #3321, #3339 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3106, #3125, #3257 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3107 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3112 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3123, #3124, #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #3136 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #3148, #3180, #3210, #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3137 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #3192, #3226 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208, #3209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3165 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3193, #3194, #3244, #3248, #3249, #3254, #3278, #3291, #3303, #3304, #3310, #3311 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #3170 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3204, #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3264 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3354, #3355, #3366, #3369, #3375, #3388, #3392, #3393, #3394, #3403, #3429, #3431, #3456, #3462, #3468, #3480, #3483, #3499, #3501, #3508, #3530, #3533, #3548, #3549, #3550, #3553, #3563, #3597, #3618, #3621, #3625, #3627, #3629, #3632 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607, #3610 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3391, #3396, #3404, #3453, #3485, #3491, #3591, #3634 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3395 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #3400, #3430, #3465, #3469, #3556 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3399 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #3555, #3559, #3596 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3432 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #3466, #3542 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3489, #3592 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3544 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0, Mg<=0.1, Na<=0.6) [RHS<=0.8]` | #3561, #3562, #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3674 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #3686, #3691, #3692 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730, #3755, #3756, #3758 | condizione ridondante × 5 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3792, #3793, #3804, #3816, #3829 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3998 `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]` | #3930, #3937, #3939, #3950, #3958, #3969, #3999, #4018, #4029 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3932, #3971, #3985 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3938, #3940, #3951, #3952, #3955, #3975, #3976, #3978, #3979, #3990, #3991, #3994, #4020 | condizione ridondante × 14 |
| RHS=K, soglia 0.9 | #3941 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=0.9]` | #3949, #4000, #4017, #4019 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #3965 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #3942, #3946, #3966, #3967, #3986, #3987 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3984 `K <- (Al<=0.5, Ca<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3944, #3945 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #3982, #4025, #4028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3956 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #3953, #3977, #3989, #3992, #3993 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3959 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #3954, #3964, #3974, #4002, #4009, #4014 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #4004 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #3960, #3997, #4003, #4005, #4007, #4010, #4011, #4012 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3962 `K <- (Ca<=0, Si<=0.9) [RHS<=0.9]` | #3968, #3981, #3988, #3996, #4015, #4016 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #4013 `K <- (Al<=0.3, Ba<=2, Ca<=1, Si<=0.6) [RHS<=0.9]` | #3963, #4008 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #4023 `K <- (Ba<=1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.9]` | #3983, #4001, #4024, #4026 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #4006 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #4022, #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4033, #4161 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4034 `K <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #4050, #4124, #4125, #4184 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4035, #4156, #4275 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4037, #4047, #4057, #4114, #4120, #4148, #4160, #4162, #4189 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4177 `K <- (Ba<=0, Ca<=8, Mg<=0.4, Na<=0.9, Si<=0.3) [RHS<=0.8]` | #4038 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4039, #4051, #4056, #4059, #4118, #4187, #4235, #4255 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #4108 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #4040 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4110 `K <- (Ca<=1, ID<=9, Si<=0.5) [RHS<=0.8]` | #4041, #4086, #4087, #4088, #4103, #4140, #4218, #4219, #4220, #4245, #4246, #4259 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4171, #4197 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4090, #4129, #4144, #4151, #4210, #4268 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #4045 `K <- (Al<=0.9, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.8]` | #4207 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4169 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #4048, #4053 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4049 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #4158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4273 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #4052, #4227 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4170 `K <- (Al<=0, Ca<=1, Na<=0.9, Type<=4) [RHS<=0.8]` | #4054 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4055, #4107, #4116, #4186, #4199, #4200, #4243 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4061, #4115, #4173, #4178, #4179, #4192, #4193, #4225, #4228, #4260 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4112, #4121, #4190 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4065, #4101, #4130, #4202 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4174 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4167 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4068, #4069, #4095, #4139, #4157, #4206, #4251, #4274 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4091 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #4070, #4269 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4266 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4204 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4076 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #4236, #4237, #4239 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4248 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4229 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #4079, #4080, #4083, #4172 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4176 `K <- (Ba<=0, Ca<=5, Mg<=0.4, Na<=0.8, Si<=0.9) [RHS<=0.8]` | #4082, #4175 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4084, #4135 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4284 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #4092, #4093, #4136, #4153, #4211, #4212 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4099 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #4233, #4254 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4142 `K <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4102, #4141, #4244, #4281 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4109 `K <- (Ca<=0, ID<=9, Si<=0.9) [RHS<=0.8]` | #4214, #4215, #4222, #4258, #4264 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4111, #4257, #4267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4113 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=0.6, Type<=4) [RHS<=0.8]` | #4182, #4224, #4226 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4181 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4117, #4183 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4188 `K <- (Al<=0.3, Ba<=0, Ca<=6, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4119, #4154, #4159 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4132, #4234 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4127 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #4133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4128 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #4216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4138 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #4163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4147, #4155 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4262 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #4150, #4165, #4166, #4232, #4240, #4250 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4238 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.8]` | #4164, #4168, #4231, #4249 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4180 `K <- (Al<=0.9, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4209, #4230, #4252, #4253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4198 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4265 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4223 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #4256, #4263 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4285, #4286, #4333, #4334, #4391, #4443, #4572 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4287, #4441, #4489 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4289 `K <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4435 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4291, #4411, #4412, #4413, #4500, #4513, #4520, #4521, #4653 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4292, #4293, #4414, #4416, #4501, #4515, #4516, #4519, #4553, #4654 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4504, #4697 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4383, #4384, #4541, #4578, #4621, #4659, #4682, #4698, #4712 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4297 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4318, #4355, #4381, #4487, #4658, #4711 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4298, #4445, #4598 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4646 `K <- (Ca<=1, Na<=0.9, Si<=0.3, Type<=4) [RHS<=0.7]` | #4299, #4344, #4349, #4404, #4433, #4439, #4474, #4562, #4564, #4660, #4692 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4395 `K <- (Al<=0.2, Ca<=1, Na<=0.9, Si<=0.6) [RHS<=0.7]` | #4300, #4434 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4397 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4301, #4350, #4438, #4529, #4566, #4571, #4647, #4663, #4693 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4302, #4317, #4319, #4470, #4577 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4622 `K <- (Al<=0.3, Ba<=0, Ca<=2, ID<=9, Si<=0.4) [RHS<=0.7]` | #4303, #4304, #4336, #4514, #4655 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4374, #4376, #4602 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4308 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4618 `K <- (Al<=0.2, Ca<=0, ID<=9) [RHS<=0.7]` | #4310, #4311, #4312, #4313, #4315, #4322, #4353, #4392, #4422, #4423, #4447, #4467, #4468, #4486, #4490, #4492, #4530, #4542, #4551, #4552, #4580, #4614, #4620, #4683, #4696, #4708, #4709, #4710, #4723, #4730, #4731 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4326, #4337, #4388, #4473, #4502, #4586, #4612 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4316 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4320, #4608, #4667, #4668, #4680, #4694, #4718 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4321, #4325, #4421, #4559, #4606, #4631, #4656, #4714 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4361 `K <- (Al<=0.4, Ca<=0, Si<=0.2) [RHS<=0.7]` | #4323, #4585, #4705 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4637 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4633 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4628 `K <- (Ca<=0, Na<=0.4, Type<=0) [RHS<=0.7]` | #4335, #4373, #4375, #4555, #4583, #4584, #4588, #4732 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4339 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #4340, #4625, #4685, #4686, #4690 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4372, #4617, #4626, #4627, #4691 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4346 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4345, #4366, #4570, #4573, #4575 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4365, #4565, #4574, #4576, #4664, #4716 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4719 `K <- (Ca<=0, Na<=0.5, Si<=0.9) [RHS<=0.7]` | #4348, #4402, #4700 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4499 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4351, #4557 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4390 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #4352, #4607 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4488 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #4354, #4385, #4462 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4706 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4398, #4399, #4635, #4672, #4677 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4678 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4400, #4403, #4554 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4360 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #4396, #4720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4378, #4601, #4629, #4643 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4368 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4369 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.7]` | #4604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4526 `K <- (Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.1) [RHS<=0.7]` | #4370, #4528 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4371, #4465, #4466, #4475, #4477, #4478, #4480, #4484, #4661, #4662, #4665, #4666 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4550, #4707 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4729 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #4387, #4505, #4724 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4389, #4444, #4452, #4493, #4517 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4703 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #4401, #4461, #4481, #4632, #4634, #4642, #4649, #4695, #4722, #4734 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4406 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4407 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4410 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=0.9) [RHS<=0.7]` | #4518 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4415, #4431, #4540, #4615, #4623 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4419, #4459, #4483 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4424 `K <- (Ca<=1, ID<=6, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4508, #4650 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4429, #4469, #4545, #4657 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4652 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #4430, #4506, #4507, #4616 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4699 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4432, #4455, #4479, #4494, #4563, #4568, #4581, #4603 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4437, #4594 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4453 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #4449, #4491 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4450 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #4454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4463 `K <- (Al<=0.9, Ba<=0, ID<=1) [RHS<=0.7]` | #4619, #4624 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4476 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #4464 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4471 `K <- (Al<=0, Ba<=0, Mg<=0.9) [RHS<=0.7]` | #4611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4496 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.7]` | #4495, #4561, #4600, #4638, #4674 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4639 `K <- (Al<=0.4, Ca<=1, Si<=0.2, Type<=4) [RHS<=0.7]` | #4497, #4558, #4675 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4547 `K <- (Ca<=0, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4498, #4609, #4701 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4509 `K <- (Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4590 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4510 `K <- (Ba<=0, ID<=5, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4567 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4525 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.2) [RHS<=0.7]` | #4591, #4592, #4593, #4595 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4597 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #4532, #4544, #4726 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4539 `K <- (Ba<=0, ID<=2, Si<=0.9, Type<=0) [RHS<=0.7]` | #4533 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4538 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #4534 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4599 `K <- (Al<=0.1, Ba<=0, ID<=9, Si<=0.2) [RHS<=0.7]` | #4535, #4536 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4640, #4676, #4704 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4560, #4630, #4673, #4679 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4687 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5161 `K <- (Ca<=0, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4736, #4896, #4898, #5242, #5249, #5280 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #5497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #4840, #4928, #5284, #5490 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5058 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #4742, #4982, #5006 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5452 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5159, #5190, #5191, #5349 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5495 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #4744, #4775, #4869, #5111, #5285, #5369 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4918 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #4745, #4747, #4748, #4920, #5048, #5050, #5051, #5086, #5217, #5220, #5221, #5229, #5238, #5370, #5415, #5430 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5049 `K <- (Al<=0.9, Ca<=1, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4749, #4922 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4921 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #4750, #4752, #5053, #5054, #5089, #5225, #5228, #5371, #5372, #5387, #5411, #5428, #5429 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4751, #4914, #4965, #5087, #5219, #5226, #5230, #5291, #5292, #5293, #5335, #5341, #5426 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5384 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #4753 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4999 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4754, #4756, #4974, #5101, #5105, #5118, #5122, #5338 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4993 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4755, #4759, #4968, #5214 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4757 `K <- (Al<=0.2, ID<=8, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4758 `K <- (Al<=0.5, ID<=7, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4765, #5099 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4760 `K <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4768, #4841, #4969, #5296 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4761, #4842, #4930, #4975 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4762 `K <- (Al<=0.7, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5098, #5215, #5216 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4763 `K <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5093, #5094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4764 `K <- (Al<=0.8, ID<=9, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4973, #5102, #5121, #5218 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4766 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5055, #5100 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4770 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.9) [RHS<=0.6]` | #4791, #5247, #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4820, #4824, #4951, #5393 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #4773, #4785, #4827, #4829, #4952, #5025, #5239, #5329, #5332, #5451, #5470 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #5148 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4774, #5397 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4777 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #4776, #5340, #5356, #5385, #5417 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4778 `K <- (Ba<=0, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #5388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5016, #5276, #5390 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4847, #4852, #4868, #4891, #4904, #4949, #4960, #4962, #5033, #5065, #5160, #5313, #5314, #5319, #5320, #5321, #5323, #5324, #5368, #5377, #5378, #5380, #5400, #5401, #5420, #5424, #5449, #5450, #5467, #5468 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #4783 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4786, #4843, #5202, #5333, #5350 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #4983, #5473 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #5472 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4953, #5008, #5009, #5255, #5262, #5331, #5458 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4863, #5250, #5267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4794 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5299 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #4795, #4797, #4798, #4802, #4805, #4813, #4814, #4872, #4873, #4874, #4923, #4937, #4938, #4986, #5017, #5047, #5078, #5112, #5166, #5167, #5243, #5288, #5290, #5303, #5355, #5373, #5374, #5382, #5383, #5389, #5406, #5407, #5409, #5414, #5493, #5498 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4825, #4939, #5011, #5499 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4799 `K <- (Ca<=1, ID<=4, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4800, #4925, #5097, #5282, #5283 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4801 `K <- (Ca<=1, ID<=3, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4924, #4989, #5107 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4927 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #4803, #4994 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #5233 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4806 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4908, #4995, #5123 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5403 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #4807, #4917, #4919, #5052, #5108, #5168, #5386 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4808 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #4945, #5079, #5194, #5260 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4900 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #4809, #4810, #4894, #4902, #5070, #5072, #5143, #5155, #5156, #5158, #5196, #5245, #5256, #5257, #5258, #5277, #5310, #5311, #5312, #5379, #5381, #5421, #5422, #5469, #5471, #5475 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4865 `K <- (Al<=0.9, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4864, #5268 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5200 `K <- (Al<=0, Ca<=2, Na<=0.4, Type<=4) [RHS<=0.6]` | #4816, #5357 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5316 `K <- (Al<=0, Ca<=1, Si<=0.9, Type<=3) [RHS<=0.6]` | #4817, #5315 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4818 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=0.9, Type<=0) [RHS<=0.6]` | #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4823, #4950, #5005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4860 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #4826, #4859, #4961, #5073, #5075, #5077, #5145, #5169, #5170, #5188, #5198, #5207, #5209, #5210, #5325, #5351, #5453 | condizione ridondante × 17 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4828, #4855, #5149, #5178, #5444, #5457, #5459 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #4830, #5416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4831, #4832, #4833, #5104, #5478 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #5482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4936 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #4837, #4909, #4970, #5116, #5126 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4848 `K <- (Ca<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #4867, #5248, #5252, #5392 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4849 `K <- (Ca<=0, Mg<=0.4, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4854, #5358, #5443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4853 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #5146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #4954, #5030, #5062, #5326, #5353 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5177, #5438 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4861, #5080, #5171, #5193, #5197, #5273, #5431 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5271 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #4862, #4897, #5018, #5307 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5083 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #4866, #4933, #4935, #5084, #5270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4870 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #5375 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4871 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #4913, #5408 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #5014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5015, #5266 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5019 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #4885, #5304, #5305, #5306, #5342 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4886 `K <- (Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.6]` | #5360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5174 `K <- (Al<=0.9, Ba<=0, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #4887, #5203, #5204, #5206 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4890, #4903, #4981, #5366 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5352 `K <- (Al<=0.3, Ba<=2, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #4892, #4958, #5192, #5440, #5446 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5064 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #4893, #5037, #5039, #5040, #5046, #5061, #5063, #5348, #5365, #5367 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #4895, #5044, #5060, #5068, #5141, #5347, #5362, #5363 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4899 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #5151, #5246, #5474 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254, #5264 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5029 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5071 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5235 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #4912, #5095, #5287, #5496 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4915 `K <- (Al<=0, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.6]` | #5165, #5289, #5405, #5413 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4964 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #4932, #5012 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4948 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #4956, #5003, #5461 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5088, #5212, #5227, #5294, #5336, #5427 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5223 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4967, #5001, #5092, #5211, #5213, #5295 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4971, #4972, #5119, #5120, #5477 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976, #4977 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5460 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #4978, #5433 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4985 `K <- (Ca<=1, ID<=5, Na<=0.9, Si<=0.3) [RHS<=0.6]` | #5339 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4988 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5337 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5129 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4998, #5476 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5184 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5007, #5010, #5183, #5185, #5187 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5172, #5236, #5432 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5396 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #5022, #5173, #5237, #5272 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5031 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #5465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5045, #5066, #5067, #5343, #5361, #5364 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5182 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5038, #5042, #5043, #5179, #5181, #5344, #5345, #5346, #5439, #5441, #5442, #5445 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #5279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5090 `K <- (Ba<=0, ID<=6, Mg<=0.4, Na<=0.9, Si<=0.5) [RHS<=0.6]` | #5091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5106 `K <- (Al<=0, Ca<=1, ID<=9, Si<=0.9) [RHS<=0.6]` | #5114, #5115 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5134 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5124, #5125, #5492 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5132 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5127, #5489 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5131 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #5486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5286, #5491 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5265 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #5139, #5481 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #5205 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5195 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #5269 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5222 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #5224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5240 `K <- (Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #5448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5253 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5261, #5263 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5404 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5436 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5503 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #5570, #5586, #5587, #5654, #5655, #5660, #5694 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5562 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.5]` | #5505, #5506, #5507, #5508, #5540, #5573, #5574, #5576, #5604, #5605, #5611, #5612, #5613, #5623, #5625, #5666, #5686, #5729, #5730, #5751, #5752, #5753 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.5 | #5509 `K <- (Al<=0.1, ID<=8, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #5537, #5603, #5624, #5628, #5689 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5640 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5511, #5544, #5621, #5682, #5692 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #5513 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5514, #5543, #5626, #5685, #5693 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5516 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #5571, #5575, #5648 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5523 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #5517, #5518, #5531, #5532, #5545, #5550, #5551, #5568, #5578, #5581, #5614, #5647, #5652, #5653, #5662, #5669, #5675, #5677, #5698, #5699, #5702, #5719, #5720 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #5524 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #5555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5525 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #5590, #5597, #5600, #5633 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5588 `K <- (Ca<=0, ID<=1, Mg<=0) [RHS<=0.5]` | #5526, #5527, #5591, #5607, #5645, #5659, #5664, #5665, #5671, #5672, #5673, #5690, #5691, #5749 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5535, #5596, #5679 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5696 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #5533, #5674 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5707 `K <- (Ba<=0, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5536, #5680 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5538 `K <- (Al<=0, Ba<=0, ID<=8, Mg<=0.1, Na<=0.9) [RHS<=0.5]` | #5541, #5577, #5687, #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #5747 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #5546 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5552 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #5566, #5569, #5661, #5700, #5718 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #5553 `K <- (Ca<=0, Mg<=0, Na<=0.9, Type<=0) [RHS<=0.5]` | #5554, #5564, #5572 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5557 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #5706, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5559 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #5592, #5608, #5724, #5741 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5561 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #5710, #5738 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5589 `K <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0) [RHS<=0.5]` | #5670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5629, #5630, #5642, #5704, #5705, #5711, #5715, #5716, #5733, #5737, #5740 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5762 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5759, #5841, #5846, #5862, #5864, #5872, #5894 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5807 `K <- (Ca<=1, Mg<=0, Na<=0, Si<=0.7) [RHS<=0.4]` | #5760, #5776, #5777, #5808, #5810, #5811, #5813, #5814, #5834, #5835, #5838, #5866, #5877, #5883, #5884, #5885, #5886, #5887, #5888, #5893, #5896, #5897, #5899, #5900, #5906 | a parità di distanza, si tiene la prima nell'ordine del file × 15; condizione ridondante × 10 |
| RHS=K, soglia 0.4 | #5797 `K <- (Ca<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=0.4]` | #5761, #5790, #5830, #5868, #5875 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #5773 `K <- (Ca<=0, ID<=9, Mg<=0, Na<=0.4) [RHS<=0.4]` | #5764, #5767, #5774, #5794, #5798, #5799, #5801, #5802, #5803, #5805, #5823, #5824, #5825, #5827, #5828, #5890, #5910, #5926, #5927, #5928 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.4 | #5769 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5837, #5867 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5793 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.7, Si<=0.2) [RHS<=0.4]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5804, #5915 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5831 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #5918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5847 `K <- (Al<=0.1, Mg<=0, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.4]` | #5863 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5917 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #5852, #5858, #5903, #5914 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #5860 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.6, Si<=0.7, Type<=0) [RHS<=0.4]` | #5874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5861 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.4]` | #5876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5938 `K <- (Al<=0.7, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5933, #5939, #5956, #5967, #6035, #6048 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5945 `K <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.3]` | #5936, #5937, #5954, #6036 | condizione ridondante × 4 |
| RHS=K, soglia 0.3 | #5940 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.3]` | #5959, #5962, #5970, #5972, #6017, #6025 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #5943 `K <- (Al<=0, Ba<=0, ID<=9, Mg<=0, Type<=0) [RHS<=0.3]` | #5963, #6032 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5955, #6037, #6043, #6055 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5969 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5974 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #5978, #6004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5975 `K <- (Al<=0, Ba<=0, ID<=4, Si<=0.2) [RHS<=0.3]` | #6014, #6042, #6059 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5989 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #6047, #6053, #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #6090 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6069, #6071, #6072, #6076, #6078, #6108, #6110, #6112, #6125, #6129, #6132, #6135, #6236, #6237, #6252 | condizione ridondante × 15 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6073, #6113, #6238, #6245, #6256, #6268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6084 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0) [RHS<=0.2]` | #6128, #6136, #6137, #6138, #6141, #6143, #6144, #6145, #6169, #6172, #6174, #6179, #6180, #6181, #6188, #6199, #6201, #6202, #6203, #6204, #6206, #6207, #6208, #6209, #6212, #6217, #6218, #6220, #6224, #6230, #6232, #6248, #6249, #6250, #6251 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.2 | #6225 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #6173, #6175 | condizione ridondante × 2 |
| RHS=Ca, soglia 9 | #6461 `Ca <- (Ba<=0, Si<=0.9) [RHS<=9]` | #6464 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #6463 `Ca <- (K<=0.9, Type<=3) [RHS<=9]` | #6469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6474 `Ca <- (K<=0.9, Na<=0.9) [RHS<=8]` | #6479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6519 `Ca <- (ID<=9, K<=0.3) [RHS<=7]` | #6485 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6488, #6497, #6515 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #6492 `Ca <- (Mg<=0.9, Na<=0.6) [RHS<=7]` | #6490, #6530, #6540 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #6494 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6518 `Ca <- (K<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6498, #6517 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6506 `Ca <- (ID<=6, Na<=0.9) [RHS<=7]` | #6507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6535 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #6509, #6512 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #6527 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #6510 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6528, #6541 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6523 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #6524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6529 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6563, #6575 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6565, #6609, #6623 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6550 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6551 `Ca <- (Al<=0.9, K<=0.3, Si<=0.1) [RHS<=6]` | #6552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6554, #6634 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6614 `Ca <- (K<=0.5, Na<=0.9, Si<=0.9) [RHS<=6]` | #6560, #6595, #6596, #6610, #6613, #6624 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6574 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #6621 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6590, #6598 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6585 `Ca <- (Ba<=0, Na<=0.6, Si<=0.9) [RHS<=6]` | #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6587 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.6) [RHS<=6]` | #6631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6592 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6628 `Ca <- (Al<=0.4, K<=0.4, Si<=0.9, Type<=4) [RHS<=6]` | #6594, #6611 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6633 `Ca <- (Na<=0.6, Si<=0.9, Type<=1) [RHS<=6]` | #6599, #6600, #6607, #6632 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6629 `Ca <- (Al<=0.1, Na<=0.4) [RHS<=6]` | #6603 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6612 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.9) [RHS<=6]` | #6627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6617 `Ca <- (Ba<=0, K<=0.9, Mg<=0.9, Si<=0.9) [RHS<=6]` | #6618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6636 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #6649, #6695, #6699, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #6637 `Ca <- (Al<=0.9, ID<=4, Na<=0.4) [RHS<=5]` | #6737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6796 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #6639 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6789 `Ca <- (K<=0.9, Na<=0.8, Si<=0.1) [RHS<=5]` | #6644, #6673, #6720, #6753, #6763, #6830 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6650, #6717 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6651 `Ca <- (Al<=0.1, Na<=0.3, Si<=0.9) [RHS<=5]` | #6696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667, #6744, #6745 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6826, #6827, #6828 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6659 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #6672, #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6661 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #6662, #6687, #6698 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #6736 `Ca <- (Al<=0.3, K<=0, Mg<=0.9) [RHS<=5]` | #6663, #6772 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6750, #6783, #6785, #6802 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6778, #6781 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6831 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #6666, #6764, #6768, #6777 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6786 `Ca <- (K<=0.9, Na<=0.6, Si<=0.2) [RHS<=5]` | #6674, #6684, #6718, #6754, #6758 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6676, #6721 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6681, #6756 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6682 `Ca <- (Al<=0.5, K<=0.9, Na<=0.9, Si<=0.3) [RHS<=5]` | #6757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6683, #6685, #6792, #6794 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6688 `Ca <- (K<=0.5, Na<=0.2, Si<=0.7, Type<=0) [RHS<=5]` | #6693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6803 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #6691, #6810 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6734, #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6739, #6806, #6807 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6705 `Ca <- (ID<=9, K<=0.1) [RHS<=5]` | #6715, #6747 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6742, #6825 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6760, #6801 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6710 `Ca <- (Na<=0, Si<=0.7) [RHS<=5]` | #6712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6714 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #6719, #6787, #6832 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6723 `Ca <- (Al<=0.9, ID<=9, Si<=0.2) [RHS<=5]` | #6821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6725 `Ca <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=5]` | #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6741 `Ca <- (K<=0.9, Mg<=0.9, Type<=0) [RHS<=5]` | #6728 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6795 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.9) [RHS<=5]` | #6730, #6749 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6759 `Ca <- (Al<=0.9, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=5]` | #6784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6761 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #6766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6811, #6814 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6813 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #6816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6820 `Ca <- (ID<=8, Na<=0.4, Si<=0.9) [RHS<=5]` | #6819, #6822 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6837 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #6902, #6971, #7014 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #6838 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #6904, #6966, #6967, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 4 | #6839 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #6865, #6943 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6840 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #6905, #6968, #7017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | #6846, #6848, #6857, #6858, #6859, #6860, #6886, #6895, #6896, #6899, #6919, #6939, #6963, #7009 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6962, #6976, #6977 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6906 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.1) [RHS<=4]` | #6852, #6878, #6959 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6936 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #6856, #6872 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6970 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #6861, #6903, #6941, #6965 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6862 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #6923 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7012 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.4, Type<=3) [RHS<=4]` | #6866, #6921, #7013 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6908, #6910, #6911, #6914 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6875 `Ca <- (Al<=0.1, Ba<=0, Na<=0.9, Si<=0.5, Type<=2) [RHS<=4]` | #6907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6945 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #6876, #6922, #6964 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6880, #6884, #6960, #6993, #6994 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #6882 `Ca <- (Al<=0.1, K<=0.3, Na<=0.1, Type<=0) [RHS<=4]` | #6942, #7010 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6883 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6985 `Ca <- (Ba<=2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=4]` | #6885, #6933, #6961, #6987 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6889 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.9) [RHS<=4]` | #6981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6890 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=4]` | #6980 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6891 `Ca <- (K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897, #7008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6898, #7003, #7006 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6937 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6930 `Ca <- (Al<=0.1, ID<=7, Si<=0.9, Type<=0) [RHS<=4]` | #6996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6953, #6991 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7000 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=4]` | #6978, #6986, #7001 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6979 `Ca <- (Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7075, #7178, #7279, #7285, #7316 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7024 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=3]` | #7027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7439 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7025, #7031, #7064, #7228, #7231, #7322, #7388, #7468 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7026 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.8, Na<=0.2) [RHS<=3]` | #7029, #7069, #7071, #7072, #7315, #7441 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7035 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #7461 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7169, #7360, #7365 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7160, #7324, #7417, #7424, #7425 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7271 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #7042, #7336, #7380, #7423, #7471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7298 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.6, Type<=2) [RHS<=3]` | #7045, #7046, #7047, #7166, #7411, #7473 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7368 `Ca <- (Al<=0.7, K<=0.8, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7078, #7252, #7367 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7049, #7172, #7256, #7302, #7321, #7413, #7415, #7433, #7435, #7477 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7051 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #7050, #7052, #7396, #7405 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7058, #7156, #7294, #7401, #7404, #7406 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7154, #7287, #7395, #7428 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7129 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #7059, #7159, #7407 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7375 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7096, #7099, #7196, #7199, #7337, #7341, #7356, #7357, #7358, #7377, #7381, #7390, #7391, #7419, #7426, #7427, #7483 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #7065 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7466 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=0.9) [RHS<=3]` | #7066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7067, #7165, #7170, #7179, #7187, #7280, #7281, #7282, #7283 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7068, #7094, #7095, #7167, #7171, #7174, #7180, #7194, #7253, #7254, #7264, #7297, #7409, #7464, #7475 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #7467 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #7073 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7470 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #7074, #7284 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7082 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #7076, #7079, #7163, #7176, #7412 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7080, #7300 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7081 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7083, #7127, #7371, #7476 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7084 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #7085, #7086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7087 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #7451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7088 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #7114, #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7168 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.9, Type<=3) [RHS<=3]` | #7093, #7479 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7131, #7135, #7137, #7212, #7447 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7184, #7392 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7217 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7161 `Ca <- (K<=0.9, Mg<=0.9, Na<=0) [RHS<=3]` | #7103, #7277, #7378, #7486, #7487 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7107 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #7104, #7211 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7209 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7208, #7218 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225, #7351 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7485 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #7113, #7223, #7338, #7350 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7115 `Ca <- (Al<=0.2, ID<=3, K<=0.3, Na<=0.3) [RHS<=3]` | #7155, #7292, #7397, #7402, #7429 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7116 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Na<=0.2) [RHS<=3]` | #7455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7157 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Si<=0.5) [RHS<=3]` | #7117, #7293, #7398, #7399, #7400, #7403, #7430, #7453 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7261 `Ca <- (ID<=2, K<=0.3, Na<=0.9) [RHS<=3]` | #7118 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7119 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.8) [RHS<=3]` | #7288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7123 `Ca <- (ID<=9, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7383 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #7125 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7126, #7229, #7318 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7132 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #7214, #7301, #7478 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7141 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #7136, #7149, #7200, #7257, #7349, #7352, #7361, #7370 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7138 `Ca <- (Al<=0.1, K<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7482 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7144 `Ca <- (Al<=0.3, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7147 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7146, #7202 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7343 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #7148 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7150 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #7220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7151, #7198, #7221, #7363 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7262 `Ca <- (ID<=9, K<=0.2, Na<=0.1) [RHS<=3]` | #7152 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7408 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7173, #7175, #7177, #7186, #7278 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181, #7183 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7384 `Ca <- (Ba<=0, K<=0.4, Mg<=0.9, Si<=0.1) [RHS<=3]` | #7182, #7185, #7219 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7270 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7203 `Ca <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.7, Type<=0) [RHS<=3]` | #7204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7206 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7227, #7233, #7241, #7242, #7243, #7246, #7247, #7296, #7299, #7306, #7309, #7312, #7313, #7314, #7414, #7416, #7432, #7434, #7436, #7440, #7442, #7474 | condizione ridondante × 14; sbilanciata × 8 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245, #7248, #7249, #7250, #7251, #7323 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7235 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7237 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7238 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7267 `Ca <- (Al<=0.6, ID<=9, Si<=0.3, Type<=0) [RHS<=3]` | #7385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7382 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #7269 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7376 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.9, Type<=3) [RHS<=3]` | #7274 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7290 `Ca <- (ID<=9, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=3]` | #7289, #7291 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7304 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #7305, #7307, #7310, #7317, #7319, #7320 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #7329 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=3]` | #7325, #7330, #7359, #7420 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7326 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Type<=0) [RHS<=3]` | #7362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7328 `Ca <- (Al<=0.9, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7332 `Ca <- (Al<=0.8, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7389 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7437, #7444 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7448 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7480 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7496, #7518, #7519, #7520, #7545, #7546, #7551, #7553, #7554, #7567, #7590, #7637, #7655, #7664, #7665, #7696, #7756, #7837, #7906, #7922, #7956, #8012, #8020, #8032, #8041, #8062, #8067, #8140, #8172, #8186, #8246, #8251, #8253 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7492 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #7887, #8037, #8040, #8063, #8066, #8182, #8240 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #7494, #7666, #7886, #8229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7499, #7690, #7785, #8056, #8124, #8169 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7911 `Ca <- (Al<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7500, #7851, #7914, #8193 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7502, #7564, #8197 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7503 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7504, #7576, #7789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7506, #7733, #7784, #7865, #8058, #8135, #8201 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #8061 `Ca <- (ID<=9, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #7507, #7511, #7514, #7516, #7755, #8171 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8224 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7508, #8225, #8230, #8305, #8306 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7509, #7645, #8147 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8036 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=0.9) [RHS<=2]` | #7510, #7513, #8243, #8245 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8060 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7656, #7984, #8241, #8295 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7523 `Ca <- (Al<=0.8, Ba<=1, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7659, #7661, #7663, #8255, #8257 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7524 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #7660, #8321 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7879 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7525, #7529, #7534, #7535, #7591, #7592, #7593, #7662, #7743, #7818, #7846, #7873, #7874, #7890, #8175, #8177, #8226, #8231, #8298, #8307 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7526, #7579, #7831, #7903, #7905, #8019, #8046, #8059, #8115 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #7556 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #7527, #7528, #7559, #7561, #7578, #7620, #7709, #7712, #7713, #7714, #7732, #7792, #7795, #7798, #7799, #7811, #7821, #7823, #7897, #7920, #7925, #7979, #8015, #8016, #8072, #8077, #8079, #8080, #8081, #8138, #8144, #8219, #8223, #8236, #8259, #8280, #8281, #8286, #8287, #8292, #8312 | condizione ridondante × 41 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7531, #7532, #7617, #7618, #7657, #8004 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7829 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7533, #7633, #7634, #7638, #7658, #7676, #7738, #7849, #7850, #8013, #8014, #8024, #8025, #8026, #8210, #8269 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7538, #7888, #8185, #8300 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7539 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7746, #7748, #7836 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7543 `Ca <- (Al<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #7560, #7563, #7703, #7814, #7869, #7977, #7982, #8005, #8076, #8189, #8216, #8285 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8141 `Ca <- (ID<=9, K<=0.1, Na<=0.1) [RHS<=2]` | #7544, #7600, #7630, #7845, #7878, #7889, #8031, #8180, #8297 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #8221 `Ca <- (Al<=0.1, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7557, #7683, #7706, #7719, #8073, #8150 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7558, #7671, #7974 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7976 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #7570, #7603, #7807, #8078, #8314 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7700 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7566, #7716 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7582 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #7568, #7580, #7752, #7767, #8149, #8162 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7569, #7573, #7953 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8258 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7572, #7583, #7724, #7770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8202 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #7575, #7791 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577, #7602, #7605, #7694 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7737, #7902, #7958 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7586, #7587, #7606, #7672, #7736, #7764, #7948 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7588, #7604, #7611, #7673, #7675, #7685, #7739, #7742, #7766, #7827, #8123, #8206, #8266 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7967 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.7) [RHS<=2]` | #7589, #7610, #7612, #7614, #7615, #7684, #7686, #7734, #7740, #7765, #7942, #7968, #7970, #8153, #8165, #8170 | sbilanciata × 9; condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7594, #8068 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #7601, #8069, #8071 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8039 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #7596 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7597 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #8070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8038 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #7599, #7649, #8184, #8247, #8249, #8256 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7959 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7608, #7609, #7679, #7680, #7681, #7682, #7763, #7960, #7961, #8167 | sbilanciata × 9; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7854 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #7613, #7687, #7692, #7695, #7741, #7768, #7769, #7966, #7969 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #7867 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #7625, #7628 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7635 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #7674, #8043, #8311 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7640 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.9) [RHS<=2]` | #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7646 `Ca <- (Al<=0.1, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #8233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #7650, #8146 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7654 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2) [RHS<=2]` | #8148 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7668 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #7669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #7689, #7735, #7759, #8074, #8083, #8084, #8158, #8308, #8313 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7691, #7826, #8164, #8267 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7693 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8188 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #7699 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8200 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #7701, #7705, #8191 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718, #7720 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7830 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7707, #7783, #7857, #7861, #7899, #8195 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8282 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #7711, #7810, #7975 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7771 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7722, #7723, #7923, #7924, #8260, #8318, #8319 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8291 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #8284 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7796 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #7728, #7800, #8214 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7895 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729, #8139, #8274 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8174 `Ca <- (ID<=2, K<=0.3, Na<=0.9, Si<=0.2) [RHS<=2]` | #7744, #7817 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #7749, #7750, #7751, #7760, #7761, #7762, #8119, #8133 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #7881 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #7753, #7872, #7882, #8176, #8301, #8302 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7932 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7754, #7820, #7908, #7928, #8093, #8181 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #7787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8114 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773, #8190 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8113 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #7774, #8117, #8127, #8128, #8137 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7775, #7776, #7778, #7790, #8052, #8053, #8125, #8204, #8205, #8207, #8263, #8265 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #7864 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7777, #7779, #7852, #7855, #8055, #8057, #8118, #8122, #8126, #8131, #8208, #8209, #8264 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #7781, #8129, #8136 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #7782, #8107, #8108, #8110, #8130, #8132, #8134 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786, #8051, #8121, #8203, #8262, #8271 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7788 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #7965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7805 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #7951, #7973, #7981, #8156 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7809 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #7806, #8160 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7813 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #7921, #7983 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7825, #7946 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7828, #8050, #8054, #8120, #8270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7832, #7839, #7992 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7833 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8104 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #7835, #8106, #8235 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8248 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #7838, #7841 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7842 `Ca <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=2]` | #7840, #7844, #7987, #7999 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7868 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #7870, #8023, #8316, #8317 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944, #7954 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7926 `Ca <- (ID<=9, K<=0.9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7929, #7931, #7990, #7991, #7995, #8090 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7927, #7986, #8088, #8116 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7930 `Ca <- (ID<=3, K<=0.6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7994 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7933 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7993, #8096 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8187 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #7937 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8261 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #7940, #7957, #7963, #8086, #8161, #8320 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7972 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=2]` | #7943, #7950 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7947 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #8152 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7952 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #8157, #8163 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7955 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #8159 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7962 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=2]` | #8168 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7985 `Ca <- (Ba<=1, Fe<=0, ID<=1, Si<=0.4, Type<=0) [RHS<=2]` | #8254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8089 `Ca <- (Al<=0.7, ID<=9, K<=0.9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7989, #7997, #8091, #8092, #8095 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7996 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8309 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8027, #8028, #8082 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029, #8075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #8151 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8154 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=4) [RHS<=2]` | #8166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #8278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8220 `Ca <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #8222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8227 `Ca <- (Al<=0.2, ID<=9, Mg<=0.9, Si<=0.3) [RHS<=2]` | #8232, #8234 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9151 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #8914, #9129, #9312 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8330, #8333, #8335, #8386, #8396, #8406, #8409, #8412, #8414, #8417, #8419, #8440, #8452, #8455, #8500, #8501, #8502, #8510, #8512, #8518, #8520, #8597, #8600, #8609, #8619, #8641, #8652, #8664, #8671, #8673, #8704, #8980, #8981, #8994, #9001, #9010, #9014, #9021, #9031, #9036, #9038, #9039, #9044, #9065, #9177, #9179, #9228, #9237, #9261, #9266, #9295, #9374, #9380, #9390, #9396 | condizione ridondante × 47; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8331, #8357, #8374, #8381, #8405, #8422, #8453, #8662, #8666, #8705, #9090, #9364 | condizione ridondante × 7; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8351, #8356, #8399, #8404, #8444, #8446, #8454, #8458, #8598, #8602, #8635, #8644, #8648, #8660, #8663, #8668, #9332, #9339, #9357, #9358 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9104 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8334, #8363, #8375, #8394, #8401, #8410, #8418, #8420, #8439, #8441, #8442, #8499, #8521, #8594, #8599, #8601, #8605, #8607, #8639, #8649, #8655, #8658, #8669, #8670, #8672, #8674, #8678, #8976, #8979, #8988, #8997, #9003, #9004, #9032, #9088, #9106, #9168, #9254, #9361, #9368 | condizione ridondante × 38; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8336, #8431, #8511, #8595, #9018, #9242, #9392, #9393 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #9072 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #8337, #8338, #8339, #8341, #8349, #8355, #8376, #8415, #8416, #8456, #8460, #8507, #8596, #8651, #8667, #8703, #8706, #8978, #8985, #9027, #9389 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9291 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #8342, #8345, #8353, #8367, #8371, #8372, #8378, #8388, #8389, #8391, #8392, #8408, #8425, #8426, #8428, #8434, #8448, #8468, #8469, #8470, #8471, #8495, #8496, #8503, #8504, #8505, #8506, #8546, #8547, #8557, #8558, #8560, #8561, #8562, #8565, #8574, #8575, #8576, #8577, #8579, #8584, #8585, #8592, #8611, #8614, #8616, #8622, #8628, #8630, #8631, #8638, #8654, #8676, #8677, #8681, #8682, #8683, #8691, #8694, #8696, #8697, #8699, #8702, #8707, #8708, #8709, #8710, #8717, #8798, #8879, #8883, #8884, #8886, #8899, #8911, #8916, #8918, #8925, #8930, #8995, #9005, #9006, #9009, #9011, #9013, #9015, #9034, #9089, #9093, #9098, #9108, #9154, #9157, #9173, #9174, #9181, #9194, #9217, #9226, #9227, #9230, #9256, #9257, #9259, #9260, #9262, #9275, #9276, #9277, #9296, #9298, #9299, #9311, #9313, #9320, #9324, #9331, #9337, #9343, #9362, #9363, #9377, #9378, #9381, #9383, #9386, #9387, #9400, #9401, #9402, #9407, #9413, #9415, #9417, #9418, #9420, #9434, #9445, #9483 | condizione ridondante × 139 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8344, #8346, #8348, #8395, #8398, #8443, #8593, #8604, #8643, #8647, #8977, #8983, #8984, #9028, #9043 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8347, #8350, #8364, #8429, #8459, #8494, #8513, #8590, #8992, #9002, #9019, #9020, #9024, #9040, #9045, #9062, #9063, #9064, #9070, #9074, #9384, #9388 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #8438 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #8352, #8358, #8360, #8361, #8400, #8402, #8407, #8457, #8498, #8508, #8509, #8519, #8615, #8618, #8645, #8650, #8653, #8986, #8989, #9012, #9030, #9033, #9037, #9041, #9042, #9059, #9078, #9101, #9103, #9176, #9297 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8354, #8362, #8413, #8421, #8447, #8603, #8656, #8661, #8665, #8993, #8996, #8999, #9000, #9008, #9022, #9025, #9026, #9334, #9338 | condizione ridondante × 9; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8623, #8685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8383 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8380, #8629, #8692, #8701, #9371, #9372, #9484 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9231 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8382, #8393, #8621, #8680, #8892, #8975, #9084, #9085, #9167, #9240, #9243, #9373, #9382, #9394, #9397, #9398, #9451 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #8384 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8624, #8625, #8693, #8700 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #8385, #8626, #8627, #8688, #8690, #8698, #8711, #9233, #9234 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8387, #8390, #9263, #9264 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9096 `Ca <- (ID<=2, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=1]` | #8403, #8891, #8990, #9097, #9170, #9175, #9178, #9232, #9322, #9323, #9391 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8424, #8586, #8723, #8806, #8807 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8427, #8481, #8491, #8492, #8567, #8578, #8714, #8786, #8867, #8939, #9053, #9116, #9124, #9130, #9153, #9220, #9279, #9340, #9428, #9468 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8435 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8433, #8522, #8523, #8524, #8525, #8617, #8869, #8870, #8970, #8971, #8972, #9007, #9029, #9073, #9180, #9321, #9327, #9456 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #8437 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8497, #8517, #9068, #9077, #9328, #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8445 `Ca <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8449, #8633, #8634, #8636, #8637, #8640, #8657, #9091, #9333, #9335, #9336, #9359, #9360 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #8484, #8536, #8543, #8808, #8810, #8834, #8835, #9203, #9205, #9210, #9211, #9212, #9345, #9346, #9347, #9348, #9403, #9404, #9405 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8475 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #8478, #8757, #9148 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8479 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #8573, #8719, #8727, #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8936 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #8480, #8489, #8552, #8742, #8743, #8752, #8780, #8790, #8791, #8792, #8793, #8795, #8873, #8875, #8937, #8944, #8966, #9119, #9250, #9251, #9287, #9353, #9356, #9436, #9437, #9450, #9461, #9472, #9478 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #8482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8735 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #8485, #8487, #8739, #8754, #8894 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8749 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8486, #8544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8488 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #8736, #8896 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #9219, #9247, #9316, #9467 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8526, #8527, #8731, #8804, #8814, #8815, #9214 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8821, #8839, #8864, #9123, #9302 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8826 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8816, #8863 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8782 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #8530, #8820, #8828, #8830, #8853 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8750 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #8531, #8831, #9213 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8865 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #8534 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8854 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #8535, #8542 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8852 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.5) [RHS<=1]` | #8537, #8539, #8856, #8858 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8841 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8538 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8540 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8548, #8787, #8796, #8799 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #9244, #9309, #9310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8553 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8797, #8887, #8906, #8915, #9301 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9273 `Ca <- (K<=0.1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #8554, #8559, #8880, #8881, #8885 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8740, #8893, #9462 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8803 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5, Type<=4) [RHS<=1]` | #8725, #8784 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9120 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #8732, #8733, #8766, #8895 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9470 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0.1, Type<=3) [RHS<=1]` | #8734, #8737, #8813, #8817, #9474 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8741, #8746, #8753, #8822, #8897, #8965, #9125, #9133, #9134, #9143, #9164, #9306, #9315, #9317, #9471, #9473 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8745 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8771 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #8748, #9152 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8751, #8845, #9146 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #8811, #8812, #8846, #9216 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8756 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8761, #9147 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9142, #9304 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8760 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8764 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8768, #9150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8772 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.4, Si<=0.5) [RHS<=1]` | #8840 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8777 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #8818, #8825, #8833, #8836, #8843, #8849, #8857, #8866 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #9159 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #8779, #9163, #9314 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9441 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.1, Si<=0.3) [RHS<=1]` | #8785, #9139 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8805 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=1]` | #9204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8855, #8861 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8823, #8832 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8933 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #8827, #9271 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8844 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8850 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9132 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.8) [RHS<=1]` | #8862, #9131, #9155, #9208, #9218, #9307 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8890, #8923, #8927, #8929 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8908, #8909, #9460 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8878, #8910, #8928, #8931, #9476 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8889, #8922, #8924, #8926 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8903 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #8898, #9303 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8905 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8901, #9308 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8902 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8904 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #9300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8934 `Ca <- (K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #9272, #9280, #9479, #9480, #9482 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9281 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8940, #9248, #9285, #9469 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9118 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #8941, #9122, #9286 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #8974, #9166, #9365, #9369, #9452 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #9052 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9095 `Ca <- (ID<=1, K<=0.8, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9107, #9172, #9265, #9278 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9426 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #9137 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9207 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #9209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9246 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #9215 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9419 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #9249, #9351, #9421 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9408 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #9349, #9409 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #9424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9432 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #9438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9477 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9475, #9481 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9489, #9490, #9492, #9533, #9539, #9545, #9549, #9550, #9557, #9558, #9560, #9562, #9565, #9566, #9571, #9576, #9577, #9579, #9587, #9595, #9596, #9597, #9600, #9602, #9603, #9604, #9605, #9607, #9608, #9610, #9611, #9618, #9621, #9623, #9624, #9630, #9633, #9634, #9635, #9636, #9637, #9638, #9639, #9640, #9641, #9642, #9651, #9652, #9657, #9660, #9662, #9667, #9668, #9669, #9672, #9673, #9674, #9675, #9676, #9677, #9681, #9682, #9683, #9695, #9697, #9698, #9710, #9713, #9719, #9724, #9725, #9731, #9737, #9744, #9745, #9746, #9752, #9754, #9757, #9759, #9766, #9774, #9775, #9776, #9777, #9806, #9807, #9808, #9809, #9810, #9811, #9812, #9813, #9815, #9859, #9860, #9861, #9863, #9864, #9866, #9868, #9871, #9875, #9876, #9877, #9879, #9880, #9881, #9883, #9884, #9887, #9890, #9891, #9894, #9895, #9896, #9897, #9899, #9902, #9903, #9904, #9906, #9922, #9936, #9938, #9950, #9959, #9970, #9972, #9997, #9998 | condizione ridondante × 116; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=Ca, soglia 0 | #9982 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #9493, #9495, #9497, #9498, #9509, #9521, #9525, #9531, #9532, #9541, #9548, #9551, #9552, #9556, #9567, #9591, #9592, #9647, #9655, #9696, #9704, #9705, #9720, #9721, #9732, #9733, #9735, #9751, #9753, #9761, #9765, #9785, #9797, #9805, #9826, #9840, #9849, #9855, #9878, #9882, #9886, #9905, #9918, #9926, #9940, #9949, #9964, #9967, #9971, #9973, #9985, #9999 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9690 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9523, #9542, #9703, #9756, #9856, #9934 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #9988 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #9543, #9767, #9991 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9609 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9622, #9678, #9707, #9736 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9620 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #9711, #9712, #9718, #9870, #9872, #9874, #9898, #9900, #9917, #9937 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9755 `Ca <- (Al<=0.1, ID<=2, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=0]` | #9708, #9709, #9742, #9760, #9857, #9858, #9869, #9923 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 3 | #10003 `Ba <- (Ca<=9) [RHS<=3]` | #10001, #10005, #10006, #10007, #10009 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10030 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #10011, #10040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10013 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10069, #10181 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10203 `Ba <- (Al<=0.1, K<=0.7, Na<=0.9) [RHS<=2]` | #10022 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10028 `Ba <- (Al<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #10110, #10208 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10031 `Ba <- (Al<=0, Si<=0.9, Type<=1) [RHS<=2]` | #10041, #10063, #10103, #10182 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10036 `Ba <- (Ca<=2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #10033, #10084, #10190, #10211, #10212 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10221 `Ba <- (K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10079, #10167, #10236 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10039 `Ba <- (Ca<=1, K<=0.8, Na<=0.9, Si<=0.3) [RHS<=2]` | #10035, #10087, #10091, #10107 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10037 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #10112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10165 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.9) [RHS<=2]` | #10038, #10095, #10119, #10124, #10147, #10175, #10213, #10226 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10125 `Ba <- (Al<=0.2, K<=0.7, Na<=0.9, Si<=0.9) [RHS<=2]` | #10042, #10100 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10043 `Ba <- (Al<=0.3, K<=0.9, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10045 `Ba <- (Al<=0.4, K<=0.7, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #10046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10244 `Ba <- (K<=0.1, Si<=0.9) [RHS<=2]` | #10048, #10158 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10050, #10073, #10090, #10097, #10185, #10189, #10192, #10193, #10217, #10249 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10220 `Ba <- (K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10067, #10068, #10113, #10149 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10143 `Ba <- (Ca<=4, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10116 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10057, #10070, #10085, #10086 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10056 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #10071, #10089, #10183 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10186 `Ba <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10058, #10082, #10088, #10171, #10172, #10209, #10227 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10059 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #10173, #10201 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10060 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10168 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.9) [RHS<=2]` | #10061, #10146, #10195, #10196, #10223, #10248 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10062 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #10104 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10064 `Ba <- (Ca<=2, ID<=9, Si<=0.7) [RHS<=2]` | #10066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10072 `Ba <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.6) [RHS<=2]` | #10081, #10083 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10074 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #10207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10142 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10140 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10228 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #10092, #10210 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10094, #10214 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10216 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #10099 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10102, #10137, #10139 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10105 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #10106, #10180, #10184 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10153 `Ba <- (K<=0.9, Na<=0) [RHS<=2]` | #10109 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10118, #10123, #10170 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10126 `Ba <- (Al<=0.3, K<=0.9, Na<=0.8, Si<=0.5) [RHS<=2]` | #10133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10127 `Ba <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #10132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10128 `Ba <- (Al<=0.2, K<=0.9, Na<=0.7, Si<=0.7) [RHS<=2]` | #10130, #10131 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10205 `Ba <- (Al<=0.1, K<=0.9, Na<=0.6) [RHS<=2]` | #10129 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10136 `Ba <- (K<=0.9, Na<=0.9, Si<=0.9, Type<=3) [RHS<=2]` | #10138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10141, #10151 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10144 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.2) [RHS<=2]` | #10157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166, #10233 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10160 `Ba <- (Al<=0.9, ID<=9, Si<=0.9) [RHS<=2]` | #10247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10177 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #10197 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10222 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #10198, #10225 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10200, #10206 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10219 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10237 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10607 `Ba <- (Ca<=1, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10256, #10355, #10518, #10623 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10266 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #10275, #10512, #10624 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10367 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.9) [RHS<=1]` | #10268, #10315, #10316, #10465, #10487, #10500, #10522, #10658 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10269 `Ba <- (Ca<=2, ID<=9, Mg<=0.9, Na<=0.2) [RHS<=1]` | #10495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280, #10562, #10567 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10271, #10286, #10299, #10320, #10346, #10347, #10348, #10350, #10351, #10352, #10353, #10395, #10396, #10397, #10398, #10399, #10402, #10403, #10416, #10417, #10418, #10419, #10420, #10421, #10422, #10423, #10424, #10429, #10430, #10431, #10433, #10434, #10435, #10436, #10497, #10498, #10499, #10514, #10515, #10517, #10526, #10535, #10536, #10537, #10538, #10539, #10540, #10541, #10542, #10570, #10572, #10583, #10584, #10586, #10587, #10588, #10599, #10600, #10601, #10608, #10610, #10613, #10615, #10643, #10666, #10667, #10668, #10669 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ba, soglia 1 | #10276 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #10277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10389, #10528 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10309 `Ba <- (K<=0.1, Na<=0.9, Type<=0) [RHS<=1]` | #10279, #10356, #10446, #10629, #10636 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10612 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #10282, #10294, #10473, #10659 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10391 `Ba <- (Ca<=1, K<=0.4, Mg<=0.9, Si<=0.4) [RHS<=1]` | #10284, #10440 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10321, #10330 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10288, #10393, #10444 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10289, #10290, #10336, #10450, #10519, #10597, #10630, #10632 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10447 `Ba <- (Al<=0.9, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #10291, #10408, #10409, #10688 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10293, #10342, #10354, #10663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10295 `Ba <- (Ca<=1, K<=0.3, Na<=0.9, Si<=0.2) [RHS<=1]` | #10296, #10329, #10334, #10432, #10589, #10618, #10660, #10661 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10297, #10333, #10344, #10400, #10401, #10404, #10427, #10472, #10543, #10611 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10328, #10508 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10621, #10652, #10653, #10655 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10382 `Ba <- (K<=0.4, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10303, #10372, #10373, #10375, #10685, #10686, #10687, #10689 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #10509 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10304, #10306, #10503 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10511 `Ba <- (Al<=0.9, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #10305, #10504, #10506 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10311 `Ba <- (Al<=0.8, ID<=2, Mg<=0.9, Na<=0.6) [RHS<=1]` | #10462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10363 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10312, #10463, #10466, #10502 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10313, #10361, #10365, #10412, #10468, #10474, #10475 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #10314 `Ba <- (Al<=0.8, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10366, #10457, #10464 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10529 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #10317, #10332, #10530, #10552 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10603 `Ba <- (Ca<=1, ID<=9, K<=0.1) [RHS<=1]` | #10322, #10323, #10428, #10453, #10456, #10546, #10559, #10656 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10579 `Ba <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=1]` | #10324, #10602 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10325 `Ba <- (Al<=0.1, ID<=4, Na<=0.9, Type<=0) [RHS<=1]` | #10460, #10520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10683 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #10326, #10461, #10575 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10605 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #10340, #10343, #10425, #10426 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10345 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #10505, #10581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10359 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10360 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10362, #10640, #10649 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10501, #10641, #10651 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10369 `Ba <- (Al<=0.1, Ca<=1, K<=0.1, Mg<=0.7) [RHS<=1]` | #10371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10387, #10633 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10625 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394, #10674 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10670 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10489 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #10410, #10441, #10448, #10492, #10510, #10596, #10637, #10672 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10451, #10521 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10442, #10532, #10616, #10626, #10644 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10445 `Ba <- (Al<=0.3, K<=0, Type<=0) [RHS<=1]` | #10631 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10449, #10507 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10458 `Ba <- (Al<=0.4, Ca<=3, ID<=4, Na<=0.6) [RHS<=1]` | #10459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10654 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10480 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #10476, #10642, #10650 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10523 `Ba <- (Al<=0.9, ID<=9, K<=0.6, Na<=0.6) [RHS<=1]` | #10550 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10692 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #10754, #10757, #10764, #10766, #10769, #10800, #10802, #10847, #10914, #10915 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10694, #10695, #10708, #10765, #10767, #10770, #10812, #10848, #10859, #10863, #10911, #10913, #10918, #10928 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10696, #10753, #10755, #10799, #10801, #10903 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10807 `Ba <- (Al<=0, Ca<=1, K<=0.2, Mg<=0.9) [RHS<=0]` | #10707, #10773, #10809, #10821 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10817, #10837, #10838 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10720 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #10782, #10819, #10836 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10862 `Ba <- (Al<=0.1, ID<=9, K<=0, Si<=0.5) [RHS<=0]` | #10727, #10762, #10775 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10897 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #10730, #10890, #10933 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10733 `Ba <- (Al<=0.1, ID<=9, K<=0.7, Na<=0.1) [RHS<=0]` | #10751, #10758, #10803, #10853, #10904 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10739 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Type<=0) [RHS<=0]` | #10924, #10931 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10752 `Ba <- (Al<=0.2, ID<=8, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10768, #10798, #10846 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10879 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #10774, #10777, #10796, #10871, #10872, #10883 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10779 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10781 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #10818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10937 `Fe <- (Ca<=9) [RHS<=1]` | #10935, #10939, #10940, #10941, #10943 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #10945, #11038 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10946, #10989, #11039 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11033 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #10947, #10990, #11040 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #11109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10949 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #11162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #10951, #10956 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10952 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #11055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10957, #10968, #11011 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10955 `Fe <- (Al<=0.5, Na<=0.8, Si<=0.2) [RHS<=0]` | #10969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11140 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #10958, #11099, #11118 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11000, #11001, #11013, #11029, #11054 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #10960 `Fe <- (Mg<=0.9, Si<=0.1, Type<=2) [RHS<=0]` | #10977, #10985, #11135 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #11136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11042 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #10962, #11030, #11043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10963, #10987, #10988, #10995, #11002, #11003, #11005, #11063, #11071, #11102, #11110, #11131 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10966 `Fe <- (Al<=0.2, Na<=0.9, Type<=2) [RHS<=0]` | #11041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11150 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #10972, #10980, #10992, #10997, #11010, #11112, #11121 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #10973 `Fe <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0]` | #11143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10983 `Fe <- (Al<=0.3, Mg<=0.9, Si<=0.4) [RHS<=0]` | #10975, #11061 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10976 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #10984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11025 `Fe <- (K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #10978, #11015, #11049 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11097 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #10981, #11059, #11068, #11111 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #10982, #10999, #11009, #11016, #11114, #11134, #11137, #11139, #11144 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11057 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #10986, #11073 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10991, #11120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11093 `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | #10993, #11094, #11127, #11130, #11164 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #10994, #11004, #11062, #11128, #11132, #11165 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #10996 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #11141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11163 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #11006 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086, #11092 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11012 `Fe <- (Al<=0.7, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #11122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11018 `Fe <- (Al<=0.3, ID<=9, Mg<=0.9) [RHS<=0]` | #11083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #11020, #11037, #11117 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #11103 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11067 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11090 `Fe <- (ID<=1, Mg<=0.9) [RHS<=0]` | #11035, #11069 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #11045, #11064, #11129, #11142 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11082 `Fe <- (Al<=0.3, ID<=7, Si<=0.9) [RHS<=0]` | #11046 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11155 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #11047, #11123, #11125 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11126 `Fe <- (Ca<=2, ID<=4, Type<=0) [RHS<=0]` | #11048, #11124, #11157 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11108 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #11051 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11056 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #11146 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11058 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #11098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060, #11133, #11149 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11075 `Fe <- (ID<=9, K<=0.1) [RHS<=0]` | #11066 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11070 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #11079, #11138 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11104, #11113, #11115, #11116 | condizione ridondante × 4 |
| RHS=Type, soglia 6 | #11171 `Type <- (Ca<=9) [RHS<=6]` | #11169, #11173, #11174, #11175, #11176 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #11177 `Type <- (K<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11179, #11185, #11188 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #11178 `Type <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=5]` | #11180, #11187, #11189, #11192 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #11194 `Type <- (Al<=0.4, Mg<=0.1, Na<=0) [RHS<=4]` | #11195, #11197, #11211 | condizione ridondante × 3 |
| RHS=Type, soglia 2 | #11273 `Type <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.2) [RHS<=2]` | #11224, #11225 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11295 `Type <- (ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1]` | #11294, #11302, #11388 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11327 `Type <- (Ba<=1, ID<=3, Na<=0.8) [RHS<=1]` | #11296, #11297, #11315, #11389 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11330, #11375, #11377, #11395, #11397 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11299 `Type <- (Al<=0.9, ID<=9, Na<=0) [RHS<=1]` | #11316, #11328, #11391, #11406 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #11301 `Type <- (Al<=0.9, ID<=7, Na<=0.5) [RHS<=1]` | #11312, #11325, #11386 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #11365 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #11307 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11376, #11396 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11357 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #11310, #11331, #11335 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11311 `Type <- (ID<=2, K<=0.9, Na<=0.9) [RHS<=1]` | #11324, #11385 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11326, #11387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11321, #11348 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11317 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #11351 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11344, #11346, #11362 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11342, #11358, #11366, #11378 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11370 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #11338, #11373, #11383, #11384, #11392, #11394, #11400, #11404 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11408 `Type <- (ID<=7, Na<=0.5, Si<=0.9) [RHS<=1]` | #11339, #11398, #11399 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11382, #11410 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11349 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #11354 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11369 `Type <- (Al<=0.9, ID<=3, Si<=0.9) [RHS<=1]` | #11407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11371 `Type <- (Al<=0.9, ID<=7, Si<=0.1) [RHS<=1]` | #11374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11535, #11553, #11562, #11633 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11414 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #11536, #11554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11419, #11538, #11563, #11635, #11638 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #11417 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #11441, #11454, #11555, #11642, #11644 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11420 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #11500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11426 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11434 `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0]` | #11450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11437 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=0]` | #11524, #11528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11447, #11449, #11508, #11509, #11566, #11613, #11621, #11622, #11623, #11626 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11618 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #11489, #11491 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11550 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #11507, #11567, #11607, #11617 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11521 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11557 `Type <- (ID<=2, K<=0.9, Na<=0.2) [RHS<=0]` | #11634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11639 `Type <- (ID<=1, Na<=0.7, Si<=0.9) [RHS<=0]` | #11558, #11591 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11641 `Type <- (ID<=3, Na<=0.2, Si<=0.9) [RHS<=0]` | #11569 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11643 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #11631 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10938 | `Fe <- (Si<=0.9) [RHS<=1]` | 1008 |
| 10941 | `Fe <- (Ba<=9) [RHS<=1]` | 1414 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 71.14%; il minimo è 71.14%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 6506 regole riduce il termine quadratico di circa **3.2 volte** ((11648/6506)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4532 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_5/soglia_9/rfd_potate_glass_43_5_soglia_9.csv`
