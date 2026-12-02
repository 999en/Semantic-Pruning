# Potatura semantica delle RFD — glass_86_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_86_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 6774 |
| RFD rimosse | 4874 |
| Riduzione | 41.8% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 6774 |
| Cluster con più di una RFD | 1721 |
| Cluster da una sola RFD | 5053 |
| RFD con donor set vuoto (non fuse) | 4014 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.96x |

## Lettura del risultato

La riduzione è 41.8% (4874 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1721 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 4 regole; rappresentante scelta: #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10076 | `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | 3 | 691 | 0.2710 | 0.0000 | **rappresentante** |
| 10078 | `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | 3 | 762 | 0.3765 | 0.0932 | sbilanciata (somma distanze 0.3765 contro 0.2710) |
| 10142 | `Ba <- (K<=0.9, Na<=0.7, Si<=0.5, Type<=5) [RHS<=2]` | 4 | 682 | 0.2706 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #10142 ha 4 attributi LHS contro 3 di #10076, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 50 regole; rappresentante scelta: #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10483 | `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | 3 | 5 | 0.0000 | 0.0000 | **rappresentante** |
| 10514 | `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | 3 | 7 | 2.2083 | 0.0000 | sbilanciata (somma distanze 2.2083 contro 0.0000) |
| 10643 | `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | 3 | 6 | 5.9524 | 0.0000 | sbilanciata (somma distanze 5.9524 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #10483 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #10643 (5.9524). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #30 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #15, #16, #17, #18, #21, #37, #38, #61, #62 | condizione ridondante × 9 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #44 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #138 `Na <- (Al<=0.3, ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #139, #142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #367 `Mg <- (Al<=0, Ba<=0, Ca<=2, Si<=0.2, Type<=0) [RHS<=0.9]` | #238, #279, #284, #433 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #265 `Mg <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=0.9]` | #242, #248, #251, #252, #280, #297, #335, #351, #356, #357, #387, #412, #414, #415, #419, #420, #421, #427, #428, #442, #448, #449, #467, #471, #474 | condizione ridondante × 25 |
| RHS=Mg, soglia 0.9 | #244 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #245 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #247 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #408 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #250, #431, #441 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #254 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.9]` | #256, #258 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #429 `Mg <- (Al<=0.3, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.9]` | #257, #287, #468 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #343 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #259, #345 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #425 `Mg <- (Al<=0.6, Ca<=0, K<=0.3, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #261, #281, #339, #340, #348, #483 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #266 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #292 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #270 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #324, #470 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #469 `Mg <- (Ca<=1, K<=0.2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #288, #331, #473 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #291 `Mg <- (Al<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.9) [RHS<=0.9]` | #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #371 `Mg <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #302, #382 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #480 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #307, #380 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #312 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #319 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #355, #445, #478, #479 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #326 `Mg <- (Al<=0.1, K<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #410 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #344 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #360 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #385 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #592 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #493, #588, #594, #672 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #514 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #523 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #541 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #516, #542 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #654 `Mg <- (Ca<=0, Na<=0, Si<=0.1) [RHS<=0.8]` | #522, #537, #572, #577, #578, #589, #591, #622, #626, #628, #629, #635, #637, #640, #656, #658 | condizione ridondante × 16 |
| RHS=Mg, soglia 0.8 | #552 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #525, #566, #587, #653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #610 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #545 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #609 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #549, #615, #671, #674 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #618 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #558, #644 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #657 `Mg <- (Ca<=1, K<=0.3, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #727, #788 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #733 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.2) [RHS<=0.7]` | #697, #735, #763, #769, #770 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #750 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #721, #785 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #723 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #780 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #746, #758 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #761 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #754 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #774 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #782 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #828 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.6 | #837 `Mg <- (Al<=0.2, Ca<=0, Na<=0, Si<=0.3) [RHS<=0.6]` | #811, #862 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #884 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #891 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1) [RHS<=0.5]` | #893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #916, #927, #1018 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1021 `Mg <- (Al<=0.3, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #928 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #971 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #1051 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1113 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #1092, #1148 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #1110 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1119 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1127, #1128, #1146, #1175 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1162 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #1150 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1179 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #1154, #1180 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.3 | #1155 `Mg <- (Al<=0.1, ID<=2, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.3]` | #1166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1189 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #1190, #1191, #1213 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.2 | #1239 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #1192, #1240 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #1325 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #1327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1620, #1640 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1479, #1527, #1637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1467, #1638 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1477 `Al <- (Ca<=1, ID<=9, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1355, #1478 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1356 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1593 `Al <- (ID<=9, Mg<=0.2, Na<=0) [RHS<=0.9]` | #1361, #1663 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1430, #1491, #1498, #1559, #1648, #1654 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1365 `Al <- (Ca<=2, ID<=9, Mg<=0.3, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1367, #1376, #1569, #1571 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1366 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1375, #1426 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1393, #1400, #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1369 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #1399, #1607 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1401, #1608 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1371 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #1594 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1485 `Al <- (Ba<=0, ID<=8, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374, #1469 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1570 `Al <- (Ca<=1, ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1377, #1614, #1616 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1518 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #1378, #1465 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1379 `Al <- (ID<=3, K<=0.4, Mg<=0.9, Si<=0.4) [RHS<=0.9]` | #1468, #1481, #1529 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1381 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1383 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1464, #1526, #1538, #1539 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1384, #1511, #1566 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1634 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #1390 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1589 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1665 `Al <- (ID<=1, Na<=0.9, Si<=0.6) [RHS<=0.9]` | #1402, #1445, #1514 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1405 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #1455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1406 `Al <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1414, #1441, #1509, #1623 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1572, #1628 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1408 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #1444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1624 `Al <- (Ca<=2, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #1409, #1625 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1410 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #1626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1412 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #1443, #1501, #1578 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1420 `Al <- (Ba<=1, K<=0.4, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.9]` | #1421, #1502, #1604 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1622 `Al <- (Ba<=0, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #1427, #1471, #1544, #1562 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1434, #1493, #1497, #1547, #1548, #1575, #1598 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1459 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #1432, #1433, #1561, #1621 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1436 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1610, #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1439 `Al <- (Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1489 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1442 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1453 `Al <- (Ca<=1, K<=0, Mg<=0.9, Si<=0.2) [RHS<=0.9]` | #1503, #1674 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1461 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #1590 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1466, #1472, #1476, #1553, #1554, #1557, #1615 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #1470 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1486, #1542 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1473 `Al <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1482 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1483, #1564 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1487 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1512, #1581, #1646, #1677, #1678 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1521 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1525, #1585, #1587 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1565 `Al <- (Ca<=1, ID<=9, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #1528, #1531, #1536 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1540 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.9, Si<=0.2) [RHS<=0.9]` | #1659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1552 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1611 `Al <- (ID<=8, K<=0.4, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1612 `Al <- (ID<=7, K<=0.9, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #1658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1751 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #1679, #1929 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1773 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #1681, #1682, #1760, #1788, #1789 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1688 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #1719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1699 `Al <- (ID<=7, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #1690 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1692 `Al <- (Ca<=2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #1698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716, #1821, #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1700, #1717, #1770, #1801, #1810, #1855, #1913, #1926 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1702, #1704, #1763, #1811, #1848, #1870, #1888, #1905 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1722, #1735, #1790 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1896 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1712, #1724, #1734, #1792 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1891 `Al <- (ID<=7, K<=0.9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1715, #1908, #1912 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1721 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #1776, #1778, #1826, #1837, #1839, #1840, #1865, #1867 | condizione ridondante × 8 |
| RHS=Al, soglia 0.8 | #1911 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1723, #1733, #1736, #1762, #1791, #1858, #1894, #1897 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1725 `Al <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.8]` | #1925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1728 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1729 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1847 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #1732, #1820, #1852, #1887, #1898, #1907, #1915 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1812, #1849 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1742 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1842, #1900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1845 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #1764, #1857 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1800, #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1804 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1806 `Al <- (ID<=2, K<=0.9, Mg<=0.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #1889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1854, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1846 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #1899 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1886, #1906 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1916 `Al <- (Ba<=1, ID<=1, Na<=0.9, Si<=0.1) [RHS<=0.8]` | #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #1935, #1937, #2006 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2095 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #1940, #2019, #2021, #2084, #2225 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #1943 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1944 `Al <- (Ba<=1, ID<=2, Mg<=0, Si<=0.1) [RHS<=0.7]` | #2138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1945, #2016, #2083, #2224 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #1946 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1950 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #1953, #1977 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2100 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #1954, #1964, #1995, #2014, #2052, #2058, #2101, #2122, #2155, #2168, #2191, #2210, #2223 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2064, #2069, #2093, #2133, #2134, #2145, #2146, #2199, #2208, #2209, #2216, #2218 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1981, #2037 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1963 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1982, #2038, #2196 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1965 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2112 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #1969, #2114, #2160, #2163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1971 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2167, #2187 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1972 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #2159, #2189 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2092 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #1973, #2164, #2203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #1989, #2097, #2149, #2156, #2227 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1993 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.6, Type<=0) [RHS<=0.7]` | #2020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2153 `Al <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1994, #2022 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111, #2166, #2201 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2012, #2157, #2158 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2013 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #2197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2017, #2085, #2103, #2105, #2107, #2213, #2229 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2018, #2086 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2032 `Al <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2183 `Al <- (Ba<=1, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #2036 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2109, #2195, #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2110 `Al <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2135 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #2147, #2192 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2140 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #2141, #2205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2188 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #2144 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2148 `Al <- (Ba<=1, ID<=1, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #2194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2233 `Al <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2291 `Al <- (Ba<=0, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.6]` | #2235, #2333, #2341 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2239 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2292 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #2240, #2246, #2308, #2311, #2329, #2526 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2254 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #2259, #2286, #2381 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2370 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #2256, #2258, #2268, #2287, #2288 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2366 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #2257 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2310, #2399, #2420, #2502, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2298 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #2263, #2373, #2421, #2466 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2402 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2267, #2315, #2316, #2328, #2456, #2481, #2504 | condizione ridondante × 7 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2389, #2460, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2280, #2390, #2484 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2283 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0) [RHS<=0.6]` | #2357, #2361, #2363, #2379, #2406, #2423, #2449, #2465, #2509, #2517, #2518, #2527 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2348, #2354, #2356, #2529 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #2297 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #2314, #2475, #2538 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2393 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #2305, #2433 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2394 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2306, #2434 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2388 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2312 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=0.9, Si<=0.2) [RHS<=0.6]` | #2486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2317 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2331 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2340 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2346 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #2440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2347 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.6]` | #2442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2355 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #2528 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2391, #2404, #2409, #2482, #2512 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2407 `Al <- (ID<=5, K<=0.9, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2503 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2408 `Al <- (ID<=1, K<=0.4, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #2467, #2510 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2436 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #2524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2491 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #2496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2590, #2609, #2651, #2722, #2740 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2573 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.5]` | #2579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2574 `Al <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2586, #2717, #2738 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2587, #2732, #2744 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2581 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #2588, #2652, #2656, #2700, #2719, #2741, #2755 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2660 `Al <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.5]` | #2620, #2683 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2678 `Al <- (ID<=1, K<=0, Na<=0.9, Si<=0.3) [RHS<=0.5]` | #2622, #2625, #2657, #2692, #2706, #2731, #2782 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2689 `Al <- (ID<=8, K<=0, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #2623, #2629, #2676, #2729, #2775 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #2649 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #2709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2654 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #2770 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2681 `Al <- (ID<=2, K<=0.9, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2684 `Al <- (ID<=4, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #2695, #2707 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2748 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #2696, #2698 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2737 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #2705, #2781 | condizione ridondante × 2 |
| RHS=Al, soglia 0.4 | #2809 `Al <- (Ba<=0, ID<=5, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.4]` | #2836, #2841, #2873, #2914 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2867 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #2872, #2874, #2935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #2954 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.3]` | #2985, #3004, #3007 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #3092 `Si <- (Al<=0, Ca<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=0.9]` | #3094, #3095, #3096, #3128, #3198, #3282, #3283, #3284, #3286, #3287, #3288, #3289, #3297, #3298, #3299 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #3099 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #3169, #3306 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3100 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #3270 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3101 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #3109, #3111, #3113, #3117, #3120 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #3341 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #3102, #3181, #3182, #3195, #3196, #3234, #3280, #3316, #3318, #3319, #3320 | condizione ridondante × 11 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3106 `Si <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.9]` | #3125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3107, #3257 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3296 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #3108, #3119, #3122 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3110 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #3118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3292 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3112, #3123, #3124, #3267, #3269 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #3115 `Si <- (ID<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3213, #3226 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3121 `Si <- (ID<=9, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #3210, #3217 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3141, #3149 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208, #3209 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3258 `Si <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3162, #3189, #3219, #3265, #3266, #3268, #3323, #3338 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #3165 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3193, #3194, #3244, #3248, #3249, #3310 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #3170 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3174, #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3171 `Si <- (Al<=0, Ca<=1, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #3207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3211, #3218 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #3237 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3229 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3235 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #3236, #3281 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3239 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3254 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #3278, #3291, #3303, #3304, #3311 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3263, #3340 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3313 `Si <- (Ca<=1, ID<=8, K<=0.2, Mg<=0.9, Na<=0.1) [RHS<=0.9]` | #3321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3577 `Si <- (Al<=0, Ca<=0, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3348, #3445, #3516, #3518, #3519, #3521, #3537, #3604 | condizione ridondante × 8 |
| RHS=Si, soglia 0.8 | #3405 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #3351, #3365, #3373, #3402, #3416, #3498, #3532, #3534, #3535 | condizione ridondante × 9 |
| RHS=Si, soglia 0.8 | #3352 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #3372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3355, #3366, #3431, #3597, #3632 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #3362 `Si <- (ID<=5, K<=0.9, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3536 `Si <- (ID<=9, K<=0.1, Na<=0) [RHS<=0.8]` | #3364, #3374, #3439, #3539, #3602 | condizione ridondante × 5 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3375, #3610 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3392, #3456, #3483 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3394 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3393, #3399, #3530 | sbilanciata × 3 |
| RHS=Si, soglia 0.8 | #3395 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #3469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3396 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3400 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #3556 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3494 `Si <- (Al<=0, ID<=8, Mg<=0.1, Na<=0.6) [RHS<=0.8]` | #3418, #3427, #3505 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3429, #3618 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3430 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #3465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3434 `Si <- (Al<=0, Ca<=1, ID<=8, K<=0.1, Na<=0.5) [RHS<=0.8]` | #3460, #3471 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3513 `Si <- (Ba<=0, Ca<=0, ID<=2, Na<=0.2) [RHS<=0.8]` | #3438, #3455, #3579, #3581, #3582, #3585, #3590, #3601 | condizione ridondante × 8 |
| RHS=Si, soglia 0.8 | #3514 `Si <- (Ba<=0, Ca<=3, ID<=3, Na<=0) [RHS<=0.8]` | #3453, #3485, #3591 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3592 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3502 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3458 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3462 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3550 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3463 `Si <- (Al<=0.1, ID<=9, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #3466, #3542, #3543, #3544, #3545, #3561, #3562 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3504 `Si <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #3472, #3509, #3510 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3484 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #3558 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3489 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #3563 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3490 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #3549 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3634 `Si <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.8]` | #3491, #3515 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3492 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3495, #3541 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3500 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #3503, #3507, #3619, #3622, #3626, #3630 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3501 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3625 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3508 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3627, #3629 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3621 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3555 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #3559, #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #3636 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3638, #3642 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3686 `Si <- (Al<=0.1, ID<=1, K<=0, Mg<=0.3, Na<=0.9) [RHS<=0.7]` | #3691, #3692 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #3715 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #3718, #3719, #3721, #3725, #3730, #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #3717 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #3723, #3729 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3734 `Si <- (Ba<=0, ID<=9, K<=0.1, Na<=0) [RHS<=0.6]` | #3736, #3737, #3739, #3745, #3747, #3757, #3761, #3763 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3770, #3778, #3792, #3793, #3804, #3829, #3838 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3775 `Si <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0) [RHS<=0.5]` | #3801, #3805, #3819, #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.5 | #3816 `Si <- (Al<=0.1, ID<=1, K<=0.2, Mg<=0.9, Na<=0.2) [RHS<=0.5]` | #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #3864 `Si <- (Al<=0.2, Ca<=4, ID<=2, Na<=0) [RHS<=0.4]` | #3854, #3858, #3861, #3865, #3866, #3871, #3872, #3874, #3875, #3878, #3879, #3880, #3881, #3884, #3886, #3887 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.4 | #3855 `Si <- (Al<=0.1, ID<=9, K<=0.9, Mg<=0.3, Na<=0) [RHS<=0.4]` | #3856, #3867, #3873 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.3 | #3894 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #3895, #3902, #3905, #3906, #3915, #3919, #3922, #3924 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.3 | #3921 `Si <- (Al<=0, ID<=8, Mg<=0.4, Na<=0) [RHS<=0.3]` | #3897 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3969 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=0.9]` | #3930, #3978, #3986, #3987 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3937, #3938, #3939, #3950, #3958, #3998, #3999, #4018, #4020, #4029 | condizione ridondante × 11 |
| RHS=K, soglia 0.9 | #3979 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=0.9]` | #3940, #3942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4004 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #3941, #3960, #4000, #4003, #4010, #4017 | sbilanciata × 6 |
| RHS=K, soglia 0.9 | #3984 `K <- (Al<=0.5, Ca<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3944 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4016 `K <- (Al<=0.9, Ba<=0, Ca<=0, Mg<=0.7) [RHS<=0.9]` | #3945 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3946, #3965, #3967 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #3982, #4025, #4028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3949 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #4019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3951 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.9, Type<=3) [RHS<=0.9]` | #3955, #3975, #3976, #3990, #3991 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3952 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=0.9]` | #3994 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3956 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #3953, #3989, #3992, #3993 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3964 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #3954, #3974, #4009 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3959 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #4002, #4008, #4013, #4014 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #3963 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #3997 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3981 `K <- (Ca<=0, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3968, #3996 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #4024 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3971, #4026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3983, #4023 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3985 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.9]` | #4001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3988 `K <- (Al<=0.5, Ca<=0, Mg<=0.7) [RHS<=0.9]` | #4015 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4012 `K <- (Al<=0.9, Ba<=2, Ca<=1, Si<=0.4) [RHS<=0.9]` | #4005, #4007, #4011 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #4006 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #4022, #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4034 `K <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #4050, #4124, #4125 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4035 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #4241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4161 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4038, #4177, #4232 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4039, #4112, #4121, #4147, #4190 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4041 `K <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4086, #4092, #4153, #4211, #4218, #4220, #4245, #4246 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4129, #4144, #4284 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4045, #4084, #4135, #4207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4146, #4208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4047, #4057, #4114, #4120, #4189 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4247 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.9) [RHS<=0.8]` | #4048, #4053 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4049 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #4158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4059, #4235, #4255 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4184 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #4052, #4227 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4054, #4098, #4170 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4055 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.1, Type<=4) [RHS<=0.8]` | #4107, #4116, #4186, #4199, #4200 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #4058 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #4079, #4083, #4172 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4115, #4173, #4192, #4225, #4228 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4138, #4174 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4193 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=0.8]` | #4068, #4069 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4093 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=0.9) [RHS<=0.8]` | #4070, #4088, #4091 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4266 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072, #4204 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4076 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #4236, #4237, #4239 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4270 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4080 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4081, #4272 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4167 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4082, #4157, #4176, #4178, #4179, #4206 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4110 `K <- (Ca<=1, ID<=9, Si<=0.5) [RHS<=0.8]` | #4087, #4103, #4111, #4259 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4090 `K <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4151, #4219, #4267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4095, #4251, #4260, #4274 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4101, #4130, #4202 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4233 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #4099, #4254 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4142 `K <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4102, #4141, #4244, #4281 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4109 `K <- (Ca<=0, ID<=9, Si<=0.9) [RHS<=0.8]` | #4214, #4215, #4264 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4113, #4155, #4180, #4185, #4224, #4226 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4181 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4117, #4182 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4118 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #4159, #4187 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4119 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.8]` | #4154, #4188 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4127 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #4133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4269 `K <- (Al<=0.5, Ca<=1, ID<=9, Mg<=0.2) [RHS<=0.8]` | #4136, #4212 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4139 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4268 `K <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4140, #4210 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4148 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #4160, #4162 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4240, #4262 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4156, #4275 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4163 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #4175 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4164 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4231 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4165 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4238 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.8]` | #4168, #4249 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4209, #4253 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4197 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4257 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4285, #4286, #4333, #4334, #4391, #4443, #4572 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4435 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4412, #4413, #4500, #4513, #4520, #4653 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #4291 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4292, #4414, #4501, #4516, #4519, #4553, #4654 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #4293 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4354 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4295, #4385, #4462, #4488, #4504 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4316, #4383, #4430, #4506, #4507, #4549, #4578, #4616, #4652, #4659, #4712 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4381 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #4297, #4318, #4658, #4711 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4298, #4598 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4562 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4299, #4660 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4434 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4300, #4630 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4529 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4301, #4663 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4302, #4317, #4319, #4577 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4303 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=0.7]` | #4622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4514 `K <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4304, #4336, #4655 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4376, #4602 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4633 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4618 `K <- (Al<=0.2, Ca<=0, ID<=9) [RHS<=0.7]` | #4311, #4312, #4313, #4315, #4422, #4423, #4467, #4468, #4530, #4531, #4542, #4552, #4614, #4620, #4683, #4708, #4709, #4710, #4723, #4730 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4586 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4320, #4527, #4608, #4644, #4667, #4668, #4680, #4694, #4718, #4735 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4321, #4325, #4370, #4421, #4526, #4559, #4606, #4631, #4656, #4714 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4360 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #4323, #4361, #4396, #4585, #4720 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4337 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.7]` | #4326, #4355, #4388, #4473, #4487, #4502, #4534, #4612 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4678 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.7]` | #4330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4685 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #4339, #4625, #4686, #4690 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4372, #4617, #4626, #4627, #4687, #4689, #4691 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4646 `K <- (Ca<=1, Na<=0.9, Si<=0.3, Type<=4) [RHS<=0.7]` | #4344, #4349, #4433, #4474, #4692 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4351, #4352 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4557 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4346, #4366, #4499, #4570, #4575 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4390, #4664, #4716 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4719 `K <- (Ca<=0, Na<=0.5, Si<=0.9) [RHS<=0.7]` | #4348, #4402, #4700 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4647 `K <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=0.7]` | #4350, #4397, #4693 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4724 `K <- (Ba<=0, ID<=2, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4356, #4387, #4505, #4533, #4539, #4706 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4398, #4399, #4436, #4471, #4611, #4635, #4672, #4677 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4400 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4463, #4624 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4523 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #4365, #4574, #4576 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4367 `K <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.7]` | #4378, #4601, #4629 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4368 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4369 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.7]` | #4604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4371, #4475, #4478, #4480, #4662, #4665 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4547 `K <- (Ca<=0, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4375, #4498, #4584, #4588, #4609, #4701, #4732 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4384 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.9) [RHS<=0.7]` | #4621 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4431, #4550, #4623 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4448 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #4389, #4409, #4444, #4452, #4493, #4517 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4395, #4673 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4722 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #4401, #4461, #4481, #4632, #4634, #4642, #4649, #4695 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #4638 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #4404, #4495, #4496 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4406 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4407 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4454 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=2) [RHS<=0.7]` | #4410, #4450 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4535 `K <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4411 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4415, #4615, #4707 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4459 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4682 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #4424, #4698 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4429 `K <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.4) [RHS<=0.7]` | #4425, #4469, #4657 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4432, #4479, #4494, #4699 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4437, #4594 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4566 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4438, #4571 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4561 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4439, #4564, #4569, #4600, #4674 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4446 `K <- (Ca<=1, ID<=1, Si<=0.9) [RHS<=0.7]` | #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4453 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #4449, #4491 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4455 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=0.7]` | #4563, #4568, #4581, #4603 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4666 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4465, #4466 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4477 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4661 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4497 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4508 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4509, #4590, #4650 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4510 `K <- (Ba<=0, ID<=5, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4515 `K <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4567 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4525 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.2) [RHS<=0.7]` | #4591, #4593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4537 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #4532 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4538 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4546 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #4705 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4704 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4548, #4640, #4676 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4628 `K <- (Ca<=0, Na<=0.4, Type<=0) [RHS<=0.7]` | #4555, #4583, #4696 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4675 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #4558, #4592, #4595, #4670 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4565 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4589 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4703 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #4734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5161 `K <- (Ca<=0, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4736, #4848, #4867, #4898, #5242, #5248, #5249, #5252, #5280, #5392 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #5111, #5497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #5490 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5006 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4742 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5159 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5187, #5190, #5191, #5349 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4775 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4744, #4869, #5285, #5369 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5086 `K <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #4745, #4747, #4748, #5220, #5221, #5229, #5238, #5370 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5228 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Na<=0.9) [RHS<=0.6]` | #4750, #4752, #4753, #5089, #5090, #5225, #5372 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #4914 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #4751, #4807, #4917, #5087, #5168, #5219, #5226, #5230, #5291, #5292, #5293, #5335, #5341 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4999 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4754, #4974, #5101, #5105, #5118, #5338 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4758 `K <- (Al<=0.5, ID<=7, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4755, #4765 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5127 `K <- (Al<=0.5, ID<=4, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4759, #4968, #4993, #5214 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4760 `K <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4767, #4841, #4969, #5296 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4761, #4842, #4930, #4975 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5215 `K <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4762, #5098, #5216 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5218 `K <- (Ca<=2, ID<=9, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4764, #5102 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4766 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4768, #5055 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4769 `K <- (Al<=0.1, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #5234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5279 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #4770, #4791, #4817, #5056, #5315 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4820, #4824 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4773 `K <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0) [RHS<=0.6]` | #4829, #5332 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4776 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5091 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5479 `K <- (Ba<=0, ID<=4, Na<=0.9, Si<=0.3) [RHS<=0.6]` | #4777, #5139, #5140, #5339, #5340, #5417, #5481 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5016, #5276, #5390 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4852, #4868, #4891, #4904, #4949, #4960, #4962, #5033, #5065, #5160, #5313, #5314, #5319, #5320, #5321, #5323, #5324, #5368, #5377, #5378, #5380, #5401, #5424, #5449, #5450, #5467, #5468 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #4783 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5333 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #4785, #4859, #4961, #5025, #5170, #5207 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4786 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4910 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #5473 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4953, #5009, #5262, #5458 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4825, #4963, #4964, #5499 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5235 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #4797, #4798, #4802, #4805, #4986, #4992, #5047, #5110, #5112, #5166, #5198, #5243, #5288, #5290, #5299, #5303, #5355, #5374, #5382, #5383, #5389, #5406, #5407, #5409, #5414, #5493, #5494, #5496 | condizione ridondante × 28 |
| RHS=K, soglia 0.6 | #4800 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4799, #5375 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4801 `K <- (Ca<=1, ID<=3, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4989, #5107, #5416 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4803 `K <- (Ca<=1, ID<=6, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #4804, #4994 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4995 `K <- (Ca<=2, ID<=3, Na<=0.4, Si<=0.9) [RHS<=0.6]` | #4806, #4908, #5123 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4808 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #5079, #5194 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5245 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #4809, #4810, #4894, #4902, #5072, #5151, #5156, #5196, #5256, #5258, #5310, #5311, #5312, #5318, #5379, #5420, #5421, #5456, #5469, #5471, #5474, #5475 | condizione ridondante × 22 |
| RHS=K, soglia 0.6 | #5268 `K <- (Al<=0.9, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4865, #4886, #5360 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4948 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #4816, #5247, #5316, #5357, #5391, #5461 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4945 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #4818, #4821, #5260 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4950 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5334 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #4823, #5005 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4826 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #5073, #5075, #5169, #5188, #5325, #5470 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5239 `K <- (Ca<=1, Mg<=0.9, Na<=0) [RHS<=0.6]` | #4827, #4952, #5145, #5351, #5451 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #4830, #4924 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4831 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #4832, #4833, #4870, #4925, #5097, #5104, #5282, #5283, #5478 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #4927, #5231, #5233, #5482 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4836 `K <- (Al<=0.2, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4909, #4936, #4970, #5116, #5126 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4838 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #5088, #5227, #5286, #5294, #5336 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4840 `K <- (Al<=0.9, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #4871, #4913, #4928, #5284 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4843 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #5202, #5208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4847 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #5400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5162 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4849, #5167, #5308, #5373, #5394 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4854, #5358, #5443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4855 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5149, #5457 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4954 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #5030, #5062, #5326 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5177, #5438 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4861 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #5171, #5273, #5431 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4862 `K <- (Al<=0.9, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #4897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5250 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4863, #4864 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5083 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #4866 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5000, #5266, #5488 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4885 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=0) [RHS<=0.6]` | #5267, #5342 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #4887, #5174, #5204, #5206 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4981, #5366 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4890 `K <- (Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5440 `K <- (Al<=0.8, Ca<=3, Mg<=0.2, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #4892, #5192, #5446 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5365 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #4893, #5039, #5046, #5367 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5068 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #4895, #5044, #5141, #5347, #5363 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4899 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #4900, #5070, #5143, #5155, #5158, #5246, #5257, #5277, #5381, #5422 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5254 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5029 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5071 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4912 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #5095 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5302 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #4915, #5106, #5114, #5115, #5165, #5289, #5405, #5413 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4920 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.6]` | #4918, #5415 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4919, #5403 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5049 `K <- (Al<=0.9, Ca<=1, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4922 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4932 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #5012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4933 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #4935, #5432 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4951 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4956 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #5200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4965, #5052, #5386, #5426 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5212, #5427 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4988 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4967, #5213 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4971 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4972, #5119, #5120 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4973 `K <- (Al<=0.8, Ca<=3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4978 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5385 `K <- (Ca<=1, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #4985, #5356 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5129, #5476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5092 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5001, #5223, #5295 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5164 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #5003 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5184 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5007, #5183 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5331 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #5008, #5255 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5010 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5018 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #5271, #5307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5019 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #5304, #5305, #5306 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5084, #5236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5396 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #5022, #5173, #5237, #5251, #5272 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5045, #5066, #5067, #5343, #5361 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5037, #5040, #5061, #5064, #5348 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5038, #5042, #5344, #5345 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5043 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #5346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5048 `K <- (Al<=0.9, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5050, #5051, #5217, #5430 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5053, #5054, #5371, #5384, #5411, #5428, #5429 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5059 `K <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #5264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #5060, #5362 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5453 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #5077 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #5197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5093 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5094, #5096 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5477 `K <- (Ba<=0, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5099, #5137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5117 `K <- (Al<=0, Ca<=2, ID<=9, Na<=0.5) [RHS<=0.6]` | #5135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5134 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5125, #5492 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5131 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #5132, #5486, #5489 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462, #5466 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5172 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5459 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5178, #5444 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5179 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5182, #5439, #5442 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5181 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5195 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #5269 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5203 `K <- (Ba<=0, Ca<=6, Mg<=0, Na<=0.9, Si<=0.5) [RHS<=0.6]` | #5205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5222 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #5224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5240 `K <- (Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #5448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5263 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5353 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #5408 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5404, #5410 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5436 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5500 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #5546, #5747 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5558, #5723 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5502 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #5559, #5592, #5608, #5724, #5741 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #5503 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #5606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5562 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.5]` | #5505, #5506, #5507, #5540, #5541, #5573, #5574, #5576, #5577, #5604, #5605, #5611, #5612, #5613, #5623, #5625, #5686, #5687, #5729, #5730, #5751, #5752, #5753 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.5 | #5508 `K <- (Al<=0, Ba<=0, ID<=8, Mg<=0.1, Si<=0.9) [RHS<=0.5]` | #5538, #5666, #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5509 `K <- (Al<=0.1, ID<=8, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #5510, #5603, #5624, #5628, #5689 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5738 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5511, #5513, #5529, #5543, #5544, #5621, #5640, #5685, #5692 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5630, #5705, #5716, #5733 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5589 `K <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0) [RHS<=0.5]` | #5516, #5571, #5575, #5648 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #5522 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #5579, #5583, #5615, #5676, #5703 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5633 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.9) [RHS<=0.5]` | #5525, #5547, #5557, #5590, #5597, #5600, #5706, #5732 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5535 `K <- (Al<=0.9, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5596, #5679 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5561 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #5536, #5680, #5682, #5710 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5539 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.5]` | #5598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5566 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5569 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5700, #5718 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5591 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #5670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5593 `K <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.5) [RHS<=0.5]` | #5731, #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5607 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #5610, #5617, #5627, #5637, #5645, #5749, #5750 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5740 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5626, #5693, #5742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5642 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #5629, #5704, #5715, #5737 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5696 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #5674 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5755 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #5817, #5833, #5909 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #5821 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #5759, #5764, #5767, #5805, #5846, #5860, #5862, #5864, #5876 | condizione ridondante × 9 |
| RHS=K, soglia 0.4 | #5769 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5837, #5867 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5779 `K <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.4]` | #5827, #5847, #5861, #5863, #5874 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5793 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.7, Si<=0.2) [RHS<=0.4]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5794 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #5914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5804 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5825 `K <- (Al<=0.1, Ca<=0, ID<=1, Type<=0) [RHS<=0.4]` | #5910, #5911 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5831 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #5918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5901 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5842 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5917 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #5852, #5858 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5872 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5930 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #5946, #5960, #5983 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #5933 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5967 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5936 `K <- (Al<=0.6, ID<=9, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #5937, #5954, #6036 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #5938 `K <- (Al<=0.7, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5956, #6035 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5939, #5955, #6037, #6043, #6055 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5949 `K <- (Al<=0.1, Ba<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5966, #6015 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #5982 `K <- (Al<=0, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=0.3]` | #5965, #5968, #5986, #5987, #5991, #6001, #6051, #6056 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5969 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5975 `K <- (Al<=0, Ba<=0, ID<=4, Si<=0.2) [RHS<=0.3]` | #6014, #6042, #6059 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5989 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #6047, #6048, #6053, #6054 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6090 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6069, #6076, #6078, #6110, #6112, #6236 | condizione ridondante × 6 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6073, #6113, #6238, #6245, #6256, #6268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6156 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #6079, #6083, #6157, #6182, #6261, #6275 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #6092 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6121, #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6469 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #6461 `Ca <- (Ba<=0, Si<=0.9) [RHS<=9]` | #6464 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #6466 `Ca <- (Mg<=0.9, Si<=0.9) [RHS<=9]` | #6468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6470 `Ca <- (Al<=0.4) [RHS<=8]` | #6483 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #6472 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6479 `Ca <- (Al<=0.9, Na<=0.9) [RHS<=8]` | #6474, #6477 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6485, #6486, #6487 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #6532 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #6488, #6490, #6516, #6530, #6540 | condizione ridondante × 5 |
| RHS=Ca, soglia 7 | #6489 `Ca <- (ID<=9, Si<=0.9) [RHS<=7]` | #6519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6542 `Ca <- (Al<=0.2, Mg<=0.9) [RHS<=7]` | #6491 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6492, #6528, #6541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #6494 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #6522, #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6518 `Ca <- (K<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6498, #6517 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6500 `Ca <- (ID<=5) [RHS<=7]` | #6506 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6520 `Ca <- (Al<=0.2, ID<=9, K<=0.4) [RHS<=7]` | #6501 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6512 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6527 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #6510 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6523 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #6524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6529 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571, #6603 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6587, #6601, #6631 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6548 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #6564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6565, #6572, #6593, #6609, #6623 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6550, #6604 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6552 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #6551, #6556 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6557 `Ca <- (Mg<=0.9, Na<=0.3) [RHS<=6]` | #6597 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6559 `Ca <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=6]` | #6558, #6630 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6614 `Ca <- (K<=0.5, Na<=0.9, Si<=0.9) [RHS<=6]` | #6560, #6613 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6581 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #6561, #6569, #6605 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #6566 `Ca <- (ID<=4, Na<=0.9) [RHS<=6]` | #6574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6567, #6634 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6576, #6590, #6592, #6598 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6607 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=6]` | #6585, #6615, #6633 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6596 `Ca <- (Al<=0.9, Ba<=0, Na<=0.9, Si<=0.8) [RHS<=6]` | #6594, #6595, #6618 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6599, #6600 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6608 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=4) [RHS<=6]` | #6617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6610 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=0.9) [RHS<=6]` | #6624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6627 `Ca <- (Al<=0.3, K<=0.5, Si<=0.9, Type<=4) [RHS<=6]` | #6611, #6612, #6628 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6804 `Ca <- (Al<=0, K<=0.4, Type<=0) [RHS<=5]` | #6636, #6695, #6699 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6689 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #6637, #6737 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638, #6806, #6807 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6639 `Ca <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=5]` | #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640, #6808 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6738 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #6641, #6823 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6644, #6650, #6673, #6717, #6720, #6753, #6763, #6789, #6830 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6647, #6686, #6694, #6769 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6649, #6770 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6652 `Ca <- (Al<=0.9, Mg<=0.9, Na<=0.3) [RHS<=5]` | #6667, #6743, #6745 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6826, #6827, #6828 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6658 `Ca <- (Al<=0.2, K<=0.9, Si<=0) [RHS<=5]` | #6687, #6698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6659 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #6661, #6662, #6672, #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736, #6773 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6707, #6742, #6750, #6760, #6783, #6785, #6794, #6801, #6802 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6781 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6777 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6666, #6674 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6668 `Ca <- (ID<=9, K<=0.5, Si<=0.2) [RHS<=5]` | #6723, #6821 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6724 `Ca <- (Al<=0.6, ID<=9, Si<=0.3) [RHS<=5]` | #6669, #6824 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6705 `Ca <- (ID<=9, K<=0.1) [RHS<=5]` | #6670 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6676, #6752, #6762 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6792 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #6677, #6683, #6685, #6788 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751, #6761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6755, #6765 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6681, #6756, #6766 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6757 `Ca <- (Al<=0.5, Ba<=0, Na<=0.9, Si<=0.3) [RHS<=5]` | #6682, #6767 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6831 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #6684, #6718, #6754, #6758, #6764, #6768, #6786 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688, #6693 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6692 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6703 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6739 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759, #6778, #6825 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6711 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #6719 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6714 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #6779, #6787, #6832 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6747 `Ca <- (ID<=9, K<=0.4, Na<=0.7, Si<=0.9) [RHS<=5]` | #6715 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6721, #6833 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6727 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #6725, #6726 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6730, #6774, #6795 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6744 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #6780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6803 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #6810 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6811, #6813, #6814, #6816 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #6845 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0) [RHS<=4]` | #6835, #6856, #6872, #6966 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6837, #6902, #6960, #6971, #7014 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #6838 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #6904, #6967, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #6839 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #6943 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6905 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #6840, #6968, #7017 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6963 `Ca <- (Al<=0.9, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6846, #6848, #6857, #6859, #6860, #6885, #6886, #6919, #6933, #6938, #6939, #6961, #6985, #6987, #7009 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6976 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6970 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #6852, #6861, #6906, #6965 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6858 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | #6962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6862 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #6907, #6949 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7013 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #6866, #6875 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867, #6877 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913, #6975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912, #6992 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6876 `Ca <- (Al<=0, Ba<=0, Na<=0.9, Si<=0.5, Type<=3) [RHS<=4]` | #7011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6903 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #6878, #6941 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6879 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6880 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #6884, #6993, #6994 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6981 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.9) [RHS<=4]` | #6889, #6930 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6890 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=4]` | #7008 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6891 `Ca <- (K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6979 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #6895 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6953 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=4]` | #6896, #6899, #6980 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6898, #6977 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6901 `Ca <- (Al<=0.9, ID<=9, Si<=0) [RHS<=4]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6908 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6946 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.5, Type<=0) [RHS<=4]` | #6914 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6917, #6918, #6937 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923, #7012 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6945 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #6922, #6964 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6924 `Ca <- (ID<=9, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6942 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #7010 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7024, #7075 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7388 `Ca <- (Ba<=0, K<=0.8, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7025, #7031, #7064 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7026, #7029, #7315 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7027 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #7316 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7034 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #7190, #7459 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7035 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #7461 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7077, #7081, #7083, #7127, #7169, #7360, #7365, #7371, #7476 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7161, #7331, #7335, #7378, #7422 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7160, #7274, #7324, #7376, #7417, #7424, #7425 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7271, #7275 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7043 `Ca <- (Al<=0.3, K<=0, Si<=0) [RHS<=3]` | #7373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7045, #7046, #7068, #7094, #7095, #7171, #7194, #7227, #7253, #7264, #7297, #7298, #7299, #7409, #7474 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047, #7173, #7254 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7368 `Ca <- (Al<=0.7, K<=0.8, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7078, #7163, #7252 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7049 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7052 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #7051, #7118 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7055 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #7193, #7295 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7058, #7294, #7404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7154, #7265, #7395 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7059 `Ca <- (ID<=3, K<=0.9, Si<=0.3) [RHS<=3]` | #7125, #7292, #7383 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7122, #7269, #7287 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7140 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #7061, #7445 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7326, #7362, #7375 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7119, #7142, #7235, #7273, #7288 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7066 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=3]` | #7311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7165 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #7067, #7164 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7069 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #7072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7071, #7231, #7322, #7439, #7468 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7076 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #7082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7079 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7367, #7470 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7080, #7300 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7343 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #7087, #7148 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7089 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7150 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #7091 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7479 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=3]` | #7093 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7483 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #7096, #7337, #7390 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7135 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #7098, #7137, #7212 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7196 `Ca <- (Al<=0.4, Mg<=0.9, Si<=0) [RHS<=3]` | #7099, #7110, #7197, #7199, #7341, #7354, #7357, #7358, #7377, #7381, #7391, #7419, #7426, #7427 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #7100 `Ca <- (K<=0.1, Na<=0.4, Si<=0.1, Type<=3) [RHS<=3]` | #7101, #7184 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7216, #7217 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7104 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #7379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7107, #7208, #7210, #7211, #7218 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223, #7338, #7350 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7116 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Na<=0.2) [RHS<=3]` | #7455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7238, #7399 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7401 `Ca <- (Al<=0.6, ID<=9, K<=0.9, Si<=0.3) [RHS<=3]` | #7124, #7267, #7293, #7385, #7406 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7126, #7229, #7256, #7318 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7129 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #7429 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7136 `Ca <- (Al<=0, K<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7138, #7203, #7204, #7450 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7141 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #7257 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7201 `Ca <- (Al<=0.3, K<=0.9, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7144, #7219 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7202 `Ca <- (Al<=0.3, K<=0.9, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7146, #7147 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7149 `Ca <- (Al<=0, Ba<=0, Na<=0.9, Si<=0.5, Type<=1) [RHS<=3]` | #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7151 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7402 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.7) [RHS<=3]` | #7155, #7266 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7156 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #7430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7158 `Ca <- (Al<=0.9, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7336, #7380, #7423, #7471 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7305 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=3]` | #7166, #7309, #7310 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7408 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7167, #7174, #7177, #7278, #7411 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7325 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #7168, #7330, #7359, #7420 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7170, #7280, #7281, #7283 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7175 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=0.9, Type<=2) [RHS<=3]` | #7180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7412 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #7176 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7179 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #7282 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7364 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=3]` | #7182, #7185, #7303, #7384 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7442 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.6) [RHS<=3]` | #7186, #7320 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7361, #7370, #7480 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7205, #7206 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7351 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7207 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7486 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #7213, #7347 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7214, #7478 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7220, #7418 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7302, #7415, #7435, #7437, #7477 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7440 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7233, #7314, #7416, #7432, #7438, #7464 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7234 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7237 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7243 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=3]` | #7241, #7296, #7473, #7475 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7436 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7242, #7247, #7313 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7244 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.9, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7246, #7304, #7306, #7307, #7312, #7414 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7319 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=3]` | #7248, #7249, #7250, #7251, #7317, #7323 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #7263 `Ca <- (ID<=9, K<=0.3, Na<=0) [RHS<=3]` | #7277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7403 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Si<=0.5) [RHS<=3]` | #7268, #7400 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7270 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #7407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7279 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #7285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7290 `Ca <- (ID<=9, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=3]` | #7289, #7291 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7308 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7433 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=3]` | #7321, #7413 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7333 `Ca <- (Al<=0.8, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7389 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7397 `Ca <- (Al<=0.2, ID<=3, K<=0.3, Si<=0.9) [RHS<=3]` | #7405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7398 `Ca <- (Al<=0.1, ID<=9, K<=0.3, Si<=0.7) [RHS<=3]` | #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7449 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7458 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #7454 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7696, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7490 `Ca <- (Al<=0, ID<=4, Na<=0.9) [RHS<=2]` | #7515, #7598, #8033, #8034, #8035, #8098, #8238, #8244, #8293 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7496 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #7495, #7906 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7499, #7785, #8056, #8124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7500 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7851, #8193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7831 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0) [RHS<=2]` | #7501, #7579, #7678, #7853, #7903, #8059, #8198, #8288 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7857 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7503, #7783, #7830, #7861, #8195 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7504, #7576, #7789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7506, #7575, #7733, #7784, #7791, #7825, #7865, #7946, #8058, #8135, #8201, #8202, #8273 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7508 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8039 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #7509 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7510 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #7599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8060 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7668, #7753, #8176, #8241 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8036 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=0.9) [RHS<=2]` | #7513, #7646, #8233 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7514, #7523, #7659, #7661, #7663, #7838, #8061, #8171, #8224, #8248, #8257, #8305, #8306 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7519 `Ca <- (Ba<=1, ID<=9, Mg<=0, Si<=0.3) [RHS<=2]` | #7554, #7665, #8186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8231 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7525 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7526 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #7537, #7653, #8000 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7556 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #7527, #7528, #8008 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7818 `Ca <- (Fe<=0, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7531, #7532, #7617, #7657 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8014 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #7533, #7634, #7658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8177 `Ca <- (ID<=9, K<=0.9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7534, #7535, #7592, #7846, #7872, #8298 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7538, #7888, #8185, #8300 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8001 `Ca <- (Al<=0.9, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #7540, #8009, #8047 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7549 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #7542, #7631 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7543 `Ca <- (Al<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #7869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7815 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #7545 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7547, #7780, #8115, #8199 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7550 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #7548 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7935 `Ca <- (ID<=3, K<=0.9, Si<=0) [RHS<=2]` | #7552, #7803, #7819, #7834, #7875, #7883, #7885, #7907, #7936, #8048, #8049, #8097, #8102, #8178, #8179 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7816 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #7553, #7616, #7621, #8018 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7557, #7564, #8073 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7558, #7671 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7798 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #7559, #7561, #7578, #7584, #7629, #7709, #7712, #7713, #7714, #7715, #7732, #7799, #7811, #7812, #7823, #7896, #7897, #7920, #7925, #7979, #8015, #8077, #8080, #8081, #8085, #8138, #8219, #8223, #8236, #8259, #8286, #8289, #8312 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=Ca, soglia 2 | #7982 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7560, #7563, #7703, #7814, #8076 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7976 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #7603, #7807, #8078, #8314 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7700 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7566, #7716 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7568 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7751, #7760, #8162 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8215 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7572, #7583, #7724, #7770, #8258 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7573, #7828, #7893, #7953, #8050, #8054, #8120, #8270 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7580, #7767 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7958 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7948 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.9) [RHS<=2]` | #7586, #7587, #7606, #7736 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7604 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7588, #7685, #7739, #7742, #7766 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7684 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7589, #7610, #7686, #7734, #7765, #7942 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7590 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8175 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #7593, #7873 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7933 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7594 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #7596, #7597, #7601, #7754, #7755, #7820 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #8180 `Ca <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7605 `Ca <- (Ba<=1, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=2]` | #7602, #7694, #8154, #8166 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7959 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7679, #8167 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7609 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #7608, #7680, #7681, #7682, #7690, #7763, #7960, #7961 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7611, #7675 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7968 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7612, #7614, #7615, #7740, #7967, #7970, #8165, #8170 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7613, #7692, #7693, #7741, #7768, #7966, #7969 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8004 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #7618 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8022 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #7619, #7698, #8045 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8065 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #7620, #7624, #7792, #7795, #7821, #7871, #8016, #8287 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #8006 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #7622, #7623, #7636, #8046 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8010 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #7626 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7633 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #7635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8012 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #7637 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8013 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #7638 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7640 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.9) [RHS<=2]` | #7641, #7988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7642 `Ca <- (Al<=0, ID<=9, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8294 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8106 `Ca <- (Al<=0.5, ID<=1, Si<=0.9) [RHS<=2]` | #7643, #8235 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7652, #7654, #7840, #7987, #7999, #8031, #8148 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7645 `Ca <- (Al<=0.5, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7989, #8089 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #7993, #8096, #8146 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7649 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7650 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8094 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7997, #8095, #8147 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7669 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #7656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8252 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.4) [RHS<=2]` | #7660, #8229, #8321 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7662, #7874, #8250, #8307 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8032 `Ca <- (Al<=0.4, ID<=9, K<=0, Na<=0.9) [RHS<=2]` | #7664, #8172 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7886 `Ca <- (Al<=0.1, ID<=4, Na<=0.9, Si<=0.5) [RHS<=2]` | #7666, #8066, #8240 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8099 `Ca <- (Al<=0, ID<=5, Si<=0.2) [RHS<=2]` | #7667, #7884, #8103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7674 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7670, #8311 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7672, #7764 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7676 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7738, #8026 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7689, #7735, #7759, #8027, #8158, #8308 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7683 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7706, #7719, #8150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8074 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #7688, #8083, #8084, #8313 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7691, #7786 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7695 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #7769 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #7701, #7705, #7749, #7750, #7761, #7762, #8119, #8133, #8149 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7899 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #7707, #7725 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #7975, #8282 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7718 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #7720 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7722 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7723 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8139 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8290 `Ca <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.8) [RHS<=2]` | #7731 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7744 `Ca <- (Ba<=1, Fe<=0, ID<=2, Na<=0.9, Si<=0.2) [RHS<=2]` | #7817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7746 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=2]` | #7748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7771 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #7923, #7924, #8220, #8222, #8260, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #7940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773, #8114 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #7774, #8117, #8127, #8128, #8137 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7775 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #7776, #8052, #8053 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8264 `Ca <- (Al<=0.4, Ba<=1, K<=0.9, Mg<=0.3, Na<=0.9) [RHS<=2]` | #7777, #7779, #8208, #8209 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8265 `Ca <- (Al<=0.5, Ba<=1, K<=0.7, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7778, #8204, #8205, #8207 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #7781, #8129, #8136 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #7782, #8130 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7787 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #7963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #7788, #7965, #8278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7790, #8125, #8263 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7793 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #7794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7797 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #7822, #8017, #8021 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7805 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #7981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #8160 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7826, #8267 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8206, #8266 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7832, #8091, #8092, #8093 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8104 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #7835 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7836, #7927, #7986, #8088, #8116, #8254 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #8069 `Ca <- (Ba<=0, ID<=9, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #7839, #7908, #8070, #8071 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8230 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #7841, #8255 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8141 `Ca <- (ID<=9, K<=0.1, Na<=0.1) [RHS<=2]` | #7842, #7844 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7878 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7845, #8297 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7852, #7864, #8055, #8118, #8122, #8126 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7854 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #8057, #8131 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8121, #8123 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7880, #8174, #8239 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8301 `Ca <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #7881, #7882 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7890 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #8302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944, #7954 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7895 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #8274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7916 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0) [RHS<=2]` | #8283 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7983 `Ca <- (Al<=0.9, Ba<=0, Mg<=0, Si<=0.2) [RHS<=2]` | #7921 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7929 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7926, #8090 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7930 `Ca <- (ID<=3, K<=0.6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7931 `Ca <- (ID<=9, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #7932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7992, #8145 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7937 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=2]` | #7956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7939 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #7957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7943 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #7950, #7972 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7973 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=2]` | #7945, #7951 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7952 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #8157, #8163 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964, #8276 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7978 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #8272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7984 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7990 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8040 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=0.9) [RHS<=2]` | #7994 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7998 `Ca <- (Al<=0.9, Ba<=0, ID<=7, Mg<=0.9, Na<=0.7) [RHS<=2]` | #7996, #8068 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8011 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #8072, #8079, #8280, #8281 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8023 `Ca <- (K<=0, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #8316, #8317 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8309 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8028, #8082 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8075 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #8029 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8030 `Ca <- (Al<=0, ID<=9, K<=0.9, Na<=0.5) [RHS<=2]` | #8242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #8037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8203, #8271 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8086 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #8320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8134 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8113 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #8200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8144 `Ca <- (Fe<=0, K<=0.9, Na<=0.9, Si<=0, Type<=0) [RHS<=2]` | #8292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8152 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #8184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8232 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Si<=0.4) [RHS<=2]` | #8234, #8249 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8284 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.3) [RHS<=2]` | #8291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8325 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #9468 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8327 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0) [RHS<=1]` | #8461, #8493, #8588, #8591, #8943, #9048, #9190, #9235 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8329 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #8942 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8452 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8331 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #8453 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8356, #8362, #8399, #8454, #8458, #8598 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #9295 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8335 `Ca <- (Al<=0.4, ID<=4, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9018 `Ca <- (Ba<=1, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8336, #8595 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8337, #8377, #8415, #9019, #9040 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8338 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #8456, #8459, #8596 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8339 `Ca <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #8985, #9027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8608 `Ca <- (Al<=0, ID<=9, Mg<=0.6, Na<=0.5) [RHS<=1]` | #8340, #8612, #8613, #9066 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9389 `Ca <- (Al<=0.3, ID<=9, K<=0.1, Si<=0.1) [RHS<=1]` | #8341, #8376, #8703, #8706 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8342 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8353, #9013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8348 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #8344, #8346, #8360, #8361, #8604, #8983, #9028, #9043 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8616 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #8345, #9296 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8350 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #8349, #8651, #9020 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8358 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #8352, #9042 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8354 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #9025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8355 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #8507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8363 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #8499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9384 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #8364, #8429, #8494, #8513, #9045, #9062 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9067 `Ca <- (Al<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=1]` | #8365, #8432, #8514, #8515, #8516, #9046, #9238, #9241, #9375, #9385, #9395 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #8366 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #8707 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8374 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8375 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8379 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Mg<=0, Si<=0.1) [RHS<=1]` | #9331, #9362, #9363 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8380 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8381 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8405, #8419, #8422 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9240 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #8382, #8523, #8525, #9029, #9373, #9394, #9397 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9039 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.9, Si<=0.3) [RHS<=1]` | #8383, #8384, #8414 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #8413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8386 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8387, #8980 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390, #9106 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8392, #8676, #8677, #8683, #9256, #9257 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9084 `Ca <- (Al<=0.8, Fe<=0, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #8393, #8975, #9085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8601 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8394, #8599, #9368 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8986 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8395, #8398, #8400, #8443, #8593, #8643, #8645, #8647, #8653, #8977, #8984 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9014 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8406, #8409, #8421, #9036 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9032 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8401, #8410 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9033 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.1, Si<=0.7) [RHS<=1]` | #8402, #9012 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9178 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #8403 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9038 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #8404, #9022 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407, #9041 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9031 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=1]` | #8412, #9261, #9264 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9024 `Ca <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.9, Si<=0.1) [RHS<=1]` | #8416 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8417 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=1]` | #8603, #9364 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8672 `Ca <- (Al<=0.2, ID<=8, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8418, #8420, #8670 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8424, #8586, #8723 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8557 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=1]` | #8425 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8426 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #8428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8431, #8511, #9242, #9393 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8433 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8522, #9172 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8611, #9098, #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8438 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #8615, #9101, #9176 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8440 `Ca <- (ID<=6, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9003 `Ca <- (ID<=6, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8441, #8442, #9004, #9088 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8444 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8979 `Ca <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8445, #8446, #8449, #8633, #8634, #8636, #8640, #9091 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8993 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8447 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9021 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #8455, #8597 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8457, #8650 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8992 `Ca <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #8460 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8464 `Ca <- (ID<=8, K<=0.9, Mg<=0, Si<=0.1) [RHS<=1]` | #8686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9092 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #8466, #8467, #8679, #8684, #9229, #9270, #9318, #9319, #9366, #9367, #9376, #9459 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8468 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #8696 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8469 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #8699, #9343 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8470 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=0.9) [RHS<=1]` | #9108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9111 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8473, #9466 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #9203 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8958 `Ca <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #8476, #8480, #8489, #8742, #8743, #8744, #8752, #8780, #8790, #8791, #8792, #8964, #8966, #9119, #9121, #9250, #9251, #9287, #9356, #9444, #9450, #9461, #9478 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #8478 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #9148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8719 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8479, #8727, #9206 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8481, #8714, #8867, #9130 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #8482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8483 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #9208, #9307 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8484 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=0.9) [RHS<=1]` | #9404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8485 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8749 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8486, #8544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8736 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8488, #8735, #8896 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #8746, #8963, #9134, #9143 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9116 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.9) [RHS<=1]` | #8491, #8492, #9220, #9410 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8495 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=0.9, Si<=0.7) [RHS<=1]` | #8702, #9009 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9068 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #8497, #9328, #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8500 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8502, #8520, #9010 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8501 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8504 `Ca <- (Al<=0.2, ID<=9, K<=0, Na<=0.3, Si<=0.9) [RHS<=1]` | #8503, #8506 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9390 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #8510, #9396 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9374 `Ca <- (Al<=0.1, ID<=3, K<=0.9, Si<=0.9) [RHS<=1]` | #8512, #9237 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9077 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #8517 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9059 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #8519 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9398 `Ca <- (Al<=0.7, ID<=1, K<=0.9, Si<=0.4) [RHS<=1]` | #8524 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8526, #8527, #8804, #8814 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9123 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8528, #8821, #8839, #8855, #9302 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8826, #8854 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8830 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8530, #8820, #8853 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8750 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #8531, #9213 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8532 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=0.9, Type<=1) [RHS<=1]` | #8533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8534 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.5, Na<=0.7, Si<=0.8, Type<=1) [RHS<=1]` | #8535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9205 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Si<=0.6, Type<=3) [RHS<=1]` | #8536, #8808, #8835 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8852 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.5) [RHS<=1]` | #8537, #8538, #8539 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8540 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8541 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8787 `Ca <- (Al<=0.8, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8548, #8799 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8876, #8908, #8909, #9244, #9309, #9310, #9460 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9399 `Ca <- (Ba<=1, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #8552, #8763, #8802, #9144, #9442, #9448, #9449 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8553 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8797, #8887 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8554 `Ca <- (Ba<=1, Mg<=0.9, Na<=0, Si<=0.4, Type<=0) [RHS<=1]` | #8800, #8801, #8880, #8881, #8907, #8912 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9183 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #8556 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8559 `Ca <- (Ba<=0, K<=0.3, Mg<=0.9, Na<=0, Si<=0.6) [RHS<=1]` | #8718, #8842, #9350 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8560 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8565, #9154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9289 `Ca <- (K<=0.9, Mg<=0, Na<=0.3, Si<=0) [RHS<=1]` | #8566, #8581, #8582, #8622, #8681, #8730, #9435 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8946 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #8568, #8951, #8952, #9191, #9225, #9439 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8574 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #9413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8575 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #8579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9189 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #8577, #8918, #9288, #9445 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8580, #8721, #8729, #9463 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8944 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #8583, #9054, #9187 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9055 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #8589 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #8602, #9233, #9234, #9338 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9267 `Ca <- (Al<=0, ID<=1, Si<=0.9) [RHS<=1]` | #8610 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8617 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9073, #9180, #9327, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9103, #9297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8619 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #9044, #9177, #9179, #9266 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9231 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8621, #8680, #9007, #9321, #9382 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8623 `Ca <- (ID<=9, K<=0.9, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8701 `Ca <- (Al<=0.5, ID<=5, K<=0.2, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8624, #9484 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8627 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8690, #8711 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8628 `Ca <- (ID<=5, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9383 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #8630, #8868 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8639 `Ca <- (Al<=0.3, ID<=9, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #8669, #9090, #9361 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8641, #8655, #8996 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8976 `Ca <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8644, #8648 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8988 `Ca <- (ID<=4, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8649, #8652, #8658, #8994 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8654 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9000 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8656, #8661 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8999 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #8660 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8662, #8666, #8673 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8663 `Ca <- (Al<=0.9, ID<=9, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8692 `Ca <- (Al<=0.7, ID<=4, K<=0.9, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8664, #9001 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8685 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8667, #9002 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8671 `Ca <- (Al<=0.3, ID<=7, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=1]` | #8674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9381 `Ca <- (Al<=0.2, ID<=9, K<=0, Si<=0.7) [RHS<=1]` | #8682, #9386 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9392 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #8687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8693 `Ca <- (Al<=0.8, ID<=4, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8698 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8709 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #9483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9275 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8710, #9298 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8715, #8720, #8740, #8893, #8967, #9462 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8724 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #8863 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8731 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #9214 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8732 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #8733, #8766, #8895 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8734 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #8813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #8817, #9470 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8738 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3) [RHS<=1]` | #8819 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8894 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9473 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=1]` | #8741, #8753, #8822, #8897, #9471 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8745 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8850, #8851 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8751 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8845 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #8811, #8812 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8756, #9147 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8957 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #8758, #8762, #9127 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9142, #9304 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8760 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8768 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8764, #9150 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #9146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8767 `Ca <- (Al<=0.6, K<=0.9, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #8781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9050 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #8774, #8775 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9236 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #8778, #8955, #8962, #9184, #9196, #9355, #9464 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9316, #9317 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9139 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #8785, #8837 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8935 `Ca <- (K<=0.9, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #8793, #8794, #8795, #8873, #8874, #8875, #8936, #8937, #9353, #9354, #9436, #9437, #9472 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #9434 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #8798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8805 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=1]` | #9204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8809, #8864 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9211 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Si<=0.8, Type<=3) [RHS<=1]` | #8810, #8834, #9212 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8836 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8) [RHS<=1]` | #8818, #8825, #8833, #8843, #8849, #8857 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8823 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8824 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #8829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8858 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.5) [RHS<=1]` | #8841, #8856 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8844 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #9216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9080 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #8859, #9149 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9132 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.8) [RHS<=1]` | #8862, #9131, #9218 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8869 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8890, #8923, #8927, #8929 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8910, #8931, #9475, #9476 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8878 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8928 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8879 `Ca <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8883, #8911 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9273 `Ca <- (K<=0.1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #8885, #8913, #8917, #8919 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8925 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8924 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8902, #8921, #8922, #8926 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9322 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8891, #8990, #9105 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8892 `Ca <- (Al<=0.8, Ba<=0, Fe<=0, ID<=1, Si<=0.4) [RHS<=1]` | #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8903 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #8898, #9303 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8904 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #8900, #9300 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8905 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8906 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8915, #9301 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8914 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #9312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8934 `Ca <- (K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8933, #9271, #9272, #9280, #9482 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8939 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.9, Type<=0) [RHS<=1]` | #9279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9285 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #8940, #8941, #9281, #9286 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8945 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #9188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8954 `Ca <- (Al<=0.1, Na<=0, Si<=0.3, Type<=2) [RHS<=1]` | #9425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8959 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #9262 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8970 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.9) [RHS<=1]` | #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8971 `Ca <- (Fe<=0, ID<=1, K<=0.9, Na<=0.7, Si<=0.9) [RHS<=1]` | #8972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8974 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #9166, #9452 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9005 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #9006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9011 `Ca <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=1]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9074 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #9078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9185 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #9083 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9095 `Ca <- (ID<=1, K<=0.8, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9107, #9265, #9278 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9096 `Ca <- (ID<=2, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=1]` | #9175 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9097 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9292 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #9099, #9423 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9118 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #9249, #9421 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9428 `Ca <- (Al<=0, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #9124 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9247 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=1]` | #9125, #9133, #9219, #9306, #9467 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9152 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=1]` | #9351 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9157 `Ca <- (Al<=0.4, Ba<=0, Mg<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #9418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9446 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0, Si<=0.5) [RHS<=1]` | #9160 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9162 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0, Si<=0.9) [RHS<=1]` | #9412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9163 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #9164, #9315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9169 `Ca <- (Al<=0, Ba<=0, ID<=9, Mg<=0.6, Na<=0.9) [RHS<=1]` | #9255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9239 `Ca <- (Al<=0, Ba<=0, ID<=4, Si<=0.9) [RHS<=1]` | #9171, #9258, #9379 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9173 `Ca <- (Al<=0.5, Ba<=0, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #9226 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9207 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #9209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9405 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9210 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9230 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #9320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9232 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #9391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #9243 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9253 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9283 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9276 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #9277, #9299 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9332 `Ca <- (Ba<=0, ID<=9, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #9339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9333 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #9334, #9357, #9358 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9335 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9336, #9359, #9360 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9345 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #9347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9346 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=1]` | #9348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9408 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #9349 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9365 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #9369 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #9416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9407 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #9415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #9424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9479 `Ca <- (Al<=0.2, K<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9683 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #9489, #9492, #9533, #9610 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #9493 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #9498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9495 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #9541, #9552, #9761 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9594 `Ca <- (ID<=3, K<=0.9, Mg<=0.1, Si<=0) [RHS<=0]` | #9496, #9499, #9500, #9518, #9519, #9520, #9842, #9907, #9912, #9919, #9921, #9927, #9941 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9509 `Ca <- (Al<=0.8, ID<=9, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #9497, #9918, #9967 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9821 `Ca <- (ID<=6, K<=0, Na<=0.3, Si<=0) [RHS<=0]` | #9502, #9624, #9644, #9652, #9653, #9654, #9716, #9822, #9827, #9854, #9925, #9938, #9948 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9684 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #9514, #9526, #9527, #9528, #9555, #9685, #9686, #9691, #9702, #9717, #9727, #9728, #9729, #9986, #9993 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #9521 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9690 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9523, #9542 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9531 `Ca <- (Al<=0.1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9556, #9591, #9592, #9647, #9655, #9732 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9532 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9949, #9973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9538 `Ca <- (Al<=0, Ba<=0, ID<=2, Mg<=0.6, Si<=0.9) [RHS<=0]` | #9572, #9573, #9612, #9616, #9758 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #9991 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #9543 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9964 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9548, #9551 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9589, #9603, #9604, #9607, #9608, #9618, #9636, #9637, #9638, #9639, #9640, #9641, #9642, #9651, #9657, #9660, #9662, #9694, #9726, #9750, #9812, #9814, #9816, #9880, #9915, #9951 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #9562 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #9596, #9673, #9695, #9744, #9752, #9813, #9815, #9873, #9913, #9950 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #9565 `Ca <- (ID<=1, K<=0.9, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9566 `Ca <- (ID<=2, K<=0.9, Mg<=0, Na<=0.1) [RHS<=0]` | #9576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9696 `Ca <- (Al<=0.4, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9567, #9735, #9855 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9595 `Ca <- (ID<=1, K<=0, Mg<=0, Si<=0.3) [RHS<=0]` | #9759, #9766, #9774 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9597 `Ca <- (Ba<=0, ID<=1, K<=0, Na<=0.6, Si<=0.5) [RHS<=0]` | #9611, #9643, #9659, #9674, #9706, #9713, #9743, #9806, #9863, #9916, #9939, #9942, #9997, #9998 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #9600 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Na<=0.7) [RHS<=0]` | #9650, #9676, #9697, #9745, #9754, #9859, #9885, #9922 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9602, #9677, #9699, #9746, #9757, #9862, #9901 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #9609 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9622, #9678 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9818 `Ca <- (ID<=1, K<=0.5, Na<=0.2, Si<=0.1) [RHS<=0]` | #9649 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9656 `Ca <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #9722, #9825, #9853, #9943, #9944, #9946 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9692 `Ca <- (Al<=0, ID<=1, Mg<=0.6, Na<=0.9) [RHS<=0]` | #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9748 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9701, #9723 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9703 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #9856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9751 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9704, #9705, #9765, #9805, #9999 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9760 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #9708, #9857, #9858 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9742 `Ca <- (Al<=0.3, ID<=2, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.7) [RHS<=0]` | #9709, #9869 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #9936 `Ca <- (ID<=3, K<=0.5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #9710 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9711, #9712, #9937 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9920 `Ca <- (ID<=9, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #9715, #9947 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9753 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9720, #9721 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9724 `Ca <- (Al<=0.1, ID<=9, K<=0, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #9731, #9877, #9884, #9897 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9725 `Ca <- (Al<=0.1, ID<=9, K<=0, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0]` | #9861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9878 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9733, #9905 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9952 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #9764 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9956 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #9773 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9783 `Ca <- (Al<=0.2, K<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #9945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9838 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0, Type<=1) [RHS<=0]` | #9839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9846 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #9852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9865 `Ca <- (Ba<=0, ID<=9, K<=0.5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #9875, #9906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9870 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #9872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9924 `Ca <- (ID<=9, K<=0.9, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #9960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9982 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #9985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10006 `Ba <- (RI<=0.9) [RHS<=3]` | #10003, #10005, #10007, #10009 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10247 `Ba <- (ID<=9, Na<=0.9, Si<=0.9) [RHS<=2]` | #10010, #10064, #10066, #10160 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10030 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #10011, #10040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10187 `Ba <- (Mg<=0.9, Si<=0) [RHS<=2]` | #10012, #10080, #10111, #10156, #10218 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10026 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #10013, #10205 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10041 `Ba <- (Al<=0, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10014, #10120 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10069, #10181 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10203 `Ba <- (Al<=0.1, K<=0.7, Na<=0.9) [RHS<=2]` | #10022 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10207 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #10023 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10031, #10063, #10103, #10182 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10033, #10036, #10094, #10211, #10212, #10214 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10090, #10167, #10192, #10193, #10217, #10249 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10091, #10107, #10140 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10119 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0.9) [RHS<=2]` | #10038, #10095, #10124, #10129, #10213 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10100 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #10042, #10082, #10088, #10125, #10171, #10172, #10186 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043, #10044 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10045 `Ba <- (Al<=0.4, K<=0.7, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #10046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10047 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10173 `Ba <- (K<=0.1, Mg<=0.9, Type<=2) [RHS<=2]` | #10048, #10158, #10201 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10049 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #10084, #10190 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10138 `Ba <- (K<=0.9, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #10050, #10101 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051, #10219, #10239 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10113 `Ba <- (Ca<=3, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10067, #10068, #10149, #10220 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10143 `Ba <- (Ca<=4, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10116 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086, #10126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10056 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #10071, #10087 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10057 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #10085, #10133 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10227 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=0.9) [RHS<=2]` | #10058, #10209 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10059, #10244 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10165 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.9) [RHS<=2]` | #10061, #10146, #10147, #10168, #10175, #10177, #10195, #10196, #10197, #10223, #10226, #10248 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10062 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #10104 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10072, #10078, #10142 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10221 `Ba <- (K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10073, #10079, #10236 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10233 `Ba <- (Ca<=2, Na<=0.4, Si<=0.5) [RHS<=2]` | #10075, #10145, #10166 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10185 `Ba <- (Al<=0.5, Ca<=2, Si<=0.9, Type<=3) [RHS<=2]` | #10081, #10083 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10210, #10228 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10097, #10102 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10216 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #10099 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10105 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #10106, #10180, #10184 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10109 `Ba <- (Na<=0, Si<=0.9, Type<=4) [RHS<=2]` | #10231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10110 `Ba <- (Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #10122, #10194, #10208 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10204 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #10117, #10118, #10123, #10170 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10127 `Ba <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #10132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10128 `Ba <- (Al<=0.2, K<=0.9, Na<=0.7, Si<=0.7) [RHS<=2]` | #10130, #10131 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10136 `Ba <- (K<=0.9, Na<=0.9, Si<=0.9, Type<=3) [RHS<=2]` | #10137, #10139, #10189 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10141, #10151 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10144 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.2) [RHS<=2]` | #10157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10222 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #10198, #10225 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10206 `Ba <- (Al<=0.4, K<=0.1, Na<=0.9) [RHS<=2]` | #10199, #10200 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10237 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10251 `Ba <- (Al<=0.7, ID<=9, Na<=0) [RHS<=1]` | #10574, #10679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10253 `Ba <- (Al<=0.1, ID<=3, Na<=0.9) [RHS<=1]` | #10325, #10460, #10520 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10255, #10486, #10496, #10681, #10682 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10256, #10270, #10280, #10518, #10562, #10567, #10607 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292, #10369, #10371 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10264, #10390, #10405, #10413, #10414, #10573, #10671 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10489 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #10266, #10410, #10441, #10448, #10492, #10505, #10510, #10512, #10596, #10637, #10672 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10268 `Ba <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10315, #10367, #10465, #10487, #10500, #10522, #10658 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10271, #10286, #10299, #10320, #10346, #10350, #10352, #10353, #10396, #10397, #10398, #10399, #10402, #10403, #10416, #10417, #10418, #10419, #10420, #10422, #10423, #10424, #10429, #10430, #10431, #10433, #10434, #10497, #10498, #10514, #10515, #10526, #10535, #10536, #10537, #10538, #10539, #10540, #10541, #10542, #10570, #10583, #10584, #10587, #10599, #10600, #10608, #10613, #10643 | condizione ridondante × 43; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #10274 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #10307, #10598 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10275 `Ba <- (Al<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10624 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10276, #10277, #10625 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10528 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10597 `Ba <- (K<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10279, #10309, #10336, #10630, #10632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10294 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #10282, #10473, #10612, #10659 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10391 `Ba <- (Ca<=1, K<=0.4, Mg<=0.9, Si<=0.4) [RHS<=1]` | #10284, #10440 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10330 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10288, #10393, #10444 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10289, #10290, #10372, #10375, #10382, #10450, #10519, #10685, #10687 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #10321 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #10291, #10425, #10447, #10507, #10605, #10688 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10293, #10354, #10503, #10663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10305, #10329, #10334, #10506, #10511, #10618 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10297 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10304, #10306, #10401, #10472, #10509, #10609, #10611 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10508 `Ba <- (Al<=0.9, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #10298, #10328 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10523, #10580, #10621, #10652, #10653 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10689 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10303, #10373, #10686 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10311, #10362, #10462, #10640, #10649, #10680 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10312, #10313, #10453, #10466, #10468, #10475, #10559 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10544 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #10314, #10366, #10457, #10459, #10464 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10317, #10529, #10552 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10646 `Ba <- (Al<=0.9, Ca<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10318, #10620 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10365 `Ba <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=1]` | #10322, #10323, #10361, #10412, #10428, #10474, #10546, #10550, #10655 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10579 `Ba <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=1]` | #10324, #10456, #10563, #10602, #10603, #10656 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10326, #10461, #10683 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10377 `Ba <- (Ca<=0, ID<=9, Si<=0.5) [RHS<=1]` | #10327, #10368, #10378, #10477, #10478, #10479, #10684 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10524 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #10331, #10568 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10332 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #10333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10335 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #10585, #10627, #10648 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10337 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #10571, #10582, #10617, #10678 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10631 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10339 `Ba <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.4) [RHS<=1]` | #10341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10343 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #10340, #10426 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10344 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #10400, #10404, #10427, #10543 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10345, #10442, #10532, #10581, #10616, #10626, #10644 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10668 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #10347, #10348, #10395, #10421, #10669 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10566 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.8) [RHS<=1]` | #10349, #10370, #10534 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10601 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #10351, #10499, #10572, #10586, #10666 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10355, #10356, #10357, #10446, #10623, #10636 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10359, #10360, #10635 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10463 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10363, #10470, #10502 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10501, #10641, #10651 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10633 `Ba <- (Al<=0.8, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10380, #10387 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10493 `Ba <- (ID<=9, K<=0.9, Si<=0.1) [RHS<=1]` | #10376, #10554 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10548 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #10383, #10639 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10384 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #10392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10549 `Ba <- (K<=0, Si<=0, Type<=4) [RHS<=1]` | #10385, #10614, #10676 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394, #10674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10409, #10449 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10451 `Ba <- (Al<=0.1, ID<=9, K<=0.2) [RHS<=1]` | #10411, #10521 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10504 `Ba <- (Al<=0.4, K<=0.9, Na<=0.6, Si<=0.2) [RHS<=1]` | #10432, #10660, #10661 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10667 `Ba <- (Ca<=0, Na<=0.9, Si<=0.1) [RHS<=1]` | #10435, #10610 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10517 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #10436, #10588, #10615 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10513 `Ba <- (Al<=0.1, Ca<=0, Na<=0.9) [RHS<=1]` | #10437, #10592, #10628, #10645 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10657 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10484 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #10454 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10650 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10480 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #10476, #10642, #10654 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10691 `Ba <- (Al<=0, ID<=9, Na<=0.5) [RHS<=0]` | #10748, #10749, #10750, #10854, #10855, #10856, #10864, #10892, #10894, #10896, #10925 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10694, #10695, #10708, #10765, #10767, #10770, #10848, #10859, #10863, #10913, #10928 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10696, #10753, #10755, #10799, #10801, #10903 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10698 `Ba <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0]` | #10889 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10701 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #10714, #10717, #10783, #10791, #10797, #10841, #10867, #10884, #10887 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #10703 `Ba <- (Al<=0, K<=0.3, Si<=0) [RHS<=0]` | #10882 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10704 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #10861 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10705 `Ba <- (ID<=2, K<=0.9, Si<=0) [RHS<=0]` | #10746, #10851 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10706 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #10738, #10822, #10823 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809, #10821 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10817, #10837, #10838 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10712 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #10720, #10762, #10782, #10840 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #10713 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #10716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10715 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #10888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10718 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #10780, #10790 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10719 `Ba <- (Al<=0, K<=0, Na<=0.9, Si<=0.5) [RHS<=0]` | #10741, #10788, #10795, #10820, #10858, #10865, #10875, #10878, #10891, #10932 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10722 `Ba <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=0]` | #10829 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10775 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.5) [RHS<=0]` | #10727 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10728 `Ba <- (Al<=0.2, ID<=9, K<=0.9, Na<=0) [RHS<=0]` | #10905, #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10862 `Ba <- (Al<=0.1, ID<=9, K<=0, Si<=0.5) [RHS<=0]` | #10730, #10787, #10890, #10895, #10933 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10772 `Ba <- (Al<=0, Ca<=1, ID<=3) [RHS<=0]` | #10731, #10732, #10893, #10898, #10899, #10923 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10733 `Ba <- (Al<=0.1, ID<=9, K<=0.7, Na<=0.1) [RHS<=0]` | #10751, #10758, #10803, #10853, #10904 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10739 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Type<=0) [RHS<=0]` | #10924, #10931 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10745 `Ba <- (Al<=0.3, ID<=9, Si<=0) [RHS<=0]` | #10824 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10752 `Ba <- (Al<=0.2, ID<=8, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10768, #10798, #10846 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10914 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #10754, #10757, #10769, #10800, #10802, #10847 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10756 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.8, Si<=0.8) [RHS<=0]` | #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10836 `Ba <- (Al<=0.1, Ca<=1, K<=0, Na<=0.8, Si<=0.3) [RHS<=0]` | #10761, #10819 | sbilanciata × 2 |
| RHS=Ba, soglia 0 | #10915 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #10764, #10766 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10879 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #10774, #10777, #10796, #10871, #10872 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #10842 `Ba <- (Al<=0.1, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #10776, #10816, #10866, #10873, #10930 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10778 `Ba <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8, Si<=0.2) [RHS<=0]` | #10789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10779 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10781 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #10818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10812 `Ba <- (ID<=2, K<=0.9, Na<=0.2, Si<=0.1) [RHS<=0]` | #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10843 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #10845, #10881, #10901, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #10916 `Ba <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10849, #10926 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10877 `Ba <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0]` | #10876, #10883 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10880 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #10900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10934 `Fe <- (Mg<=0.9) [RHS<=1]` | #10936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10941 `Fe <- (Ba<=9) [RHS<=1]` | #10935, #10937, #10938, #10939, #10940, #10943 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #10945, #11038 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11076 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #10946, #10949, #11034 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #11109, #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10953 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #10956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10969 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #10955, #10976, #10984 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10968 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #10957, #10975, #10983, #11061 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11118 `Fe <- (Mg<=0.1, Si<=0.9) [RHS<=0]` | #10958, #11099, #11140 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977, #11135 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10970, #11136 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11097 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #10962, #10966, #10981, #11030, #11042, #11043, #11059, #11068, #11111 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10963, #10987, #11063, #11102 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11150 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #10972, #10997, #11010, #11112, #11121 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #10973 `Fe <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0]` | #11143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #10979, #11015, #11049 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11146 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #10980 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11070 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #10986, #11057, #11073, #11079, #11138 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10988 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #11071 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10989 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #11039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11089 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #10990, #11040 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10991, #11120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11130 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #10993, #11110, #11127, #11128, #11131, #11132, #11165 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #10994, #11004, #11062 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11003 `Fe <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=0]` | #10995, #11002, #11005 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11075 `Fe <- (ID<=9, K<=0.1) [RHS<=0]` | #10996, #11045, #11064, #11065, #11066, #11129, #11141, #11142 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #10999, #11009, #11011, #11016, #11044, #11114, #11134, #11137, #11139, #11144 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #11000 `Fe <- (Al<=0.7, Ca<=1, Na<=0, Si<=0.9) [RHS<=0]` | #11001, #11013, #11029, #11106 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11007 `Fe <- (Al<=0.2, Mg<=0.9, Type<=1) [RHS<=0]` | #11041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086, #11092 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #11012, #11122 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091, #11093, #11164 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11018 `Fe <- (Al<=0.3, ID<=9, Mg<=0.9) [RHS<=0]` | #11020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11084 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #11019, #11051 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #11037, #11117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #11103 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11067 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11035 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #11069, #11090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #11036 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #11108 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11083 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #11046, #11082 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11155 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #11047 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11157 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #11048 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060, #11133, #11149 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11123, #11124, #11125, #11126 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11098 `Fe <- (Al<=0, Mg<=0.9) [RHS<=0]` | #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11104 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Na<=0.9) [RHS<=0]` | #11115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11116 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #11176 `Type <- (Ba<=9) [RHS<=6]` | #11169, #11171, #11173, #11174, #11175 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #11178 `Type <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=5]` | #11187, #11189 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #11180 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 4 | #11203 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #11205, #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #11245 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #11274, #11282 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11294, #11326, #11387, #11401 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11388 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #11295, #11302, #11398, #11408 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11315 `Type <- (ID<=3, K<=0.9, Na<=0.8) [RHS<=1]` | #11296, #11327, #11389, #11407 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11297 `Type <- (Al<=0.9, ID<=3, Na<=0.9) [RHS<=1]` | #11307, #11369 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11375 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11303, #11376 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11314, #11325, #11348, #11386 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11396 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11357 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #11310, #11331 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11320 `Type <- (ID<=2, Si<=0.9) [RHS<=1]` | #11311, #11324, #11385 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11344, #11346, #11362, #11370, #11383, #11392, #11394, #11404 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11321 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #11339, #11399 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11377 `Type <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.5) [RHS<=1]` | #11330, #11354 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11393 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11337, #11345 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11405 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #11338 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11340 `Type <- (Ba<=1, ID<=9, Mg<=0.9) [RHS<=1]` | #11381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11342 `Type <- (Ca<=2, ID<=1) [RHS<=1]` | #11358, #11366 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11368 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #11351, #11360 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11353, #11382, #11410 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11372 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #11397 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11384, #11400 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11535, #11553, #11558, #11633, #11639 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11414 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #11450 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11429, #11437, #11454, #11528, #11554, #11635, #11641 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Type, soglia 0 | #11555 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #11417, #11636, #11642, #11644 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #11419 `Type <- (Al<=0.9, ID<=2, Na<=0.2) [RHS<=0]` | #11538, #11557, #11563, #11638 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11451 `Type <- (ID<=6, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0]` | #11423, #11427, #11435, #11452, #11479, #11510, #11605, #11624 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #11426 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11434, #11525, #11527 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11512 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #11428, #11436, #11442, #11453, #11457, #11549, #11627 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #11537 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #11443, #11476 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11447, #11490, #11508, #11566, #11621, #11623 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11613 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #11449, #11509, #11622, #11626 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #11559 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #11477, #11574 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11567 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #11507, #11607, #11617 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11562 `Type <- (Ba<=1, ID<=1, Na<=0.7) [RHS<=0]` | #11521, #11524, #11526 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11522 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11536 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #11551, #11634 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11550 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #11591 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11643 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #11569, #11576, #11631 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10001 | `Ba <- (Al<=0.9) [RHS<=3]` | 1935 |
| 10009 | `Ba <- (Type<=9) [RHS<=3]` | 2548 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 78.25%; il minimo è 78.25%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 6774 regole riduce il termine quadratico di circa **3.0 volte** ((11648/6774)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4014 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_3/soglia_9/rfd_potate_glass_86_3_soglia_9.csv`
