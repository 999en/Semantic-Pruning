# Potatura semantica delle RFD — glass_22_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_22_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 11351 |
| RFD rimosse | 7396 |
| Riduzione | 39.5% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 11351 |
| Cluster con più di una RFD | 1769 |
| Cluster da una sola RFD | 9582 |
| RFD con donor set vuoto (non fuse) | 8553 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.73x |

## Lettura del risultato

La riduzione è 39.5% (7396 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1769 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 10 regole; rappresentante scelta: #11777 `Ca <- (Ba<=1, K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11763 | `Ca <- (Ba<=1, K<=0.8, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | 5 | 241 | 0.5428 | 0.0476 | sbilanciata (somma distanze 0.5428 contro 0.4772) |
| 11777 | `Ca <- (Ba<=1, K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=3]` | 5 | 252 | 0.4772 | 0.0000 | **rappresentante** |
| 11852 | `Ca <- (Al<=0.9, Ba<=1, K<=0.8, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=3]` | 6 | 248 | 0.4718 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #11852 ha 6 attributi LHS contro 5 di #11777, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 46 regole; rappresentante scelta: #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8995 | `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | 4 | 9 | 5.4818 | 0.1000 | sbilanciata (somma distanze 5.4818 contro 2.0909) |
| 8998 | `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | 4 | 10 | 2.0909 | 0.0000 | **rappresentante** |
| 9000 | `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.2) [RHS<=0.6]` | 4 | 10 | 2.0909 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 9582 | `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | 4 | 10 | 3.5909 | 0.1000 | sbilanciata (somma distanze 3.5909 contro 2.0909) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #8998 ha la somma di distanze minima (2.0909). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #8995 (5.4818). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #28, #61, #62, #210, #214 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #206, #260, #281 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #34, #46, #129, #130, #234, #235, #277 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #64, #116, #134, #246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #38 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #41, #47, #55, #113, #117, #122, #128, #245, #278 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #56, #244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #58, #66 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #220 `Na <- (Al<=0.1, ID<=3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #63, #79, #80, #208, #261, #293 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #200 `Na <- (Ca<=2, ID<=2, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #126, #209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #141, #282 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #194, #196, #272, #275 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #259, #280 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #342 `Na <- (ID<=5, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #294, #297, #346 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #305 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #295, #299, #340, #343, #344, #354, #355, #356, #373, #376, #377, #379, #381, #399 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #296, #345, #378 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #302 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #327, #328, #329, #337, #365, #366, #370, #394, #397, #398 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #367 `Na <- (Al<=0.3, Ca<=3, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #368, #403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #371, #404, #405 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #430, #435, #447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #494, #496, #497 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.2 | #733 `Mg <- (Al<=0.9, Ca<=0, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.2]` | #706, #735, #739, #752, #779, #792, #799, #805 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #707, #753, #786 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #712 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.2]` | #755, #756, #757, #758, #759, #788, #793, #794, #797, #798 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #714, #715, #729, #731, #742, #795, #800, #801 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #717 `Mg <- (Ca<=1, K<=0, Na<=0.3, Si<=0) [RHS<=1.2]` | #719, #720, #721, #722, #736, #737, #740, #743, #762, #763, #770, #771, #782, #806, #808 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #748 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #754, #804 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #766, #767, #768, #769, #773, #778, #783 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #781 `Mg <- (Al<=0, Ba<=0, Ca<=1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.2]` | #785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #811 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, Na<=0.4, Si<=0.5, Type<=0) [RHS<=1.1]` | #813, #814, #872 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #824 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #836, #837, #839, #851, #869, #873, #879, #881, #883 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.1 | #831 `Mg <- (Al<=0.3, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867, #918 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #870 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Type<=4) [RHS<=1.1]` | #878 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #920, #921, #1000, #1009, #1033, #1096 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #1103 `Mg <- (Ca<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #924, #925, #989, #990, #1062 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #965 `Mg <- (Al<=0, Ca<=2, K<=0.4, Na<=0.6, Si<=0.1) [RHS<=1]` | #927, #969, #974, #985, #1073, #1101, #1102, #1115 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1030 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #929, #945 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #930 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #936, #938, #967, #977, #981, #1010, #1011, #1017, #1021, #1026, #1027, #1028, #1045, #1046, #1048, #1051, #1055, #1056, #1060, #1079 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #963, #987, #992, #1053 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #1014 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1015, #1064, #1112 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1078 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=1]` | #1025, #1080 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1034 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2) [RHS<=1]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1289 `Mg <- (Al<=0, Ba<=0, Ca<=2, Si<=0.2, Type<=0) [RHS<=0.9]` | #1125, #1160, #1166, #1375, #1383 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1151 `Mg <- (Al<=0, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1132, #1232 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1279 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1134, #1344, #1345, #1347, #1376, #1379, #1382 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #1356 `Mg <- (Al<=0.3, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.9]` | #1141, #1142, #1143, #1144, #1159, #1250, #1412 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1248 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #1145, #1251 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1350 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #1146, #1163, #1249, #1260, #1262, #1371, #1425 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1177, #1192, #1203, #1221, #1222, #1334, #1335, #1336, #1438, #1440, #1441 | condizione ridondante × 11 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1189 `Mg <- (Al<=0, Ca<=1, ID<=12, K<=0.3, Na<=1.2) [RHS<=0.9]` | #1190, #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1193 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1205 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1420 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1215, #1311, #1403 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1321 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1216, #1313 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1217 `Mg <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1319, #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1218 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #1219, #1316 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1220, #1312, #1317, #1339 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1223 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1300, #1315 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1237 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270, #1271, #1314 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301, #1437 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1465 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1484, #1495 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1508 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1474 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1518, #1566, #1575, #1590, #1596, #1632, #1649, #1650, #1654, #1655, #1656, #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1696, #1703 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1740, #1755, #1769, #1771, #1772, #1779, #1781, #1782, #1790 | condizione ridondante × 9 |
| RHS=Mg, soglia 0.7 | #1747 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.1) [RHS<=0.7]` | #1798 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1785 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1830, #1888 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894, #2041, #2043, #2052 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #1900 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #1903, #1905, #1915, #1950 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1947, #2055 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2108 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2100, #2109, #2125, #2126 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2213 `Mg <- (Al<=0.1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #2170, #2189, #2202, #2203 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #2214 `Mg <- (Al<=0.3, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2231 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2294 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #2277, #2278, #2279, #2315, #2316 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #2355 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #2330 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #2381 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #2383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2418 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #2410, #2411, #2414, #2425, #2429, #2443, #2458, #2460, #2461, #2463, #2488, #2492, #2494, #2511 | condizione ridondante × 14 |
| RHS=Al, soglia 1.2 | #2522 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.3, Type<=3) [RHS<=1.2]` | #2413 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2419 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #2453 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487, #2499, #2509 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2502 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2470 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #2422, #2504 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2464, #2469, #2503, #2514 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2515 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2427, #2471, #2473 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2428 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2430, #2462, #2490 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444, #2445, #2457, #2459, #2489 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493, #2496, #2527 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2468 `Al <- (K<=1.2, Na<=0.1, Type<=0) [RHS<=1.2]` | #2437, #2480, #2533 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2448 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #2447, #2531 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2485 `Al <- (Ca<=1, Na<=0.5, Si<=0.1, Type<=3) [RHS<=1.2]` | #2451, #2455, #2518, #2524 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2452 `Al <- (Ca<=1, K<=0.4, Na<=0.4, Si<=0) [RHS<=1.2]` | #2474, #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2512 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #2508, #2510 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2572, #2648, #2665, #2682, #2695 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546, #2733 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2536, #2582, #2621, #2698 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2537, #2541, #2545, #2547, #2549, #2551, #2569, #2575, #2583, #2593, #2594, #2595, #2600, #2601, #2603, #2615, #2622, #2623, #2660, #2701, #2702, #2713, #2718 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2538 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #2544, #2552 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2548, #2550, #2570, #2571, #2617, #2618, #2677, #2678, #2679 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2654, #2667, #2724 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2669 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=1) [RHS<=1.1]` | #2556, #2580, #2632, #2690, #2699 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2628, #2673, #2703, #2710 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2559 `Al <- (ID<=7, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2726 `Al <- (ID<=9, Na<=0.2, Si<=1.2) [RHS<=1.1]` | #2561 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2657 `Al <- (Ca<=1, ID<=12, K<=0.4, Si<=0.6) [RHS<=1.1]` | #2562, #2607, #2653, #2655, #2670, #2671, #2719 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2627, #2663, #2666, #2694, #2696 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2631 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #2565, #2668 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2650, #2709, #2727 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2728 `Al <- (ID<=7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2567, #2704 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2651 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #2568, #2692, #2700 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2659 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2661, #2737 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2576 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #2611, #2735 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2612, #2640, #2681, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2578 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #2613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581, #2697, #2730 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2721 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #2589, #2597 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2592, #2596, #2720 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2604, #2684 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2608 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2616, #2630, #2645 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2629 `Al <- (Ba<=0, ID<=12, K<=1.2, Mg<=0, Na<=0.3) [RHS<=1.1]` | #2644, #2706 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2646, #2683 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2968 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #2739, #2952, #2958, #2985, #3009 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2740 `Al <- (Ba<=1, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2741, #2759, #2794, #2838, #2894, #2967, #2984, #2986 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3018 `Al <- (ID<=10, Na<=0.2, Si<=0.4) [RHS<=1]` | #2743, #2753 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2836, #2859, #2867, #2882, #2925, #2939, #2997, #3008 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2745, #2797, #2884, #2890, #2891, #2938, #3005 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2805, #2845, #2852, #2857, #2858, #2922, #2947 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2748, #2752, #2803, #2846, #2901, #2956, #2981 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2750, #2751, #2771, #2781, #2824, #2826, #2862, #2863, #2869, #2872, #2929, #2930, #2983, #2999 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2800, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755, #2885, #2937 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2916 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2757, #2917, #2936, #2970, #3022 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2779, #2784, #2911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2777, #2785, #2877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2821, #2888 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2774 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2873, #2975, #2990 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2776 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.2, Type<=3) [RHS<=1]` | #2974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2780, #2786, #2813, #2820, #2828 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2811 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #2783 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2866, #2949 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2791 `Al <- (Ca<=1, ID<=12, K<=0, Si<=0.6) [RHS<=1]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2792 `Al <- (Ca<=2, ID<=7, K<=0, Si<=0.6) [RHS<=1]` | #2823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2959 `Al <- (ID<=7, K<=1.2, Na<=0.8, Si<=0.3) [RHS<=1]` | #2793, #2831, #2833, #2840, #2853, #2893, #2963, #3000, #3010 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2822 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #2795, #2796, #2844, #2855, #2897, #2919, #2950, #2972, #3002, #3003 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2799 `Al <- (Ca<=1, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #2807, #2851, #2865, #2948 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2837, #2868, #2927, #2941, #3006 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2998 `Al <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=1]` | #2809, #2810, #2830, #2848, #2902, #2910, #2933, #2957 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #2832 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #2839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2965 `Al <- (ID<=7, K<=0.7, Na<=0.3, Si<=1) [RHS<=1]` | #2835, #2892, #2942 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2978 `Al <- (Ba<=0, Ca<=1, Na<=0, Si<=1.2) [RHS<=1]` | #2849, #2850, #2903, #3017 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2860, #2861, #2913, #2960, #3001 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2954, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2898 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #2895, #2896, #2920 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2912 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=3) [RHS<=1]` | #2931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2926, #2940 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3023 `Al <- (Ca<=2, ID<=4, Na<=0.3) [RHS<=1]` | #2945, #3004 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2961 `Al <- (ID<=6, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=1]` | #2964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2962 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #3007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2971 `Al <- (Ca<=1, ID<=12, Si<=0.1, Type<=1) [RHS<=1]` | #2969, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3250 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #3027, #3063, #3164, #3186, #3251, #3395 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3040, #3064, #3166, #3172, #3188, #3200, #3244, #3253, #3396 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3066 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3029, #3171, #3272, #3306, #3379, #3380, #3403 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3035 `Al <- (ID<=12, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3032, #3034, #3113, #3178, #3181, #3182, #3190, #3204, #3335, #3371 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3033 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #3189, #3334 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3039, #3193, #3233, #3237, #3243, #3338 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3041 `Al <- (Ca<=2, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.9]` | #3232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3346 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #3042, #3051, #3053, #3074, #3085, #3105, #3108, #3211, #3279, #3342, #3351, #3411, #3445 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3414, #3416 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3264 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #3045, #3046, #3061, #3112, #3196, #3197, #3276, #3277, #3302, #3304, #3315, #3317 | condizione ridondante × 6; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3058, #3114, #3311, #3312, #3314 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3060, #3115, #3121, #3122, #3275, #3278, #3307 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3075, #3086, #3109, #3207, #3283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3126, #3344, #3347, #3408, #3421 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055, #3226, #3240 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3059, #3142, #3202, #3203, #3274 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316, #3372 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3123, #3159, #3305, #3378 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238, #3260, #3308, #3331, #3447 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3070 `Al <- (ID<=7, K<=0, Mg<=0.3, Si<=0.6) [RHS<=0.9]` | #3104, #3107, #3111, #3120, #3148, #3151, #3155, #3169, #3180, #3187, #3228, #3252, #3261, #3269, #3273, #3299, #3303 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3073 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3097, #3388 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3081 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #3090, #3439 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3083 `Al <- (Ca<=1, K<=0.2, Na<=0.4, Si<=0) [RHS<=0.9]` | #3089, #3119, #3156, #3209, #3368 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3091, #3092, #3093, #3094, #3096, #3098, #3099, #3134, #3135, #3136, #3137, #3138, #3139, #3140, #3150, #3219, #3229, #3288, #3319, #3323, #3324, #3381, #3382, #3386, #3387, #3415 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3102 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #3383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3281 `Al <- (K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.9]` | #3110 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3125, #3161, #3216, #3220, #3286, #3320, #3350, #3369, #3370, #3393, #3428 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3124, #3157, #3221, #3282, #3438 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3442 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3131 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3175, #3270, #3358, #3360, #3418 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3212, #3295 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3426 `Al <- (ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3143, #3213, #3293 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3214 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3165 `Al <- (ID<=7, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3167 `Al <- (ID<=6, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3170, #3290 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3173, #3194, #3195, #3267, #3268 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3176 `Al <- (ID<=7, K<=0.7, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=0.9]` | #3333, #3336, #3340 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3227 `Al <- (Ca<=1, ID<=6, K<=0.7, Na<=0.2) [RHS<=0.9]` | #3179, #3185, #3235, #3263, #3339, #3446, #3448 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3242 `Al <- (ID<=9, K<=0.7, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3183, #3191, #3265, #3337 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3198 `Al <- (Ba<=0, ID<=8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3345 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3230, #3348, #3422, #3443, #3444 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3404, #3420 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3239, #3241, #3332 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3356 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3357, #3359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3535 `Al <- (Ba<=0, K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.8]` | #3450, #3570, #3576, #3587, #3646, #3675 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3451, #3453, #3558, #3572, #3588, #3589 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3452, #3460, #3462, #3463, #3473, #3477, #3482, #3511, #3527, #3537, #3543, #3544, #3580, #3590, #3602, #3603, #3605, #3619, #3622, #3660, #3712, #3713, #3719, #3729 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3493, #3599, #3711, #3726 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3615 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3467, #3470, #3503, #3628, #3663, #3733 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3502, #3504, #3538, #3541, #3598, #3607, #3617, #3665, #3669, #3732, #3735, #3739, #3747 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3476, #3478, #3524, #3563, #3618, #3627, #3658, #3659, #3664, #3684, #3687, #3699, #3700, #3701, #3710, #3720, #3721, #3722, #3734 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3498, #3499, #3501, #3512, #3528, #3696, #3731 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3661 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3485, #3705, #3725 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3491, #3496, #3497, #3509, #3514, #3515, #3516, #3525, #3530, #3531, #3532, #3533, #3562, #3591, #3594, #3595, #3596, #3672, #3706, #3707, #3709, #3728 | condizione ridondante × 15; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3490 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #3488, #3489, #3510, #3513, #3526, #3560, #3592, #3593 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3500 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3704, #3723, #3730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3507 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #3517, #3520, #3566, #3569, #3746 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3518 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #3636, #3754 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3667 `Al <- (ID<=12, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3542 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3550 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3750, #3753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3629 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3564, #3630, #3637, #3656, #3662, #3666, #3736, #3737 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3641 `Al <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.5, Si<=0) [RHS<=0.8]` | #3635 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3642 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3724 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.8]` | #3727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3766, #3772, #3774, #3777, #3780, #3803, #3806, #3843, #3855, #3874, #3880, #3899, #3901, #3926, #3939, #3950, #3955, #3959, #3960, #4001, #4014, #4035, #4059 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #3763, #3764, #3810, #3811, #3815, #3822, #3834, #3841, #3847, #3852, #3853, #3871, #3872, #3873, #3896, #3910, #3915, #3920, #3928, #3930, #3958, #3979, #4000, #4020, #4021, #4022, #4030, #4045, #4076, #4081, #4082, #4083, #4084, #4092, #4094 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3771, #3813, #3832, #3869, #3870, #3881, #3882, #3895, #3907, #3908, #3941, #3957, #3964, #3988, #3992, #4034, #4037, #4038, #4060, #4071, #4075, #4077, #4080, #4085, #4099 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3785, #3946, #3947, #3951, #3986, #4007 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3792, #3864, #3865 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3793, #3809, #3821, #3856, #3857, #3866, #3894, #3903, #3904, #3918, #3925, #3972, #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3808 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #3795, #3807, #3820, #3859, #3860, #3861 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3805, #3971, #4012, #4058 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4053 `Al <- (ID<=1, K<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3814 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3893, #3923, #3989, #3993, #4036, #4050, #4078 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3919, #3969, #3980, #4043, #4074, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3833, #3995, #4040, #4044, #4048, #4088, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4041 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #3842, #3844, #3883, #3884, #3938, #3952, #3996, #4003 | condizione ridondante × 8 |
| RHS=Al, soglia 0.7 | #3845 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.7]` | #3998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3891 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #3862 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3916, #3921, #3924 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3878 `Al <- (ID<=8, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4056 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3886, #3887, #3905, #3975 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3890, #3970 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4019 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #3911, #4004, #4029 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3913 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #3991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4031 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3990 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3994, #4042 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3997, #4089 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4015 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #4057 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4101, #4109, #4117, #4189 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4115 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #4102, #4128, #4134, #4172, #4179, #4185, #4193, #4195, #4196, #4201, #4230, #4231, #4235, #4245, #4246, #4264, #4290, #4295, #4308, #4311, #4312, #4313, #4323, #4334, #4336, #4345, #4346, #4354, #4358, #4359, #4365, #4390, #4407, #4419, #4422, #4430, #4431, #4433, #4442, #4457, #4459 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #4216 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4104, #4225 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4125, #4130, #4143, #4157, #4158, #4167, #4186, #4237, #4266, #4297, #4366, #4396, #4428, #4440, #4470 | condizione ridondante × 15 |
| RHS=Al, soglia 0.6 | #4260 `Al <- (ID<=2, K<=1.2, Na<=0) [RHS<=0.6]` | #4127, #4129, #4137, #4145, #4154, #4156, #4159, #4171, #4222, #4248, #4252, #4254, #4255, #4261, #4265, #4275, #4286, #4293, #4325, #4356, #4374, #4388, #4389, #4398, #4409, #4434, #4435, #4444, #4445, #4450, #4453, #4456, #4464, #4472 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4169, #4190, #4197, #4317, #4322, #4355, #4399, #4427, #4452, #4469, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4138, #4139, #4198, #4199, #4202, #4213, #4244, #4247, #4289, #4291, #4306, #4363, #4381, #4405, #4406, #4426, #4429 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413, #4417, #4418 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408, #4436 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4180 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4181, #4310, #4315, #4339, #4458 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4304 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4183, #4184, #4187, #4335, #4337, #4343 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4194, #4296, #4446, #4447 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4232, #4238, #4362, #4370, #4410, #4420 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4233 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4239, #4267, #4268 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4234, #4240, #4437 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4344, #4367, #4425, #4439, #4441, #4448 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4352 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4303, #4460 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4305 `Al <- (Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4307 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #4309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4593 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #4481, #4608 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4575 `Al <- (Ba<=0, ID<=12, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4485, #4690 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4505 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #4506, #4511, #4513, #4515, #4516, #4525, #4529, #4553, #4558, #4560, #4578, #4581, #4614, #4618, #4636, #4638, #4639, #4659, #4674, #4679, #4681, #4687, #4704, #4706, #4717, #4732, #4735, #4737, #4746, #4757, #4764, #4765, #4766, #4770, #4788 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Al, soglia 0.5 | #4620 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #4509, #4541, #4564, #4572, #4573, #4619, #4646, #4661, #4666, #4683, #4685, #4701, #4703, #4718, #4752, #4758, #4787 | condizione ridondante × 17 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4531, #4610, #4613, #4650, #4670, #4693, #4702, #4705, #4708, #4729, #4731, #4733, #4741, #4742, #4754, #4760, #4762, #4789 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4665, #4680, #4684, #4786 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4799, #4885, #4905, #4906, #4929, #4930, #4933, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4806 `Al <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0, Si<=0.1) [RHS<=0.4]` | #4809, #4814, #4848, #4853, #4890, #4913, #4919, #4936, #4938, #4942 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4818 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #4821, #4850, #4851, #4854, #4881, #4888, #4892, #4894, #4945, #4946, #4959 | condizione ridondante × 11 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4967 `Al <- (Ca<=2, ID<=5, Na<=0, Si<=0.1) [RHS<=0.3]` | #4970, #4972, #4977, #4981, #4992, #5002, #5007, #5010, #5014, #5023, #5025, #5035, #5038 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #4976 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5004, #5015 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #5057 `Al <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #5073, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.1 | #5111 `Al <- (Ca<=2, ID<=1, Na<=0, Si<=0.1) [RHS<=0.1]` | #5116, #5117 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227, #5405, #5407 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5335 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5131, #5137, #5144, #5148, #5152, #5233, #5237, #5248, #5296, #5302, #5303, #5340, #5341, #5342, #5343, #5359, #5363, #5366, #5368, #5392, #5449, #5507 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5201, #5304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5154 `Si <- (Al<=0.3, Ca<=1, ID<=10, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5324, #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5402, #5470, #5531, #5532, #5533 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #5189 `Si <- (Al<=0.6, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5157, #5380 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160, #5257, #5425, #5426 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5336 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5163, #5499 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5174, #5371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5228 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5266, #5270, #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5401 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.4, Type<=1) [RHS<=1.2]` | #5220, #5414, #5479 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5398 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5239, #5438, #5440 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5385, #5411, #5520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5247 `Si <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5412 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5519 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5355 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5271 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5283, #5339, #5348, #5416, #5419 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5471, #5474 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5294 `Si <- (Al<=0.7, Mg<=0.2, Na<=0) [RHS<=1.2]` | #5356, #5384 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5349 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5307 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5393 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5317, #5318, #5445, #5446, #5461, #5463, #5487, #5488 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361, #5518 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5552 `Si <- (Al<=0.3, Ca<=1, Mg<=1.2, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5753, #5761, #5762 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5565 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #5587, #5603, #5605, #5609, #5705, #5782 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5601 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5599, #5742 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5819 `Si <- (Al<=0.1, Ca<=4, ID<=1, Mg<=0.3) [RHS<=1.1]` | #5624, #5627, #5808 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5626, #5842 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5634, #5638, #5696 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5643, #5644, #5703, #5749, #5818, #5851 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #5657 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.7, Na<=0.2) [RHS<=1.1]` | #5658, #5764, #5795 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5659, #5758 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5802 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5722, #5725 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5714 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #5759 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5847 `Si <- (Al<=0.6, K<=0.3, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5715, #5716 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5717 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5803 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5718 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5723 `Si <- (Al<=0.6, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.1]` | #5724, #5757 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5731 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.2) [RHS<=1.1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5799 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5815 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5860 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #6135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5867, #6130, #6146 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5904, #5917, #5933, #6014, #6022, #6159 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5897, #5900, #5901, #5914, #5922, #6118, #6122, #6279 | condizione ridondante × 8 |
| RHS=Si, soglia 1 | #5898 `Si <- (Ca<=1, ID<=6, Mg<=0.8, Na<=0.2) [RHS<=1]` | #6085 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120, #6254 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6086, #6238 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5929 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #6255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5945, #6052, #6123, #6253, #6267 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #5954, #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #5950, #5952, #5953, #6108, #6189, #6212, #6280 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5955 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6081 `Si <- (K<=0.1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6129 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6082 `Si <- (K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6137 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #6134, #6140 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6236 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6294 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #6313, #6375, #6410, #6469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6309, #6311, #6325, #6385, #6386, #6393, #6420 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6506 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #6303, #6312, #6374, #6415, #6417, #6426, #6474, #6563 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #6459 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=0.9]` | #6337, #6356 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6368 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6456, #6468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6416 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6574 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #6600, #6659, #6672, #6700, #6719, #6783, #6786, #6831, #6842 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6595, #6626, #6692, #6694, #6721, #6836, #6882 | condizione ridondante × 8 |
| RHS=Si, soglia 0.8 | #6576 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6669 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6707 `Si <- (Al<=0.1, ID<=8, K<=0.4, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #6623, #6800 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6627, #6628, #6629, #6634, #6667, #6708, #6718, #6770, #6788, #6796, #6797, #6839, #6840, #6879 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6668 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6742 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6699, #6745, #6790, #6868, #6872, #6874, #6877 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6727 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6798 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6927 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #6899, #6900, #6903, #6907, #6939 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #7019 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #7000, #7027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7101 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.1) [RHS<=0.5]` | #7116, #7118, #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7303 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7251, #7256, #7265, #7270, #7276, #7277, #7279 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7261, #7273, #7274, #7286, #7288, #7299, #7300 | condizione ridondante × 7 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7267, #7268, #7269, #7302 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7343, #7367 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7352 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306, #7355, #7381, #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7314, #7334, #7336, #7340, #7404, #7425, #7429 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #7380 `K <- (Ba<=0, Mg<=1.2, Si<=0.1) [RHS<=1.1]` | #7311, #7332, #7347, #7387, #7393, #7416, #7421 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7417 `K <- (Ca<=1, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392, #7413 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7313, #7322, #7323, #7324, #7325, #7342, #7366, #7369, #7370, #7376, #7384, #7389 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7320, #7321, #7326, #7345, #7378, #7390, #7391, #7414 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7328, #7333, #7335, #7344, #7364, #7365, #7377, #7379, #7385, #7409, #7415 | condizione ridondante × 11 |
| RHS=K, soglia 1.1 | #7329 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7330, #7420 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7394 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=5) [RHS<=1.1]` | #7348, #7349, #7350, #7398, #7399, #7400 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #7368 `K <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #7351 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395, #7396, #7405 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7406 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7411 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7361 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.2) [RHS<=1.1]` | #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7363, #7372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7402 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #7403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7433, #7434, #7438, #7448, #7471, #7472, #7473, #7474, #7475, #7476, #7498, #7499, #7500, #7501, #7502, #7510, #7514, #7515, #7516, #7517, #7548, #7565, #7566, #7567, #7568, #7577, #7578, #7582, #7583, #7584, #7594 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7454 `K <- (Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2, Type<=2) [RHS<=1]` | #7435, #7488, #7489, #7490, #7520, #7529, #7530, #7532, #7535, #7546, #7550, #7551, #7552, #7553, #7554, #7569 | condizione ridondante × 8; sbilanciata × 8 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7462, #7463, #7528, #7560, #7585, #7587 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7437, #7440, #7443, #7444, #7446, #7464, #7470, #7477, #7482, #7483, #7484, #7494, #7513, #7521, #7523, #7524, #7537, #7540, #7541, #7542, #7561, #7563, #7575 | condizione ridondante × 22; sbilanciata × 1 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7439, #7456, #7466, #7527, #7536, #7556 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7465, #7491 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7453, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7526, #7558, #7559, #7573, #7574, #7581, #7592 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #7579 `K <- (Ba<=1, Ca<=1, Si<=0.5) [RHS<=1]` | #7452, #7479, #7480, #7580, #7588, #7591 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7455, #7461, #7486, #7487, #7507, #7509, #7531, #7534, #7555, #7557 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7496, #7538, #7539, #7545 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460, #7544 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7576 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7503, #7518 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7533 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7564 `K <- (Al<=0.3, Ca<=1, Si<=1.2, Type<=4) [RHS<=1]` | #7522, #7571, #7572 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7596, #7630, #7634, #7635, #7643, #7645, #7646, #7648, #7652, #7653, #7668, #7672, #7680, #7696, #7726, #7742 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7597, #7628, #7644, #7671, #7673, #7678, #7682, #7697, #7698, #7699, #7701, #7702 | condizione ridondante × 12 |
| RHS=K, soglia 0.9 | #7642 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #7598, #7639, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7600, #7611, #7619, #7620, #7625, #7626, #7627, #7663, #7664, #7676, #7690, #7691, #7709, #7710, #7720, #7747, #7750, #7751 | condizione ridondante × 18 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7602, #7607, #7608, #7609, #7610, #7612, #7614, #7615, #7617, #7624, #7636, #7637, #7638, #7654, #7655, #7686, #7687, #7688, #7713, #7714, #7715, #7716, #7717, #7736, #7737, #7739, #7740, #7743, #7744, #7755, #7756 | condizione ridondante × 30; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7712 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #7613, #7657, #7711, #7718, #7721, #7723, #7727, #7732, #7738 | sbilanciata × 7; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7616 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7618, #7661, #7662, #7685, #7700, #7706, #7734, #7735, #7754 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7622, #7623, #7692, #7746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7741 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7632, #7640, #7669 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7633 `K <- (Al<=0.5, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.9]` | #7641 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7656, #7670, #7681, #7719, #7729, #7731 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7683, #7703, #7704, #7705 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7722 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7724 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #7903, #8059, #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #8142 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #7760, #7761, #7762, #7784, #7787, #7800, #7829, #7888, #7893, #7935, #7957, #7958, #7969, #7971, #7996 | condizione ridondante × 15 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #7764, #7859, #8110 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8123 `K <- (Ba<=2, Ca<=1, Si<=0.3) [RHS<=0.8]` | #7765, #7943, #7947, #7951, #7980, #8078, #8085, #8103, #8124 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7766, #7791, #7794, #7795, #7798, #7880, #7891, #7894, #7934, #7966, #7970, #8000, #8003, #8005, #8011, #8080, #8109 | condizione ridondante × 17 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7768, #7789, #7869, #7870, #7871, #7873, #7874, #7890, #8004, #8026, #8027, #8033, #8090 | condizione ridondante × 12; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7931 `K <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=0.8]` | #7769, #7771, #7790, #7830, #7889, #7900, #7972 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7786, #7974 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7879 `K <- (Ca<=1, ID<=7, Si<=1.2) [RHS<=0.8]` | #7772, #7812, #7840, #7843, #7850, #7912, #7915, #7918, #7985, #8045, #8055, #8065, #8066, #8091, #8114, #8128, #8131, #8157 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7773 `K <- (Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7779, #7781, #7811, #7844, #7845, #7987, #7988, #7989, #7990, #8044, #8115, #8116, #8118, #8134 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.8 | #7878 `K <- (Ca<=1, ID<=12, Si<=0.5) [RHS<=0.8]` | #7774, #7780, #7837, #7838, #7839, #7841, #7842, #7847, #7849, #7852, #7853, #7861, #7862, #7865, #7904, #7913, #7914, #7919, #7920, #7928, #7929, #7937, #7939, #7944, #7986, #7991, #8043, #8046, #8049, #8050, #8051, #8060, #8061, #8062, #8063, #8092, #8093, #8095, #8096, #8097, #8098, #8119, #8133, #8155, #8158 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #8075 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #7776, #7820, #7821, #7825, #7827, #7835, #7992, #7995, #8023, #8024, #8135 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7876 `K <- (Ca<=0, ID<=12, Si<=1) [RHS<=0.8]` | #7778, #7877, #7927, #7940, #7941, #8054, #8057, #8064, #8112, #8117, #8127, #8130, #8132, #8154 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.8 | #7782 `K <- (Al<=1.1, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.8]` | #7836, #7906, #7908, #8028, #8039 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7785, #7792, #7955, #8083, #8100 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #7788, #7998, #8074, #8111 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7799, #7807, #7810, #7828, #7885, #7964, #7965, #7967, #7968, #7975, #7978, #7979, #7994, #8001, #8002, #8016, #8017, #8021, #8040, #8067, #8104, #8105, #8121, #8143, #8144 | condizione ridondante × 25 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #7863, #7864, #7922, #7923, #8094, #8149, #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #7802, #8037, #8113, #8129, #8150 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916, #7982 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7856, #7860, #7905, #7973, #8035, #8146, #8147 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7808, #7826, #7886, #7898, #7949, #7963, #7993, #8008, #8015, #8069, #8070, #8106, #8122, #8145 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7809, #7854, #7882, #7887, #7895, #7950, #7961, #7976, #8007, #8009, #8014, #8120 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #8101 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7832, #7833, #7875, #8025 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7902, #7910, #7911 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7881, #7945, #7960, #7984, #7999, #8013, #8072, #8073 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884, #7897, #7899, #7962, #7977, #8068, #8071 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7892 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Type<=4) [RHS<=0.8]` | #7959, #8006 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #8010 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #7896, #8012 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7909, #8081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924, #7925, #8047, #8048, #8125 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #8126 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8102 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #7946, #7953, #8077, #8084 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8076, #8107, #8108, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8031 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2, Type<=0) [RHS<=0.8]` | #8034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8174 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8339, #8366, #8515, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8177, #8222, #8345, #8346, #8452, #8453, #8469, #8474, #8476, #8478, #8492, #8493, #8498, #8507, #8592, #8659, #8753, #8754, #8755 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8178, #8179, #8186, #8347, #8348, #8357, #8386, #8451, #8454, #8468, #8471, #8477, #8561, #8593, #8660 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8231, #8370, #8373, #8424 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8263, #8294, #8406, #8439, #8479, #8716 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8191, #8197, #8209, #8238, #8292, #8293, #8335, #8336, #8353, #8354, #8355, #8356, #8362, #8367, #8415, #8456, #8459, #8460, #8462, #8465, #8467, #8503, #8518, #8563, #8566, #8567, #8585, #8618, #8623, #8656, #8658, #8661, #8663, #8665, #8668, #8694, #8718, #8734 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 7; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8212, #8239, #8290, #8360, #8463, #8667, #8733 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8185 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8211, #8224, #8225, #8240, #8264, #8296, #8299, #8407, #8416, #8431, #8438, #8455, #8475, #8495, #8500, #8520, #8564, #8569, #8612, #8617, #8664, #8669, #8696, #8713, #8719, #8735, #8752 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8187, #8189, #8210, #8213, #8417, #8418, #8461, #8560, #8562 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8508 `K <- (Al<=0.3, Ca<=1, ID<=12, Si<=0.4) [RHS<=0.7]` | #8188, #8624 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8217, #8257, #8281, #8282, #8400, #8597, #8600, #8604 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8584, #8636, #8645 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8399, #8603 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8196, #8230, #8368, #8371, #8372, #8398, #8401, #8423, #8425, #8444, #8539, #8547, #8572, #8598, #8720, #8767, #8768 | condizione ridondante × 17 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8204, #8205, #8206, #8207, #8208, #8262, #8288, #8300, #8334, #8341, #8342, #8343, #8351, #8352, #8413, #8414, #8437, #8489, #8490, #8491, #8504, #8506, #8516, #8519, #8521, #8577, #8611, #8622, #8666, #8693, #8695, #8714, #8717, #8727, #8730, #8731, #8732, #8750, #8759 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8214, #8223, #8265, #8297, #8298, #8350, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8216, #8221, #8277, #8278, #8285, #8349, #8409, #8411, #8421, #8426, #8427, #8430, #8484, #8488, #8533, #8582, #8601, #8634, #8641, #8648, #8662, #8674, #8675, #8687, #8699, #8700, #8723, #8725, #8737, #8766 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227, #8344 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228, #8233 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8237, #8280, #8283, #8320, #8322, #8323, #8527, #8528, #8529, #8579, #8580, #8583, #8608, #8627, #8721, #8722, #8761 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8247, #8270, #8312, #8313, #8726, #8742 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8254 `K <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #8248, #8324, #8376, #8422, #8445, #8450, #8535, #8537, #8540, #8548, #8639, #8670, #8671, #8672, #8709 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8522, #8748 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8481 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #8250, #8253, #8256, #8273, #8449, #8485, #8524, #8531, #8541, #8546, #8551, #8552, #8553, #8640, #8673, #8710, #8749, #8769 | condizione ridondante × 11; sbilanciata × 7 |
| RHS=K, soglia 0.7 | #8510 `K <- (Ca<=0, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8251, #8316, #8317, #8448, #8638, #8741, #8744 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8258, #8272, #8302, #8523, #8543, #8544, #8550, #8573, #8602, #8607, #8697, #8698, #8746, #8747 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8387, #8408, #8621, #8626, #8758 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8689 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8286, #8596, #8632, #8651 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8276 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #8275, #8284, #8599 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8433 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #8287, #8605 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8337, #8338, #8340, #8363, #8364, #8365, #8502, #8505, #8514, #8517, #8570, #8614, #8616, #8625, #8729 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8314 `K <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.6) [RHS<=0.7]` | #8374, #8765 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8315, #8325, #8554 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8379, #8405, #8591, #8739 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331, #8402, #8403, #8436, #8738 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8457 `K <- (Ba<=0, ID<=6, Mg<=0.7, Na<=1.2, Si<=0.4) [RHS<=0.7]` | #8361, #8464, #8466, #8470, #8657 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8684 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8369, #8633, #8644 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8375 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8435 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #8410, #8429 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8434 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8595, #8646, #8685 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8447, #8587, #8589, #8590, #8647, #8679 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8526 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8482 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8486, #8525, #8542, #8586, #8588, #8686 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8497, #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8809 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8770, #8877, #8881, #9036, #9101, #9168, #9590 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9658 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9275, #9318, #9319, #9320, #9324, #9529 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8773 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #9478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8823, #8895, #8949, #8951, #9026, #9095, #9114, #9115, #9260, #9433, #9447, #9585, #9692, #9699 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872, #8899, #9008, #9025 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9108, #9429, #9665 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9074, #9683 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9673, #9679, #9680 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8784 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9661 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #8786, #8788, #9062, #9065, #9066, #9094, #9113, #9126, #9225, #9235, #9245, #9248, #9518 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9086 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8787, #8802, #9215, #9362 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8789 `K <- (Al<=0.2, ID<=8, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8794, #8900, #9055, #9057, #9471, #9473 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8790, #8795, #8800, #8803, #8826, #8835, #8862, #8901, #8902, #9012, #9052, #9058, #9063, #9079, #9082, #9096, #9097, #9163, #9214, #9224, #9226, #9376, #9377, #9469, #9516, #9517 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8792 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #8861, #9053, #9056, #9360, #9364, #9375 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #8798, #8817, #8871, #9060, #9061, #9076, #9213, #9223, #9232, #9246, #9247, #9253, #9259, #9366, #9432, #9519, #9522, #9542, #9581, #9621, #9685, #9686, #9689 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8818 `K <- (Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #8799, #9218, #9365, #9369, #9583 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #8801, #8903, #9051, #9054, #9064, #9090, #9164, #9211, #9361, #9382, #9468, #9515, #9626 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804, #8839, #8928, #8955, #8957, #9119, #9120, #9122, #9434, #9437, #9481, #9485, #9523, #9525, #9527, #9544, #9546 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8956 `K <- (Ba<=0, Mg<=0.1, Na<=1.1, Si<=0.8, Type<=0) [RHS<=0.6]` | #8805, #8927, #8933, #8973, #9117, #9118, #9438, #9482, #9483, #9484, #9524, #9545 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9452 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #8806, #8972, #8974, #9402, #9408, #9409, #9587, #9591 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9395 `K <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8811, #8882, #8885, #8887, #9035, #9099, #9269, #9507, #9511, #9535, #9536, #9657 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313, #9594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8813, #8886, #9273 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #8814, #8820, #8824, #8938, #9237, #9390, #9457, #9559 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #8819, #8845, #8898, #8940, #8994, #9007, #9456, #9577, #9605 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8821 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #9261, #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #8825, #8827, #8828, #8857, #8859, #8860, #9001, #9009, #9011, #9152, #9154, #9155, #9203, #9204, #9206, #9285, #9355, #9356, #9358, #9371, #9372, #9374, #9383, #9398, #9400, #9401, #9560, #9612, #9629 | condizione ridondante × 27; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #8858, #8992, #9010, #9153, #9162, #9205, #9286, #9357, #9399 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8830, #8831, #8832, #8833, #8834, #8836, #8995, #9000, #9002, #9050, #9075, #9156, #9157, #9158, #9159, #9160, #9202, #9209, #9210, #9212, #9229, #9296, #9359, #9370, #9373, #9378, #9379, #9380, #9381, #9384, #9465, #9466, #9467, #9514, #9520, #9561, #9562, #9579, #9580, #9582, #9600, #9608, #9625, #9627, #9628 | condizione ridondante × 35; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9310, #9393, #9411, #9442, #9593 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9476 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #8843, #8844, #8848, #8851, #8852, #8855, #8941, #8942, #8943, #8993, #9077, #9151, #9190, #9238, #9242, #9294, #9295, #9403, #9461, #9463, #9480, #9541, #9564, #9565, #9575, #9576, #9584, #9603, #9604, #9606, #9611, #9701 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8846, #8847, #8849, #8889, #8890, #8891, #8939, #9004, #9084, #9161, #9200, #9207, #9208, #9222, #9385, #9389, #9454, #9455, #9458, #9474, #9563, #9566, #9578, #9687 | condizione ridondante × 24 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8850, #8856, #8888, #8987, #9003, #9080, #9091, #9228, #9250, #9614 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #8893, #9006, #9085, #9089, #9252, #9263, #9386, #9690, #9700 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8854 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #9388, #9459 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8958 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8931, #8932, #9435, #9556 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #8880, #9068, #9069, #9103, #9640 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8894 `K <- (Al<=0.2, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #9251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9059, #9243, #9257 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #8897, #9255, #9256, #9688, #9694 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8909, #8910, #8936, #9412 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9266 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #8913, #8926, #9299, #9444, #9630 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #8916, #9305, #9307, #9316, #9394 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9038, #9131, #9177, #9333, #9503, #9538, #9650, #9666 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8921 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9281, #9664 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #8922, #8966, #9144, #9147, #9148, #9149, #9436, #9531, #9532, #9533, #9555, #9651 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #8924, #9325, #9327, #9332, #9641, #9643 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9017, #9302, #9439, #9633 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9018 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #8930, #8934, #9016, #9301, #9303, #9304, #9306, #9308, #9441, #9632, #9634, #9635, #9636 | sbilanciata × 13 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9414 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959, #9067, #9616 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9179 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9150, #9176, #9265, #9326, #9329, #9330, #9506, #9534, #9551, #9554, #9644, #9647, #9648 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #8965, #9335, #9540, #9645, #9652 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9072, #9552 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #8971, #9106, #9140, #9141, #9142, #9143, #9145, #9146, #9169, #9170, #9171, #9172, #9178, #9322, #9528, #9530, #9549, #9550, #9553, #9557 | condizione ridondante × 20 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9175, #9415, #9422, #9423, #9428, #9430, #9539 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9134 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9183, #9424 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9391, #9601, #9607, #9609 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9353 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #9031, #9341, #9346, #9486 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9046 `K <- (Al<=0.2, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9073, #9174, #9649 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9592 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #9123, #9199, #9309, #9440 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9637 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9367, #9368 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9284 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9678, #9681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9722, #9733, #9751, #9757, #9768, #9801, #9808, #9811, #9832, #9844, #9848, #9849, #9850, #9925, #9927, #9928, #9936, #9953, #9954, #9955, #9969 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9711, #9793, #9818, #9878, #9956 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9712 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #9717, #9746, #9815, #9838, #9842, #9909, #9964 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #9770 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #9718, #9803, #9820, #9944, #9963 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9772 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #9719, #9755, #9834, #9843, #9856, #9858, #9902, #9912, #9924, #9930, #9931, #9935, #9959, #9960 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #9721 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9745, #9754, #9900, #9905 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9769 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #9840, #9913, #9943, #9962 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #9976 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #9987, #10023, #10034, #10069, #10094, #10100, #10164, #10165, #10167, #10168, #10171 | condizione ridondante × 11 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10187, #10221, #10223, #10313 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10193, #10210, #10211, #10251, #10298, #10300, #10306, #10310, #10318, #10319 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10543 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #10555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #10751 `Ca <- (Ba<=12) [RHS<=11]` | #10748, #10749, #10750, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10753, #10757 | sbilanciata × 2 |
| RHS=Ca, soglia 10 | #10755 `Ca <- (Si<=1.2) [RHS<=10]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10760 `Ca <- (Al<=0.6) [RHS<=9]` | #10762, #10769 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10771 `Ca <- (Al<=0.4) [RHS<=8]` | #10782, #10791 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10773 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10774 `Ca <- (Al<=1.2, Na<=1.2, Type<=4) [RHS<=8]` | #10776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10788 `Ca <- (Al<=1, Na<=1.2) [RHS<=8]` | #10778, #10785, #10787 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10780, #10792 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10786, #10789 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10852 `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10795, #10796, #10800, #10801, #10803, #10806, #10808, #10824, #10830, #10842, #10843, #10844, #10851 | sbilanciata × 9; condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10798 `Ca <- (Mg<=1.2, Na<=0.6) [RHS<=7]` | #10829 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10804 `Ca <- (Ba<=0, K<=1.2, Si<=0.7) [RHS<=7]` | #10845 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10813, #10855, #10861 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10820, #10822 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10823 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10867 `Ca <- (Al<=0.8, Na<=1.2, Si<=0.5) [RHS<=6]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10894, #10962, #10967 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10968 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10873 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #10959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10875 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #10874, #10880 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10883, #10884, #10886, #10887, #10889, #10892, #10935, #10936, #10947, #10948, #10966, #10979, #10986 | condizione ridondante × 13 |
| RHS=Ca, soglia 6 | #10885 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #10960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10888, #10890, #10944, #10945, #10973 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10891 `Ca <- (Al<=0.8, K<=1.2, Na<=0.5, Si<=1.2) [RHS<=6]` | #10946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10994 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10900, #10940 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10901 `Ca <- (Ba<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10921, #10933 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10906 `Ca <- (Al<=0.2, Si<=1.1, Type<=1) [RHS<=6]` | #10991 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10988 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10963 `Ca <- (Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=6]` | #10915, #10920, #10976 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10916 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2) [RHS<=6]` | #10981, #10987 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10930 `Ca <- (ID<=12, Mg<=1.2) [RHS<=6]` | #10923, #10984, #11000 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10965 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10934, #10938, #10941, #10943, #10950, #10964 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951, #10980 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10952, #10953 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10954 `Ca <- (Al<=0.7, Na<=1.2, Si<=1.2, Type<=1) [RHS<=6]` | #10955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11009 `Ca <- (Na<=0.6, Si<=0.5, Type<=4) [RHS<=6]` | #10956 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10969, #10970 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10997 `Ca <- (Al<=0.4, K<=0.4, Si<=1.1, Type<=4) [RHS<=6]` | #10998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #11001 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11012 `Ca <- (Al<=0.4, ID<=4, Na<=1.2) [RHS<=5]` | #11157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11013 `Ca <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=5]` | #11158, #11283 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11021, #11028, #11029, #11056, #11130, #11133, #11184, #11227 | condizione ridondante × 8 |
| RHS=Ca, soglia 5 | #11025 `Ca <- (Al<=0.4, Na<=0, Si<=1.2) [RHS<=5]` | #11078, #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11026 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #11039, #11042, #11079, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #11100 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #11027, #11149, #11204 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11170 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=5]` | #11031, #11064, #11186 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11032 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11175 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #11033, #11034, #11036, #11094, #11095, #11145, #11147, #11171, #11178, #11202, #11285, #11286, #11287 | condizione ridondante × 13 |
| RHS=Ca, soglia 5 | #11035 `Ca <- (Al<=0.2, Ba<=2, Mg<=1.2, Type<=4) [RHS<=5]` | #11288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11037 `Ca <- (Mg<=0, Na<=0.3) [RHS<=5]` | #11210 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11043, #11054 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154, #11207 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11146, #11219, #11220, #11222, #11223 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11046 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #11179, #11215 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11051, #11052, #11053, #11144, #11150, #11152, #11240, #11263, #11266, #11267 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11058 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #11057, #11065, #11181 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11059 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #11062, #11068, #11182 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11060, #11070, #11180 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11236 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #11063, #11071, #11075, #11077 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11066 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11067, #11069, #11188, #11189, #11211, #11224 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11235 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #11072, #11233 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11073, #11074 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11080, #11271 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11085 `Ca <- (K<=0.2, Na<=1.1, Si<=1.1, Type<=0) [RHS<=5]` | #11084, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11173 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11091, #11092 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11096 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11110 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #11238 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11111, #11132, #11225 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11268, #11284 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11174 `Ca <- (ID<=12, K<=0.4, Na<=0.7, Si<=1.2) [RHS<=5]` | #11120 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11134 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11137 `Ca <- (ID<=12, K<=0.2, Mg<=1.2) [RHS<=5]` | #11168, #11270 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11143 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #11151, #11212, #11216, #11264 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11165 `Ca <- (Al<=0.3, ID<=12, Si<=0.6, Type<=1) [RHS<=5]` | #11253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11197 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11172 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #11274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11194 `Ca <- (Al<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=5]` | #11249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11289 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #11195 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11199, #11200 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11247, #11248 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11259 `Ca <- (Al<=0.6, ID<=4, K<=0.4) [RHS<=5]` | #11260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11275 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11482 `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2, Type<=1) [RHS<=4]` | #11293, #11308, #11310, #11352, #11380, #11383, #11468, #11473, #11474, #11483, #11484, #11510, #11512, #11544, #11594, #11595, #11597 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11307 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0) [RHS<=4]` | #11296, #11321 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11407, #11523 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11409, #11519 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11302 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #11410, #11520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11303 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #11454, #11491, #11516 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11325, #11586 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11485 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.5, Type<=4) [RHS<=4]` | #11309, #11381, #11469, #11530, #11596 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11311 `Ca <- (Ba<=2, K<=1.2, Mg<=1.2, Si<=0.6, Type<=3) [RHS<=4]` | #11382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11528 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11529 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11319 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.2, Type<=4) [RHS<=4]` | #11497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11447 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=4]` | #11323, #11324, #11332, #11334, #11385, #11386, #11413, #11414, #11444, #11446, #11449, #11514, #11557 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #11593 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11329 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11330 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #11335, #11337, #11387 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11450 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=4]` | #11331, #11513, #11555 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11451 `Ca <- (K<=1.2, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=4]` | #11333, #11338, #11552 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11336 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #11587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11396 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #11339, #11408, #11486, #11517, #11554 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344, #11524 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11499 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.2, Type<=1) [RHS<=4]` | #11346, #11416 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11426, #11427, #11428, #11429 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11376, #11575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11435 `Ca <- (K<=0.9, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=4]` | #11373, #11433, #11434, #11443, #11481, #11492, #11496 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11375 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.1) [RHS<=4]` | #11411, #11445, #11553 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11379 `Ca <- (Al<=1.2, Ba<=2, Mg<=0.7, Si<=0.6, Type<=4) [RHS<=4]` | #11401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11384 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.8, Type<=5) [RHS<=4]` | #11399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11532, #11534, #11562 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11392 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11533 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11395 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=1) [RHS<=4]` | #11465, #11535 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11403 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #11582, #11602 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11404 `Ca <- (Al<=0.8, ID<=12, Si<=0) [RHS<=4]` | #11406, #11580 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11412 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #11509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11502 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #11415, #11423 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11431 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11495 `Ca <- (Al<=0.4, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=4]` | #11442, #11480 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11556 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=4]` | #11448, #11565 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11464 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Type<=0) [RHS<=4]` | #11536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11494 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #11479 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11504, #11505 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11531 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #11545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11540 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=1.2) [RHS<=4]` | #11541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11546, #11569 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11560 `Ca <- (Al<=0.4, K<=1, Mg<=1.2, Na<=1) [RHS<=4]` | #11547, #11548, #11549, #11558, #11561, #11564, #11567 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11550, #11566, #11584 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11613 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #11616, #11622, #11840, #11976, #12107 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11675, #11937, #11967, #11982, #12433 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #12026, #12459 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12281 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #11619, #11624, #11986, #12097, #12103 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11984 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11620, #11962, #12022, #12096, #12102 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11989 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #11625, #12018, #12276 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11627 `Ca <- (Al<=1.1, Ba<=2, Mg<=0, Na<=0.2) [RHS<=3]` | #11767, #11993, #12019, #12083, #12084, #12085, #12086, #12087, #12088, #12089, #12092, #12277, #12448 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #12231 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11631, #11669, #11670, #11671 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11632 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #11684, #12062 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11634 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #11802, #11803, #11804, #11953, #11954, #12063, #12064, #12229 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11761, #11788, #11920, #12066, #12129, #12180, #12211, #12233, #12462, #12476 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11686, #11881, #12189, #12203, #12379, #12387, #12392, #12482 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12390 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11644 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.2, Si<=0.5) [RHS<=3]` | #11707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #11873, #12228 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11647 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Na<=0.8, Si<=0.3) [RHS<=3]` | #11649, #11711 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11648 `Ca <- (Al<=0.5, Ba<=0, ID<=10, Na<=1.2, Si<=0.3) [RHS<=3]` | #11710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12186 `Ca <- (Al<=1, Ba<=0, ID<=9, Si<=0.1) [RHS<=3]` | #11650, #11651, #11712 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11708, #11709, #11874, #12002, #12005, #12007, #12310 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11731, #11752, #12121 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12374 `Ca <- (Al<=0, K<=0, Na<=0.9) [RHS<=3]` | #11660 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11663 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #11665, #11667, #11728, #11753, #12128 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #11718, #11743, #11744 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12074 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #11676, #11680, #12080 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #11677, #11682, #11938 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12073 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=1) [RHS<=3]` | #11681, #11936 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11861 `Ca <- (K<=1.2, Mg<=0.4, Na<=0.9, Si<=1, Type<=3) [RHS<=3]` | #11687, #11689 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11688, #11695, #11696, #11879, #12194, #12431 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11691 `Ca <- (Ba<=1, Mg<=0.1, Na<=1.2, Si<=1.2, Type<=2) [RHS<=3]` | #11690, #11692, #11890, #11892 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11693 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=1, Type<=2) [RHS<=3]` | #11699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12432 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #11694, #12046 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11698 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #11867, #12343, #12348 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11957 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11701, #12131 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11704 `Ca <- (Ba<=1, Mg<=0.7, Na<=1.2, Si<=0.1, Type<=5) [RHS<=3]` | #11871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11706 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #12495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173, #12174 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11717 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11720 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #11722, #11723, #11755 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11725, #12397 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12393 `Ca <- (Mg<=1.2, Na<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #11726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11727, #11737, #12142 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11730 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.9, Type<=2) [RHS<=3]` | #11732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12130 `Ca <- (K<=0.1, Na<=0.4, Si<=0.1, Type<=3) [RHS<=3]` | #11738 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11921 `Ca <- (Al<=0.5, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11928, #12137, #12140, #12147 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #12351 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #11742, #11845, #11888, #11889, #12239, #12240, #12353 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #11745 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11746 `Ca <- (Al<=0.2, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11751 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11932 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12148 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #11750 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11756 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #11944, #12381, #12451 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11777 `Ca <- (Ba<=1, K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=3]` | #11763, #11770, #11772, #11847, #11849, #11850, #11852, #11853, #12091 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11764 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11940 `Ca <- (Al<=0.7, K<=0.8, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11765, #12076, #12275 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11827 `Ca <- (Al<=0.7, K<=1, Mg<=1.2, Na<=1, Si<=0.8) [RHS<=3]` | #11766, #11818, #11821, #11823, #11851 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12279 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #11768, #11778 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11769, #11810, #11812, #11822, #11826, #11836, #11841, #12095, #12267, #12268 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12290 `Ca <- (K<=0.9, Mg<=1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11771, #11813, #11835, #11848, #12272, #12273, #12284 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12021 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=3]` | #11773 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11774 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=3]` | #11832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11775 `Ca <- (Ba<=0, K<=1.2, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=3]` | #12100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #12025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11780 `Ca <- (Al<=1.2, ID<=1, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11782 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #12108 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11784 `Ca <- (Al<=1.2, ID<=2, Mg<=1, Na<=1.2) [RHS<=3]` | #12056 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #11790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12058 `Ca <- (ID<=12, K<=1.2, Mg<=0.9, Na<=1.2) [RHS<=3]` | #11786, #11792, #11793, #11964, #12049, #12054, #12057 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #12111 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794, #12112, #12114 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12466 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11819, #11977, #12093, #12439 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11945 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #11811, #12291 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11814, #11815, #12437, #12446 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11992 `Ca <- (Al<=0.3, K<=1, Mg<=0.6, Na<=1) [RHS<=3]` | #11816, #11974, #11978, #11981, #12436, #12440 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12295 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=3]` | #11817, #11975, #11983, #12271 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11820 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #11824, #11831, #12094 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #11965, #12283 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12285 `Ca <- (K<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=3]` | #11828, #11829, #11843, #12282 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12017 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #12099, #12288 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11834, #12023 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11837 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=3]` | #12105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12292 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #11838, #12264 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11839 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #12106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #11844 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11855 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=1) [RHS<=3]` | #11854, #12033 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11856 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.7, Si<=0.9, Type<=3) [RHS<=3]` | #11872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11857 `Ca <- (K<=1.2, Mg<=1.2, Na<=1, Si<=0.3, Type<=5) [RHS<=3]` | #12034 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11858 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=4) [RHS<=3]` | #12246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11859 `Ca <- (K<=1.2, Mg<=0.4, Na<=0.9, Si<=0.6, Type<=4) [RHS<=3]` | #11869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11862 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #11863, #12342, #12344 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11864 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=4) [RHS<=3]` | #12341 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11865 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.7, Si<=0.9, Type<=4) [RHS<=3]` | #11886, #11887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12225 `Ca <- (K<=0.2, Mg<=1.2, Na<=1, Type<=2) [RHS<=3]` | #11866, #12243, #12251 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11870 `Ca <- (K<=1.2, Mg<=1, Na<=0.3, Si<=1.2, Type<=5) [RHS<=3]` | #12346 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11876 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #12153, #12154, #12156, #12195, #12204, #12428 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11877 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #12200, #12484, #12492 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11878 `Ca <- (K<=0.2, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=3]` | #12152, #12485, #12486 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11880 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #12330, #12333, #12334, #12337, #12338 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #12216, #12491 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11884 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #12370, #12490 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12202, #12218, #12249 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11893 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #12241, #12331 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11894 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=3]` | #12242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11898 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Na<=1.2, Type<=2) [RHS<=3]` | #11895, #11896, #11899, #11903, #11907, #12244, #12254, #12255, #12263, #12372 | sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11897 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=1.2, Type<=3) [RHS<=3]` | #11902, #11906, #12245, #12247, #12262, #12373 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12355 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #11901, #12364, #12365 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12359 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Type<=4) [RHS<=3]` | #11905, #12352, #12488 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11908 `Ca <- (Al<=0.5, Ba<=2, Mg<=1.2, Na<=0.2, Type<=4) [RHS<=3]` | #12253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11909 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=3]` | #12256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11911 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=3]` | #11910, #11915, #12257, #12258, #12259 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11913 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #12260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12222 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #11914 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11917, #11997 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11929 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #12077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12078 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=3]` | #11941, #12016 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12455 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #11949, #12075 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11956 `Ca <- (Ba<=0, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #12389, #12468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11979 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #11960, #11973, #12441, #12442, #12443 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11961 `Ca <- (Ba<=0, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11991 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11963, #11985, #12444 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11966 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #11968, #11980, #11987, #12434, #12445 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #12090, #12438 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #12435, #12447 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11988, #12101, #12294, #12458, #12460, #12461 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12009 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #12012, #12322 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12104 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12032 `Ca <- (Na<=0.4, Si<=0.2, Type<=0) [RHS<=3]` | #12141 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #12098, #12457 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #12305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12430 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #12043, #12196 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #12045 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12051 `Ca <- (Al<=0.1, K<=0, Si<=0.1) [RHS<=3]` | #12117 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12055 `Ca <- (ID<=12, K<=0.6, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12110, #12113, #12115, #12235, #12237, #12238 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #12409 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #12418 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #12071, #12184 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12109 `Ca <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12116 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #12118, #12122, #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #12193 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #12151 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | #12155, #12198 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #12164 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12304 `Ca <- (Al<=1.2, ID<=12, Mg<=0.9, Na<=1.2, Type<=0) [RHS<=3]` | #12168 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12181 `Ca <- (Al<=0.8, Ba<=0, ID<=12, Si<=0) [RHS<=3]` | #12188, #12406, #12425, #12426 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #12185 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #12421, #12423 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12192 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #12493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12384 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #12197 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12382 `Ca <- (Al<=0.1, Mg<=1.2, Si<=1, Type<=1) [RHS<=3]` | #12199, #12487 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12201 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.5, Type<=3) [RHS<=3]` | #12494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12206 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=3]` | #12449 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12207 `Ca <- (K<=1.2, Mg<=1.2, Na<=0) [RHS<=3]` | #12366 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12219 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.2, Type<=2) [RHS<=3]` | #12252 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12221 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=3]` | #12223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #12402 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12309 `Ca <- (ID<=12, K<=1.2, Na<=1, Si<=0.1) [RHS<=3]` | #12317, #12470, #12472 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #12316 `Ca <- (ID<=10, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=3]` | #12318, #12469, #12471 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #12323 `Ca <- (ID<=3, K<=1.2, Na<=0.7, Si<=0.3) [RHS<=3]` | #12473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12327 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=1.1, Si<=1, Type<=3) [RHS<=3]` | #12328, #12329, #12339 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12332 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1, Si<=1.1, Type<=3) [RHS<=3]` | #12335, #12336 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12340 `Ca <- (Al<=1.1, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #12347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12345 `Ca <- (Al<=1.1, Ba<=1, Mg<=0.7, Na<=1.2, Si<=0.4, Type<=5) [RHS<=3]` | #12349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12358 `Ca <- (Al<=1.2, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #12398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12360 `Ca <- (Al<=1.2, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=3]` | #12399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12361 `Ca <- (Al<=1.1, Mg<=1.2, Na<=0, Type<=4) [RHS<=3]` | #12362, #12396 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12378 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #12383, #12386, #12395, #12400, #12463, #12464 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12380 `Ca <- (Al<=0.5, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #12388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12496 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #12497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12506 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=1.1, Type<=1) [RHS<=2]` | #12642, #12647, #12654, #13658, #14017 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527, #13105, #13283 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12831, #13296 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13300 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=2]` | #12519, #12827 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #12520, #12810, #13552, #13559, #13707 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #12524, #12651, #12688, #13303, #13344, #13560, #14060 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13355 `Ca <- (Al<=0.7, ID<=2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12523, #13357, #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13942 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12525, #12548, #12835, #13304, #13948 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12526, #12804, #13945 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12528 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #12529, #12716, #12730, #12857, #13019, #13314, #13338, #13389, #13451, #13452, #13454, #13464, #13465, #13466, #13513, #14011 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #12947, #13335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12532, #13332, #13518 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12533 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=2]` | #13317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #13379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #14003 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13326 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12536, #14004 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12537 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12690, #13219, #13336, #13392 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13421 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #12538, #13520 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12539 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12727, #13325 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13722 `Ca <- (Al<=0.5, ID<=12, Si<=0) [RHS<=2]` | #12540, #12607, #12963, #13143, #13180, #13422, #13596, #13667, #13669, #13940, #14066, #14089 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #12544 `Ca <- (Ba<=1, ID<=7, Mg<=1.2, Si<=0) [RHS<=2]` | #12545, #12549, #12631, #12692, #12811, #12812, #12836, #12891, #12932, #12967, #12968, #12969, #13002, #13005, #13079, #13080, #13181, #13229, #13230, #13231, #13267, #13268, #13305, #13353, #13358, #13371, #13375, #13427, #13439, #13506, #13578, #13580, #13661, #13668, #13670, #13671, #13672, #13878, #13936, #13952, #13954, #13986, #14034, #14053, #14055, #14061, #14088 | a parità di distanza, si tiene la prima nell'ordine del file × 24; condizione ridondante × 23 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #12547, #12832, #13947 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12552 `Ca <- (Al<=0.8, Ba<=0, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=2]` | #12550, #12837, #12839, #13287 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13436 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #12554, #13437, #13448, #13556, #13687, #13698, #13705, #13744 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12557 `Ca <- (ID<=12, K<=1.1, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #12558, #13807 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #12561, #12586, #13891 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12563 `Ca <- (ID<=12, K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12564 `Ca <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #13704, #13753, #13812 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #12565, #13544, #13715, #13716 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13695 `Ca <- (Al<=0.2, ID<=12, K<=0.4, Mg<=0.9, Na<=1) [RHS<=2]` | #12566 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13645 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #12570, #12571, #12599, #12760, #12761, #12772, #12779, #12781, #12783, #12784, #12785, #12787, #12788, #12789, #13315, #13583, #13586, #13587, #13592, #13599, #13618, #13620, #13624, #14071, #14077, #14079, #14080 | condizione ridondante × 27 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578, #12632, #12633, #13349, #14054 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #12882, #12937, #13368, #13480, #13482, #13561, #14037 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12585 `Ca <- (ID<=12, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #12587, #12588, #12823, #13890 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13810 `Ca <- (Al<=0.5, ID<=10, Mg<=0.8, Na<=0.7, Type<=0) [RHS<=2]` | #12591 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12612 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13242 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.2, Si<=0) [RHS<=2]` | #12613, #12623, #13571, #13956 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13247 `Ca <- (Al<=0, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12614, #12621, #12622, #12917, #13250 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13385 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.1, Si<=0) [RHS<=2]` | #12615, #12750, #12868, #12931, #13505, #13527 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #12617, #13416, #13524, #14040 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12634, #12639, #13103, #13651, #13656, #13884 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12635 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #12636, #13652 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13157 `Ca <- (Al<=1.1, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #12657, #12658 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12717 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #12659, #12660, #13020, #13047, #13216, #13453, #13468, #13471, #13486, #13823, #13824, #13825, #13827, #13828, #13830 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #12661 `Ca <- (Al<=1.2, Ba<=1, K<=1, Mg<=0.5, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #12662, #12663 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13404 `Ca <- (Ba<=0, K<=0.8, Mg<=0.5, Na<=1, Si<=1.1, Type<=2) [RHS<=2]` | #12665 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13817 `Ca <- (Al<=0.6, Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=2) [RHS<=2]` | #12666, #13853 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13141 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #12668, #12669, #13837 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13136 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.3, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #12670, #13845 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13848 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12671 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13172 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #12675, #13171, #13174 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12676 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12707, #12954, #12977, #12978, #13077 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #13076 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12678, #12975, #13073, #13075, #13088, #13089, #13114, #13116, #13117, #13118, #13151, #13152, #13162, #13191, #13192, #13390, #13849, #13867 | condizione ridondante × 12; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12679 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #13864 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12680 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #13679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13195 `Ca <- (K<=0.2, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #12681, #12685, #12693, #12700, #12971, #12972, #12973, #12986, #12987, #12988, #12989, #13078, #14068 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #12682 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.7, Si<=1.2, Type<=2) [RHS<=2]` | #13207, #13630, #13831, #13832, #13916 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #12686, #13099, #13190, #13733, #13778, #13790 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #12856, #13479 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #12689, #13221 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12691 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #13859, #13860 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12697, #13090, #13095 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12698 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.7, Si<=0.4, Type<=2) [RHS<=2]` | #12702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13906 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #12699 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12703 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #12708, #13402, #13820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12706 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.2, Si<=1.2, Type<=3) [RHS<=2]` | #13858 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12709 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12990, #13091, #13097 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12710 `Ca <- (Ba<=1, Mg<=1.2, Na<=0, Si<=1.1, Type<=3) [RHS<=2]` | #13401 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12711, #12751, #12942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12712 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #12887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13054, #13064, #13990, #13991 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12913 `Ca <- (Al<=0.6, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12714, #12912 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12715 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.2) [RHS<=2]` | #13018 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12874 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12718, #12884 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12719 `Ca <- (Ba<=1, K<=1.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #12933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12720 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #12880, #12914, #13478 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #14047 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #14039 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12921 `Ca <- (Al<=1.2, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12723, #12877, #12926, #13169, #13395, #13475 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13462 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.9) [RHS<=2]` | #12725, #12755, #13467 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12726 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=0, Si<=1.1) [RHS<=2]` | #12904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12728 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #12747, #13037, #13051, #13052, #13053 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #13484 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12731, #12743, #12749, #13050, #13055, #13056, #13500, #13501, #13503, #13504, #13508 | sbilanciata × 8; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12732, #12902, #13031, #13043, #13490 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13488 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=2]` | #12733, #13034, #13495 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13491 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.3, Si<=1) [RHS<=2]` | #12734, #12735, #12736, #12753, #12757, #12905, #12906, #12907, #12908, #13035, #13036, #13492, #13493 | sbilanciata × 11; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12737 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #12909, #13013 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12738 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.2) [RHS<=2]` | #13017, #13059, #13510 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #12923, #12940, #12941, #12943, #13057, #13499, #13502 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12742, #12748, #13033, #13040, #13487, #13507 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12745 `Ca <- (Ba<=1, K<=1.2, Mg<=0.6, Na<=0, Si<=1.1) [RHS<=2]` | #12930, #13004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13320 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=0) [RHS<=2]` | #12746, #12898, #14043 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13380 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #12752, #13381 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12754, #14006 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12758, #12863, #12864 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #13294, #13429, #13430, #13535, #13683, #13738 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12814, #13301, #13536, #13684, #13739 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13537, #13685 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #13546, #13700 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13549, #13550, #13702, #13706 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12803 `Ca <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=1) [RHS<=2]` | #13612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12807 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #12806, #13278, #13281, #13547, #13553, #13554, #13708, #13709, #13711 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #13555, #13710 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12815, #13748 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13724 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #12818, #12820, #12821, #12848, #12849, #12850, #12853, #12854, #13193, #13726, #13931, #13955, #13979, #13980, #13981, #13982, #13983, #13984, #13985, #14062, #14063, #14064, #14065, #14092, #14093, #14094, #14095 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12824 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=2]` | #12828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #12825, #13889 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13298 `Ca <- (Ba<=0, ID<=10, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12826, #13288 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13246 `Ca <- (Al<=0.8, K<=0, Mg<=1.2, Si<=0.1) [RHS<=2]` | #12829, #13563, #13564 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13574 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #12830, #13575 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13007, #13009 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #13046, #13049 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12861 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.3, Si<=1.1) [RHS<=2]` | #12866, #12945 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12862 `Ca <- (Al<=1.1, K<=0, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #13010, #13011 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12869, #12893, #12894, #12918, #13022, #13463, #13473, #13512, #13521 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12924 `Ca <- (Al<=0.7, K<=1, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=2]` | #12870, #12925, #13023, #13042 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12871 `Ca <- (Al<=0.2, K<=0.8, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #13021 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12872 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #12897, #12915, #12916, #13012 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12873, #13496 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12875 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=2]` | #13024, #13048 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474, #13497 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12878 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #13476, #13515 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13025, #13039 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13477 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12881, #13516 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13530 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12883, #13147 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12885 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #13481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12888 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #12889, #13457 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12890, #13334 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12900 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #12903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12910, #12935 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13378 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #12919, #13044 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13795 `Ca <- (K<=1, Mg<=1.2, Na<=0.5, Si<=0) [RHS<=2]` | #12929, #13797, #14035, #14041, #14042 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #13014, #13015 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12946, #14031 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13081 `Ca <- (K<=0.5, Mg<=1.2, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #12955, #12959, #13082, #13084, #13087, #13119 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12957 `Ca <- (Al<=0, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=4) [RHS<=2]` | #14090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13934 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=2]` | #12958, #12965, #12966 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12960 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=1.2, Type<=3) [RHS<=2]` | #12984, #13156, #13822 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12961 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.6, Type<=4) [RHS<=2]` | #12992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13228 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #12962 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12976 `Ca <- (Al<=0.3, Mg<=1.2, Na<=1.2, Si<=0.9, Type<=0) [RHS<=2]` | #13179 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12979 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12980, #13150, #13821 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12985 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.8, Type<=4) [RHS<=2]` | #13840, #13866 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13085 `Ca <- (K<=0.5, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12991, #13092, #13093, #13098, #13149, #13154, #13158, #13160, #13161, #13163, #13177, #13400, #13855, #13862 | condizione ridondante × 10; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12993 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=1.2, Type<=4) [RHS<=2]` | #13391 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12999 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=2]` | #13000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13006, #13211, #13397, #13792 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13008 `Ca <- (Al<=1.2, Ba<=1, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13058 `Ca <- (Al<=0.7, Ba<=0, K<=1.2, Mg<=0.5, Na<=1.2, Si<=1.1) [RHS<=2]` | #13028, #13062 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13237 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #13029, #13248 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13519 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13063, #13998, #14009 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13086 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=2]` | #13094, #13770, #13781 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13111 `Ca <- (Al<=0.8, Ba<=0, Fe<=0, ID<=12, Si<=0) [RHS<=2]` | #13112, #13405, #13407, #13408, #13409, #13816 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13122 `Ca <- (Al<=1.2, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #13173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13125 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.5, Na<=0.6, Si<=1, Type<=4) [RHS<=2]` | #13126, #13159 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13128 `Ca <- (Al<=1.1, K<=0.9, Mg<=0.5, Na<=0.6, Si<=1.1, Type<=1) [RHS<=2]` | #13133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #13130, #13836, #14073 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13132 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13841, #13865 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13134 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=4) [RHS<=2]` | #13393, #13843 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13445 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #13137, #13164, #13558, #13712, #13752, #13846, #13852 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13139 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=1, Si<=0.2, Type<=3) [RHS<=2]` | #13140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14074 `Ca <- (Al<=0.8, K<=1.2, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=2]` | #13142, #13144, #13665 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13153 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #13178, #13850 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13899 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #13155, #13769 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13168 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #13854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13170 `Ca <- (Al<=1.1, K<=1.1, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=4) [RHS<=2]` | #13176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13857 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.7, Si<=0.7, Type<=3) [RHS<=2]` | #13175, #13819, #13856 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #14072 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #13182, #13183, #13184, #13185, #13186, #13663, #13676 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #13196, #13425, #13426, #13932, #13937, #13939, #13987, #13988, #14076, #14081, #14082, #14083, #14086 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13755 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #13199, #13774 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #13923 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13201 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.3, Na<=1, Type<=3) [RHS<=2]` | #13925 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13202 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #13927 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13205 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=0.6, Type<=2) [RHS<=2]` | #13771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13208 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13920, #13921 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13775, #13789 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13776, #13788 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13212 `Ca <- (Al<=1.1, Ba<=1, Mg<=0.3, Na<=0.1, Type<=2) [RHS<=2]` | #13637, #13785 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13213 `Ca <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=0, Type<=2) [RHS<=2]` | #13638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13214 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=2]` | #13783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13215 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.5, Type<=3) [RHS<=2]` | #13784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13901 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #13217 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13218, #13628 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13907 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=2]` | #13222 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13418 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0) [RHS<=2]` | #13225, #13226 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #13243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13260 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=0.8, Si<=1, Type<=1) [RHS<=2]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13472, #14013, #14026 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13271 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13328, #13992, #13993, #13994 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13995, #13999, #14000, #14007 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13274 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13275, #13316, #13329, #14001 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13331 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13276, #13330 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13277 `Ca <- (Ba<=0, K<=0.2, Mg<=1.2, Na<=0) [RHS<=2]` | #13796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13285 `Ca <- (ID<=10, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #13286, #13888 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13289, #13714 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13545 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13299, #13557, #13699, #13749 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13459, #13461, #14012, #14032 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #14008, #14010 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #14005 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13996 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #13431, #13881 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13372 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13794, #14027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13398 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=1, Si<=1.2, Type<=1) [RHS<=2]` | #13842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13399 `Ca <- (Ba<=0, K<=0.9, Mg<=0.3, Na<=1, Si<=1.2, Type<=1) [RHS<=2]` | #13403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #13511, #14046 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13428 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13442, #13540, #13543, #13682, #13691, #13692, #13741, #13742, #13747 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13435 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #13443, #13542 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13551, #13751 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13470 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #13483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14028 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13498 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13509 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13514, #13997, #14002 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13569 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #13570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14078 `Ca <- (Al<=0.2, K<=0, Mg<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #13590, #13597 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14067 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=2]` | #13591, #13593, #13598 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13680 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #13601 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #13616, #13870, #13873, #13883 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13731 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=2]` | #13631, #13911, #13914, #13918 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13917, #13919, #13922 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13633 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=2]` | #13765, #13767, #13768 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13757 `Ca <- (Al<=1.1, K<=0.2, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=2]` | #13634, #13636, #13758, #13759, #13762, #13772, #13777 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13635 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #13756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13675 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #13835, #13838 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13694 `Ca <- (Al<=1.2, ID<=12, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13696 `Ca <- (Al<=0.1, ID<=12, K<=0.4, Mg<=1.2, Na<=1) [RHS<=2]` | #14018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13701 `Ca <- (Al<=0.7, ID<=11, K<=0.4, Mg<=0.9, Na<=0.5) [RHS<=2]` | #13703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13780 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13782 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.2, Na<=0.9, Type<=0) [RHS<=2]` | #13763, #13779 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13766 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=2]` | #13915 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13773, #13791 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13811 `Ca <- (Al<=0.3, ID<=10, Mg<=0.8, Na<=1, Type<=0) [RHS<=2]` | #13814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13839 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2, Type<=5) [RHS<=2]` | #13861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13912 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.4, Na<=0.9, Type<=2) [RHS<=2]` | #13913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #13950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13949 `Ca <- (Al<=0.2, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=2]` | #13953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14075 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14108 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #14256, #14277, #14278, #14279, #14293, #14294, #14308, #14507, #14508, #14509, #14515, #14573, #14574, #14580, #14581, #14588, #14617, #14629, #14634, #15200, #15218, #15327, #15680, #15684, #15689, #15723, #15729, #15730, #15732, #15733, #15736, #15740, #15748, #15749 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14128, #14144, #14690, #14702 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14118, #14136, #14139, #14592, #14616, #15185, #15273 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14115 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14117, #14119, #14120, #14135, #14137, #14138, #14142, #14179, #14205, #14230, #14239, #14243, #14245, #14247, #14552, #14579, #14583, #14586, #14593, #14596, #14598, #14607, #14614, #14640, #14644, #14645, #14666, #14677, #15186, #15191, #15192, #15204, #15210, #15213, #15226, #15240, #15241, #15243, #15245, #15246, #15248, #15249, #15250, #15267, #15678 | a parità di distanza, si tiene la prima nell'ordine del file × 26; condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14129, #14140, #14143, #14147, #14149, #14150, #14173, #14226, #14248, #14250, #14622, #14664, #15116, #15190, #15255, #15271, #15655 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14121 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14145, #14260, #14657 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15306 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #14124, #14151, #14166, #14168, #14187, #14188, #14189, #14228, #14233, #14253, #14254, #14631, #14632, #14646, #14665, #14674, #14681, #14700, #14841, #14862, #14863, #14865, #14871, #14872, #14875, #14883, #15223, #15252, #15262, #15277, #15279, #15307, #15308, #15312, #15316, #15533, #15667, #15708, #15709, #15744, #15745, #15846, #15855 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #14152 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14345, #14361, #14766, #14774, #14775, #14776, #14777, #14786, #14791, #14839, #15148, #15354, #15419, #15821 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15816 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15814 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14165 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14231, #14259 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14174, #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14169 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #14170, #14171, #14177, #14659, #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14172 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #14217, #14568, #14663 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #15610 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #14183, #14190, #14537, #14539, #14540, #14541, #14542, #14543, #14544, #14546, #14547, #14548, #14669, #14706, #14716, #14717, #14718, #14719, #14720, #14722, #14723, #14724, #14725, #14726, #15509, #15510, #15511, #15512, #15518, #15521, #15742, #15747, #15751, #15753, #15754, #15755, #15756, #15757, #15782, #15787, #15788, #15907, #15908, #15909, #15910, #15911, #15912, #15913, #15915 | condizione ridondante × 49 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #15182, #15342 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #14197, #14257, #14637, #15253, #15341, #15348, #15428, #15561, #15562, #15576 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14199 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #14297, #14517 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14201, #15346, #15436, #15500, #15501, #15599 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14208, #14210, #14211, #14213, #14214, #14216 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14212 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.2) [RHS<=1]` | #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14252 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14255 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14262, #14263, #14266, #14412, #14415, #14475, #14476, #14477, #14479, #14480, #14482, #14488, #14490, #14733, #14769, #14881, #14933, #14955, #14964, #14971, #15027, #15039, #15057, #15059, #15087, #15112, #15288, #15447, #15463, #15464, #15465, #15484, #15491, #15538, #15539, #15633, #15649, #15699, #15701, #15790, #15803, #15807, #15872, #15873, #15875, #15886, #15897, #15899, #15902, #15903, #15904 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14280, #14291, #14570, #14619, #14626, #15325, #15328, #15737, #15750 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14295 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.2, Si<=1, Type<=0) [RHS<=1]` | #14299, #14511, #14516, #15163, #15330 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14305, #14621, #15692, #15725, #15726 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14332 `Ca <- (Al<=0, Ba<=1, K<=1.2, Mg<=0.2, Si<=0.7) [RHS<=1]` | #14343, #14344, #14979 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14334 `Ca <- (Al<=0, Ba<=1, K<=0.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14358, #14363, #14895, #14919, #14980, #14985 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15156 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Si<=0) [RHS<=1]` | #14336, #14341, #14350, #14355, #14746, #14748, #14765, #14767, #14785, #14797, #14808, #14827, #14833, #15160, #15161, #15589, #15591, #15592 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14735, #14739, #14743, #14889, #14890, #14893, #14894 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #15794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14346 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14356, #15800 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14900 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14351, #14755, #14756, #14799, #14811, #14823, #14928, #14987, #15411 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14758 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14354, #14760, #14763, #14906, #14907 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15362 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #14359, #14773, #14837, #14838, #14846, #15374, #15375, #15830, #15831, #15832, #15833, #15834, #15847 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14761, #14764, #14772, #14798, #14815, #14834, #14908, #14914, #14927, #15358, #15389 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14417 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #14418, #14441 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15038 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2, Type<=3) [RHS<=1]` | #14419, #14442, #15040 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14420 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.2, Type<=1) [RHS<=1]` | #14421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14423 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #14435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14426 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.9, Type<=1) [RHS<=1]` | #14436, #14440 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14428 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.8, Na<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #14427, #14429 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15108 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Na<=0.7, Si<=1.2, Type<=0) [RHS<=1]` | #14433 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15622 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.5, Si<=1.2, Type<=4) [RHS<=1]` | #14437 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15705 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.3, Na<=1, Type<=2) [RHS<=1]` | #14438 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15479 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #14443, #15480 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14855 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #14444, #14446, #15032, #15114, #15123, #15125 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15066 `Ca <- (Al<=0.2, K<=1.1, Mg<=1, Na<=0.5, Si<=0.3, Type<=4) [RHS<=1]` | #14445 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14451, #14452, #14453, #14454, #14876, #14882, #15011, #15012, #15024, #15086, #15088, #15128, #15648 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14460 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=1]` | #14892 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14461 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #14465, #14824, #14909, #14923, #14934, #14951, #14957, #14961, #14978, #15797, #15805 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14462, #14727, #14734, #14742, #14784, #14821, #14822, #14916, #14943, #15801, #15802 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14561, #14609, #14613, #14648 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14564, #14565, #14566, #14567 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14628, #14635, #15543, #15617 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14660 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=0.6, Si<=1.2) [RHS<=1]` | #14661, #14662 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14713 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14715, #15329, #15508 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14714 `Ca <- (Al<=0.1, ID<=12, K<=1.2, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #14721, #15454, #15507 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #15409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #14729, #14757, #14809, #14813, #14829, #14844, #14904, #15408, #15443, #15452 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750, #14753, #14847, #14848, #14991, #15162 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14737, #14745, #14828, #15159, #15444 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14887, #14888 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14740 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14741 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14781, #14976 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14752 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #14770, #14771, #14790, #14826, #14832, #15381, #15387, #15388, #15402, #15414 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14754 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14913, #14984 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14762, #14795, #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14780 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14783, #14920 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15390 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #14782, #14982 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15826 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #14788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14796 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14946 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14902, #14903, #14947 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14801 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14806, #15405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805, #14810, #15404 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14816 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #15398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14835 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #14905 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14840 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14843, #15421 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14842 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14851 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #15639, #15640 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14866 `Ca <- (Al<=0.3, Mg<=0.9, Na<=0.1, Si<=0.5, Type<=4) [RHS<=1]` | #14885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14867 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.5, Type<=3) [RHS<=1]` | #15031 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14868 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #14874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15852 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0) [RHS<=1]` | #14873, #15124, #15233, #15259, #15269, #15528, #15867 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14884 `Ca <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.5, Type<=4) [RHS<=1]` | #15065 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14886 `Ca <- (Al<=1.2, Ba<=1, K<=0, Mg<=0.1, Na<=1.2, Si<=0.2) [RHS<=1]` | #14926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #14901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14897 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14918, #14935 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15393 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #14898, #14921 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14899, #14988, #14990, #15385 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14929 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #14911, #14973 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14912, #14925, #14942, #14970 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14915, #14924, #14960 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14922 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #14930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14936 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=1]` | #14944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15397 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #14937 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14939, #14959 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14941, #14956 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14949 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #14945, #14968 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14953 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #14950, #14952, #14954 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14958 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #14977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14965 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=1]` | #14975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15376 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.8) [RHS<=1]` | #14967 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15368 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14981 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15811 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #14989 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15570 `Ca <- (K<=0, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15122, #15571, #15579, #15700 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14996 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #15005, #15102, #15106 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14997 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15035, #15080, #15110, #15120 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15000, #15001, #15583 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15121 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15003 `Ca <- (K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15013, #15023, #15037, #15082, #15109, #15646 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15025, #15099, #15103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15100, #15101, #15105 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15034 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15076, #15081, #15641 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15036 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15052, #15068 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15041, #15585, #15623 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #15042, #15044, #15045, #15046, #15048, #15049, #15073, #15534, #15536, #15587, #15624, #15626, #15627, #15629, #15870, #15877, #15879, #15880, #15883 | condizione ridondante × 11; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15134 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #15050, #15529, #15537, #15586, #15869, #15890 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15055 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #15054, #15056, #15631 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15058 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15063 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.4, Si<=0.4, Type<=4) [RHS<=1]` | #15064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15067 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1]` | #15636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15069 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15094, #15621 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15074 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1]` | #15642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15075 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Na<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #15115, #15118, #15119, #15644, #15654, #15657 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #15113 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.1, Na<=1.2, Si<=0.7, Type<=0) [RHS<=1]` | #15078, #15079, #15647 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15091 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15541 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.1, Type<=2) [RHS<=1]` | #15117, #15656, #15895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #15144, #15417 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #15372, #15382 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365, #15815 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #15384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15836 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #15371, #15392, #15415 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15835 `Ca <- (Al<=0.4, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=1]` | #15383, #15838 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15468 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #15470, #15489 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15881 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #15474, #15476, #15477, #15482, #15882 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15478 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.1, Si<=0.7, Type<=2) [RHS<=1]` | #15645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15861 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.2, Si<=0.2, Type<=2) [RHS<=1]` | #15490 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15540 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15884, #15885, #15889 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #15806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #15817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15891 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #15896, #15900, #15905 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 3 | #16504 `Ba <- (Type<=12) [RHS<=3]` | #16498, #16499, #16500, #16501, #16502 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16743 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #16507, #16619, #16670, #16779, #16815 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16844 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #16508 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16568, #16604, #16773 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669, #16834 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16520, #16521, #16523, #16593, #16644, #16645, #16678, #16684, #16719, #16720, #16746, #16756, #16767, #16769, #16791, #16792, #16798, #16809, #16810, #16830 | condizione ridondante × 14; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #16598 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #16519, #16659, #16790, #16851 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16522, #16571, #16573, #16717, #16738, #16747 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16525, #16643 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16801 `Ba <- (Al<=0.1, K<=1.1, Na<=0.6) [RHS<=2]` | #16528, #16662 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16529 `Ba <- (Al<=0, Na<=1.2, Type<=4) [RHS<=2]` | #16533, #16599, #16679, #16826 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16602, #16603 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16535, #16538, #16541, #16642, #16646, #16647, #16749, #16754, #16807, #16808, #16811 | condizione ridondante × 11 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16633, #16635, #16637, #16706, #16752, #16753, #16755, #16781, #16784, #16786, #16787, #16814 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16537 `Ba <- (Ca<=3, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #16639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16694 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16542, #16665, #16713 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16543, #16544 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16548 `Ba <- (Al<=0.5, K<=1.2, Na<=1, Si<=0.5, Type<=3) [RHS<=2]` | #16628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16582, #16620, #16721, #16724 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16575 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #16550, #16627, #16710, #16782 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16655 `Ba <- (Al<=1, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #16551, #16552 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16664, #16680, #16707, #16709 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16563 `Ba <- (Al<=0.6, K<=1.2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16623 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16555 `Ba <- (Al<=0.2, K<=0.8, Na<=1.1, Si<=0.8, Type<=4) [RHS<=2]` | #16621, #16722 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16561 `Ba <- (Al<=0.4, K<=0.8, Na<=1.2, Si<=1.2, Type<=3) [RHS<=2]` | #16560, #16583 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16564, #16624, #16780 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16566 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569, #16631 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16570, #16661, #16698, #16772 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16716 `Ba <- (Ca<=4, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16572, #16580, #16675 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16765 `Ba <- (K<=0.1, Mg<=1.2, Type<=2) [RHS<=2]` | #16574, #16591, #16739, #16796 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16576 `Ba <- (Ca<=2, K<=0.7, Si<=0.7, Type<=4) [RHS<=2]` | #16711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16839 `Ba <- (Ca<=3, K<=0.2, Si<=1.2) [RHS<=2]` | #16577, #16617, #16730 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16817 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16672 `Ba <- (Ca<=3, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16605, #16818 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16825 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=2]` | #16581, #16632, #16763, #16778, #16805, #16831 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16701 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16693 `Ba <- (Al<=0.2, K<=1.2, Na<=0.7, Si<=0.7) [RHS<=2]` | #16589, #16695, #16696 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16651 `Ba <- (Al<=1, K<=0.7, Si<=1.2, Type<=1) [RHS<=2]` | #16594 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16681 `Ba <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=2]` | #16597, #16663, #16741, #16745, #16758, #16783, #16837 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16728 `Ba <- (K<=1.2, Si<=0.2, Type<=1) [RHS<=2]` | #16600 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16731 `Ba <- (K<=0.4, Si<=1.2, Type<=1) [RHS<=2]` | #16601, #16606, #16820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16750 `Ba <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=2]` | #16607, #16751, #16785 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16819 `Ba <- (K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16608, #16656, #16729, #16788, #16852 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16715, #16840 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16618 `Ba <- (K<=0.6, Na<=1.2, Si<=0.5) [RHS<=2]` | #16841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16764 `Ba <- (Al<=0.1, Ca<=3, K<=0.6, Si<=1.2) [RHS<=2]` | #16636 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16829 `Ba <- (Al<=0, Ca<=3, Type<=3) [RHS<=2]` | #16638, #16774, #16793 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16650 `Ba <- (Al<=0.2, K<=0, Type<=2) [RHS<=2]` | #16771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16654 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #16691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16685 `Ba <- (Al<=0.2, K<=0.6, Na<=1.2, Si<=1.2) [RHS<=2]` | #16658, #16689, #16762 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16660 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #16702, #16776 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16804, #16816 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16676 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #16677, #16683, #16692, #16761, #16799 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16797 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #16703, #16760, #16800 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16705 `Ba <- (K<=0.7, Na<=1.2, Si<=1.2, Type<=4) [RHS<=2]` | #16712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16733 `Ba <- (K<=0.7, Si<=0.2, Type<=4) [RHS<=2]` | #16714 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16795 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16847 `Ba <- (K<=0.1, Si<=1.2) [RHS<=2]` | #16849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16856 `Ba <- (Al<=0.1, ID<=3, Na<=1.2) [RHS<=1]` | #16989, #17227, #17336 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16860, #16883, #16899, #16940, #16974, #17265, #17330, #17412, #17416, #17417, #17464 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916, #17077 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17065 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #17232, #17305 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17247 `Ba <- (Al<=0.4, ID<=11, Na<=0.5, Si<=0.9) [RHS<=1]` | #16864, #16952, #16960, #17058, #17237, #17544, #17546 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16865, #16879, #16934, #16963, #16968, #17060, #17073, #17250, #17252, #17281, #17298, #17341, #17395, #17484 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16866, #16996 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17150 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Mg<=1, Si<=1.2) [RHS<=1]` | #16867, #16869, #17054, #17152 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17535 `Ba <- (Al<=0.7, ID<=10, K<=1.2, Si<=0.8) [RHS<=1]` | #16868, #17351 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17156, #17332, #17423, #17569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16880 `Ba <- (Ca<=2, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=1]` | #16956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17338 `Ba <- (Al<=1.2, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #16881, #16882, #17186, #17284, #17390, #17393, #17396 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16885, #16886, #16887, #16907, #16927, #16972, #17027, #17029, #17030, #17032, #17034, #17037, #17038, #17039, #17041, #17042, #17043, #17118, #17119, #17120, #17121, #17122, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17160, #17162, #17164, #17166, #17168, #17170, #17176, #17179, #17181, #17194, #17196, #17199, #17267, #17324, #17325, #17345, #17444, #17445, #17446, #17447, #17449, #17450, #17452, #17516, #17560 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #17531 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #16888, #17151, #17263, #17273 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17223, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083, #17347, #17419 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16948 `Ba <- (K<=0.1, Na<=1.2, Type<=0) [RHS<=1]` | #16898, #17014, #17453, #17500, #17502 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16900, #16987, #16994, #17389, #17536, #17537 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #16901, #16991 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16902, #17191, #17192, #17429 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #16903, #16920, #17271, #17471, #17552 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17205 `Ba <- (Al<=0.7, Ca<=1, Mg<=1.2, Si<=0.4) [RHS<=1]` | #16905, #17110, #17135, #17136, #17140, #17185, #17381 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #17004 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #17010 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #16909, #17112, #17209 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17082, #17090, #17218, #17331, #17581, #17582, #17583, #17584, #17591 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #17507 `Ba <- (Al<=0.3, Mg<=1, Si<=1.2, Type<=0) [RHS<=1]` | #16912, #17212, #17499 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17113 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.2) [RHS<=1]` | #16914, #17357, #17490 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16915 `Ba <- (Al<=0.8, Ca<=3, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #17589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17044, #17314, #17320 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #16922, #17269, #17311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16923, #16926, #17002, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17315 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16924, #16941, #16943, #17270, #17468, #17469 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17009, #17312 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17340 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17283, #17286, #17384, #17391, #17392, #17394, #17526, #17547, #17548 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #16930, #17055, #17062, #17538 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #16982, #17539 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #16935, #17193, #17254, #17485 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16993, #17187, #17211, #17282, #17342, #17530, #17542 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #17588 `Ba <- (Al<=1, K<=0.8, Mg<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17079, #17080, #17084, #17098, #17100, #17102, #17114, #17586 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16939 `Ba <- (Al<=0.4, K<=1.2, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #17045, #17051 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17003, #17008, #17481, #17553, #17554 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17317 `Ba <- (Al<=1.2, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #16944, #16973, #17146, #17184 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17231 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #17053, #17235, #17543 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16953 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #16990, #17228, #17233 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #16955, #17052, #17229, #17234, #17454 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16957, #17245 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17243, #17337 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #16961, #16962, #17246, #17339 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #16967, #17059, #17072, #17230, #17285, #17455 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #16969, #17348, #17398 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #16976, #17189, #17306, #17489 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17190 `Ba <- (ID<=9, K<=1.2, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #16977, #16983 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16986 `Ba <- (Al<=1, ID<=10, K<=0.8, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16984, #16985, #17388 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17262 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #16981, #16995, #17479 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16988, #17514 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #16997, #17071, #17239, #17249, #17525 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #16998 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16999 `Ba <- (Al<=0.1, ID<=12, Si<=1.2, Type<=0) [RHS<=1]` | #17528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17000 `Ba <- (Al<=1.2, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #17001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17343, #17418 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17011 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #17006, #17007, #17104 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17208 `Ba <- (Al<=0.2, Ca<=2, Mg<=1.2, Si<=0.2) [RHS<=1]` | #17012, #17142, #17509, #17555, #17567 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17018 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #17183, #17462 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17020 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #17022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17318 `Ba <- (Al<=0.4, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=1]` | #17021, #17145, #17215 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17561 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17025, #17033, #17035, #17036, #17116, #17562, #17563 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17327 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #17040, #17159, #17161, #17163, #17165, #17167, #17169, #17173, #17178, #17180, #17182, #17195, #17198, #17266, #17268, #17300, #17301, #17302, #17358, #17359, #17360, #17361, #17362, #17363, #17364, #17365, #17366, #17367, #17368, #17369, #17371, #17372, #17373, #17375, #17377, #17378, #17379, #17380, #17420, #17421, #17451, #17457, #17458, #17459, #17465, #17466, #17467, #17472, #17497 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17506 `Ba <- (Al<=0.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #17046 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17050 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17061 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5, Si<=1.2) [RHS<=1]` | #17549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17480 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #17068, #17224, #17226, #17578 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17069, #17303, #17487, #17545 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17503 `Ba <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17088, #17106 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17328 `Ba <- (K<=1.2, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #17085, #17580 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17587 `Ba <- (Al<=1, K<=1.2, Mg<=0.3, Si<=1, Type<=0) [RHS<=1]` | #17087, #17101 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17155 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #17091, #17092, #17111, #17141, #17144, #17313, #17334, #17386, #17422, #17510, #17565 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17108 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17148, #17272, #17478, #17534 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #17219, #17527 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17207, #17353, #17460, #17496 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17255, #17522 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17240 `Ba <- (Al<=0.8, ID<=8, Na<=0.5, Si<=0.8) [RHS<=1]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #17253 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17256 `Ba <- (Al<=0.3, Ca<=3, ID<=10, Si<=1.2) [RHS<=1]` | #17524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #17520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17576, #17577 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17383 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #17435 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17409 `Ba <- (Al<=0.7, ID<=1, Si<=1.2) [RHS<=1]` | #17521 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17410 `Ba <- (ID<=8, K<=0.1, Mg<=1.2) [RHS<=1]` | #17475, #17513 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17442 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1.2) [RHS<=1]` | #17494, #17517 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17533 `Ba <- (Al<=0.1, Ca<=1, ID<=12, K<=0.2) [RHS<=1]` | #17551 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17607 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #17596, #17597, #17598, #17599, #17612, #17617, #17620, #17652, #17665, #17666, #17667, #17670, #17671, #17672, #17689, #17690, #17692, #17693, #17694, #17695, #17696, #17697, #17730, #17731, #17732, #17734, #17735, #17743, #17750, #17786, #17787, #17788, #17797, #17805, #17806, #17807, #17810, #17856, #17868, #17869, #17870, #17873, #17883 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17744 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.2) [RHS<=0]` | #17611, #17746, #17747, #17759 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716, #17828, #17830 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17619 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #17707, #17834, #17841 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17634, #17635, #17843, #17890 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17650, #17704, #17879 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17668, #17733, #17855, #17863 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17687, #17783, #17852, #17853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17711 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #17718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17898 `Fe <- (Ba<=12) [RHS<=1]` | #17892, #17893, #17894, #17895, #17896, #17897, #17900 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #18061 `Fe <- (ID<=12, K<=0.1) [RHS<=0]` | #17902, #17982, #17991, #18015, #18016, #18139, #18141 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #17906, #17952, #18009, #18017, #18062, #18165 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18079 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #17904, #17953, #18018 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164, #18168 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17909, #17910, #17914, #17927, #17940, #17944, #17945, #17954, #17962, #17976, #17978, #17987, #18003, #18022, #18031, #18043, #18060, #18107, #18115, #18130, #18133, #18134, #18136, #18147, #18148, #18149 | condizione ridondante × 26 |
| RHS=Fe, soglia 0 | #17946 `Fe <- (Al<=0.4, Mg<=1.2, Si<=0.2) [RHS<=0]` | #17911, #17928, #17941 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17912 `Fe <- (Al<=1.2, Na<=0.3, Si<=0.2) [RHS<=0]` | #17999, #18153 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17913, #17979, #17997, #18117 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17915 `Fe <- (Al<=1.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #17996, #18152 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18090, #18113, #18140 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17967, #17980, #18004, #18032, #18036, #18082, #18099 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #18065 `Fe <- (Na<=0.4, Si<=0.1) [RHS<=0]` | #17919, #17930, #17942, #17947, #18000, #18131 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #17929, #18132 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17921, #17925, #17943, #17974, #18005, #18019, #18020, #18021, #18041, #18054, #18104 | condizione ridondante × 11 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #17951, #17958, #18047, #18057, #18093, #18095, #18127 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931, #17949, #17960, #17968, #17969, #17971, #17993, #17994, #17995, #18014, #18024, #18025, #18026, #18085, #18103, #18112, #18124, #18144, #18145 | condizione ridondante × 15; sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #17932, #17933, #17955, #17963, #17965, #17977, #17985, #18006, #18105, #18111, #18116, #18146, #18155 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17986 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #17935, #18087, #18109, #18137 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18064 `Fe <- (K<=0, Na<=0.1) [RHS<=0]` | #17936 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17948, #17988, #17989, #18013, #18039, #18059, #18069, #18097, #18106, #18108, #18138 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18051 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #17956, #17957, #17970, #18045, #18049, #18077, #18086, #18122, #18123, #18126, #18128, #18143, #18173 | condizione ridondante × 10; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17961, #17972, #18023, #18046, #18071, #18073, #18142 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18075, #18083 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081, #18084, #18172 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18012 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #17992, #18030, #18063, #18101, #18163 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18037, #18053 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18007 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #18070 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18011 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #18055, #18080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18091 `Fe <- (ID<=4, Mg<=0.7, Na<=1.2) [RHS<=0]` | #18027, #18028, #18118, #18119, #18120, #18121 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089, #18159, #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18042, #18044, #18052, #18067, #18129, #18135, #18157 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18166 `Fe <- (ID<=9, Na<=0.3, Si<=1.2) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #18184 `Type <- (Ba<=12) [RHS<=6]` | #18177, #18179, #18180, #18181, #18182, #18183 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #18188 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #18186, #18195, #18197 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18213, #18216 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #18297 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #18235, #18238, #18244, #18251, #18262, #18263, #18264, #18280, #18286, #18287, #18288, #18290, #18291, #18298 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18350, #18419 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18308 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #18335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18309, #18314, #18409, #18434, #18454 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18431 `Type <- (Ca<=2, ID<=7, Na<=0.5) [RHS<=1]` | #18310, #18329, #18336, #18344, #18455 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #18432 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #18311, #18330, #18345, #18446 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18433 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #18312, #18331, #18339, #18361, #18371, #18443, #18444 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18313, #18328, #18340, #18404, #18425, #18430 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18315 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #18320, #18372 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18347, #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18321, #18417, #18440, #18442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18319 `Type <- (Al<=0.1, ID<=6, Na<=1.2) [RHS<=1]` | #18376, #18398 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18357 `Type <- (Ca<=1, ID<=3, K<=0.3) [RHS<=1]` | #18324, #18327, #18332, #18346, #18352 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416, #18441 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18360, #18366, #18368, #18394 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18385 `Type <- (ID<=1, K<=1.2) [RHS<=1]` | #18341, #18364, #18406, #18420 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18383 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #18343 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18351, #18381 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18411 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #18353, #18412 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18393, #18396 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18448 `Type <- (ID<=9, Na<=0.2, Si<=0.3) [RHS<=1]` | #18359, #18367, #18438 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18424 `Type <- (ID<=12, K<=1, Mg<=1.2) [RHS<=1]` | #18362, #18380, #18423, #18456 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18373 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #18392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18375 `Type <- (Al<=0.2, ID<=12, K<=0, Na<=0.7) [RHS<=1]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18377 `Type <- (Al<=0.1, ID<=12, K<=0, Na<=1.2) [RHS<=1]` | #18388, #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18402 `Type <- (Al<=0.4, ID<=12, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #18399, #18400, #18401 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #18449 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #18410, #18426, #18437, #18439, #18450 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18413 `Type <- (Al<=0.5, ID<=12, Si<=0) [RHS<=1]` | #18453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18428 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18427, #18429, #18445 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18610, #18629, #18638, #18712, #18738 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18628 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #18461, #18739 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18714 `Type <- (ID<=3, Na<=0.2, Si<=1) [RHS<=0]` | #18463, #18630, #18740 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18715 `Type <- (ID<=5, Na<=0.1, Si<=0.7) [RHS<=0]` | #18464, #18631, #18741 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18465 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #18513, #18521, #18695, #18697 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18613, #18633, #18639, #18717, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18523 `Type <- (ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #18468, #18510, #18524, #18535, #18607, #18609, #18614, #18684, #18686 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18516 `Type <- (Al<=0, ID<=7, K<=0, Na<=1.2) [RHS<=0]` | #18469, #18517, #18518, #18543, #18546, #18552, #18553, #18558, #18559, #18560, #18562, #18565, #18571, #18608, #18617, #18620, #18623, #18699, #18703, #18720, #18725 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471, #18484, #18493, #18501, #18594, #18685 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18696 `Type <- (Al<=0, ID<=7, K<=0.4, Si<=0.1) [RHS<=0]` | #18472, #18563, #18568, #18572, #18641, #18737 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18483 `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=1) [RHS<=0]` | #18475, #18500, #18599 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18477 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #18508, #18580, #18733 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18716 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #18478, #18486, #18504, #18600 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18485 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #18491, #18492, #18595 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18721 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #18494, #18542, #18547 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18495 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #18544, #18549, #18550, #18561, #18604, #18605, #18606, #18677, #18679 | condizione ridondante × 9 |
| RHS=Type, soglia 0 | #18648 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #18496, #18579, #18626, #18704, #18723 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18499, #18726, #18727 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18498 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18514, #18532, #18534, #18555, #18566, #18618, #18619, #18658, #18660, #18687, #18688 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18502 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.2) [RHS<=0]` | #18503, #18582, #18693 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18506 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #18522, #18537, #18574, #18576, #18651, #18652, #18664, #18700, #18702, #18745, #18746 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18719 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #18507, #18680 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18706 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #18511, #18512, #18529, #18705, #18730 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18718 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18525 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #18526, #18622, #18624, #18689, #18690, #18691, #18692 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18577 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #18530, #18539, #18540, #18541 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18635 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #18531, #18621, #18657, #18701 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18683 `Type <- (ID<=10, K<=0, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=0]` | #18538, #18665 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18722 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #18548, #18554, #18581, #18616, #18724, #18728 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Type, soglia 0 | #18556 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #18557, #18564, #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18573 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #18663, #18713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18729 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #18625, #18732 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18647, #18710, #18731 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18634 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #18656, #18694 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18650 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #18659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 18178 | `Type <- (Na<=1.2) [RHS<=6]` | 941 |
| 18181 | `Type <- (K<=1.2) [RHS<=6]` | 1116 |

Copertura: Cov(A→B) = 88.68%, Cov(B→A) = 75.05%; il minimo è 75.05%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 11351 regole riduce il termine quadratico di circa **2.7 volte** ((18747/11351)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 8553 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_5/soglia_12/rfd_potate_glass_22_5_soglia_12.csv`
