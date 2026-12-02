# Potatura semantica delle RFD — glass_86_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_86_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 9171 |
| RFD rimosse | 9576 |
| Riduzione | 51.1% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 9171 |
| Cluster con più di una RFD | 2514 |
| Cluster da una sola RFD | 6657 |
| RFD con donor set vuoto (non fuse) | 5403 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.18x |

## Lettura del risultato

La riduzione è 51.1% (9576 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2514 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=1. Cluster di 8 regole; rappresentante scelta: #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7488 | `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | 5 | 440 | 0.2478 | 0.0272 | sbilanciata (somma distanze 0.2478 contro 0.2036) |
| 7489 | `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | 5 | 441 | 0.2036 | 0.0000 | **rappresentante** |
| 7551 | `K <- (Al<=0.9, Ba<=0, Ca<=5, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | 6 | 422 | 0.2039 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #7551 ha 6 attributi LHS contro 5 di #7489, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 17 regole; rappresentante scelta: #9186 `K <- (Ba<=0, Na<=1.1, Si<=0, Type<=2) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8865 | `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | 4 | 6 | 1.0667 | 0.0000 | sbilanciata (somma distanze 1.0667 contro 0.4000) |
| 9184 | `K <- (Ba<=0, Na<=0.8, Si<=0, Type<=3) [RHS<=0.6]` | 4 | 4 | 3.0000 | 0.2000 | sbilanciata (somma distanze 3.0000 contro 0.4000) |
| 9186 | `K <- (Ba<=0, Na<=1.1, Si<=0, Type<=2) [RHS<=0.6]` | 4 | 5 | 0.4000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #9186 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #9184 (3.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #229 `Na <- (Al<=0.1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #13, #30, #43, #231 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #21, #105, #124, #230, #233, #253 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #62 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #28 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #106, #259 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #114, #118, #130, #235 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #45, #133, #135, #232, #236, #240, #242, #256, #258 | condizione ridondante × 10 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #38 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #117, #245 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #63, #141, #282 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #41, #47, #113, #122, #244, #278 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #42 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #126, #208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #46, #200, #209, #210, #277 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #55 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #61, #214 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #134 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #64, #116, #246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #79 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #132 `Na <- (Ca<=2, ID<=1, K<=0.1, Si<=1) [RHS<=1.2]` | #225, #243, #293 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #193, #267, #269, #270, #284, #286, #289 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #206, #260, #261, #281 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #234, #280 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #299, #344, #355, #356, #373 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #296, #345, #378 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #341, #374, #380, #383, #384 | condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #304, #311, #314, #315, #318, #322, #326, #336, #386, #396 | condizione ridondante × 10 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #367 `Na <- (Al<=0.3, Ca<=3, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #368, #403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #371 `Na <- (Al<=0.4, Ca<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #404, #405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #381 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #399 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #430, #435, #447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #422 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #494, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #500 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #478, #484, #495, #498 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #725 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #706, #712, #713, #714, #728, #729, #730, #731, #747, #755, #758, #780, #789, #790, #791, #794, #797, #807 | condizione ridondante × 18 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #707, #753, #754 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #739 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #752, #756, #779, #788, #792, #795, #799 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #748 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #781, #785, #786, #804 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #766, #767, #768, #769, #773, #774, #777, #778, #783 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.2 | #764 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4) [RHS<=1.2]` | #751 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #793 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=1.2]` | #759, #798 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #822 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #810, #813, #814, #815, #836, #837, #839, #842, #848, #870, #872, #873, #874, #890, #896 | condizione ridondante × 15 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #832 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #863 `Mg <- (Al<=0.6, Ca<=4, ID<=2, Na<=0.2) [RHS<=1.1]` | #833, #867 | sbilanciata × 2 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #916 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #859, #860 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #879 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, K<=0.2, Na<=0.3, Si<=0.8, Type<=4) [RHS<=1.1]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1009 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #922, #923, #986, #991, #1072 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #1030 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #927, #929, #945, #969, #974, #1073, #1101, #1102, #1115 | condizione ridondante × 9 |
| RHS=Mg, soglia 1 | #942 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #963, #965, #985, #987, #992, #1053 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #977 `Mg <- (Al<=0.5, Ca<=0, K<=0.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #978, #981, #1010, #1011, #1026, #1027, #1045, #1046, #1048, #1060 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #997 `Mg <- (Al<=0.6, Ca<=4, ID<=1, Na<=0.7) [RHS<=1]` | #1001, #1013, #1064 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1015 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1116 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #1016, #1017, #1018, #1021, #1024, #1070, #1079, #1080, #1087 | condizione ridondante × 9 |
| RHS=Mg, soglia 1 | #1078 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=1]` | #1025 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1067 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #1111 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1353 `Mg <- (Al<=0.4, Ca<=0, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1121, #1146, #1148, #1163, #1252, #1254, #1255, #1260, #1262, #1266, #1355, #1356, #1357, #1366, #1371, #1373, #1425, #1427 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.9 | #1151 `Mg <- (Al<=0, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1125, #1132, #1134, #1160, #1166, #1232, #1279, #1289, #1344, #1345, #1347, #1375, #1376, #1379, #1382, #1383 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1351 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=1, Si<=0.4) [RHS<=0.9]` | #1141, #1142, #1143, #1144, #1249, #1251, #1264, #1265, #1362, #1430 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1248 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #1145, #1250 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1203 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1204 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1206 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1216 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1217 `Mg <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1319, #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1339 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1218 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1219 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1221 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1223, #1424 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #1231 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #1237, #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1413 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #1241, #1414 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1311 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1312 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1321 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1313 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1314 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1316 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1334 `Mg <- (Ca<=1, ID<=12, K<=0, Na<=0.2, Si<=0.2, Type<=1) [RHS<=0.9]` | #1335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1596 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1444, #1590, #1632 | sbilanciata × 3 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1595, #1630, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #1462 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #1484, #1492, #1495, #1511, #1512 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.8 | #1464 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #1496 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1506 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1467, #1623 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1656 `Mg <- (Al<=0.1, ID<=1, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #1489 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1654 `Mg <- (Al<=0.5, ID<=1, Na<=1.2, Si<=0.7) [RHS<=0.8]` | #1518, #1566, #1570, #1575, #1655 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1646 `Mg <- (Ba<=0, Ca<=0, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1535, #1536 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1569 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #1626, #1639, #1642, #1643 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1696, #1703 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1785, #1788 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1710 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1784 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1717 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #1748, #1758, #1787 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1740 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771, #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017, #2044 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1965 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #1902, #1915, #1941, #1948, #1949, #1951 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2034 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #2023, #2026 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #2118 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2086, #2119 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2215 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2157, #2196, #2197, #2216 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2213 `Mg <- (Al<=0.1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #2202, #2203 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2208 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2232, #2233 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2418 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #2410, #2411, #2414, #2425, #2429, #2443, #2458, #2460, #2461, #2463, #2488, #2492, #2511 | condizione ridondante × 13 |
| RHS=Al, soglia 1.2 | #2419 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #2453 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2427 `Al <- (Ba<=0, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2420, #2471, #2473, #2487, #2499, #2509, #2515 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2477, #2502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2504 `Al <- (Ca<=3, ID<=4, Na<=0.3, Type<=1) [RHS<=1.2]` | #2422, #2470 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2508, #2510, #2512 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2428, #2464, #2469, #2503, #2514 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2430, #2462, #2490 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2431, #2434, #2436, #2440, #2441, #2444, #2445, #2457, #2459, #2489 | condizione ridondante × 10 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2433, #2493, #2496, #2527 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2482 `Al <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.2]` | #2435 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2468 `Al <- (K<=1.2, Na<=0.1, Type<=0) [RHS<=1.2]` | #2437, #2480, #2533 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2486, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2474, #2484, #2506, #2532 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2517, #2519 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2485, #2518 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2476, #2529 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2520 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2621, #2648, #2682, #2695 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2536, #2572, #2582, #2647, #2665, #2698 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2537, #2541, #2545, #2547, #2549, #2551, #2569, #2575, #2583, #2593, #2594, #2595, #2600, #2601, #2603, #2615, #2622, #2623, #2660, #2701, #2702, #2713, #2718 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2538, #2544 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2711 `Al <- (Ba<=0, Ca<=1, K<=0.1, Na<=1, Si<=0.3) [RHS<=1.1]` | #2540, #2717 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2635 `Al <- (Ca<=1, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2548, #2550, #2570, #2571, #2602, #2617, #2618, #2677, #2678, #2679 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667, #2689, #2707, #2724 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #2556 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2668, #2669, #2690 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2568, #2628, #2673, #2692, #2700, #2703, #2710 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2651 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #2561, #2649, #2726 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2671 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.6) [RHS<=1.1]` | #2562, #2607, #2653, #2655, #2657, #2670, #2719 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2696 `Al <- (Mg<=1.2, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #2564, #2574, #2590, #2627, #2663, #2666, #2694 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2580 `Al <- (ID<=12, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2565, #2616, #2632, #2699, #2708 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2650, #2709, #2727 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2646, #2683, #2728 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2737 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2659, #2661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2612 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2577, #2640, #2681, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2578 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #2613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2585 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2589 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #2597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2605, #2684 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2611 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #2733, #2735 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2629 `Al <- (Ba<=0, ID<=12, K<=1.2, Mg<=0, Na<=0.3) [RHS<=1.1]` | #2644, #2706 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2631 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #2630, #2645 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2697, #2730 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2704 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2739 `Al <- (Ba<=1, ID<=6, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2952, #2958, #2968, #2985 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2967 `Al <- (Ca<=2, ID<=3, Si<=0.4, Type<=1) [RHS<=1]` | #2740, #2794, #2861, #2984, #3001 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #2986 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2741, #2838, #2894 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3006 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2802, #2837, #2842, #2868, #2927, #2941 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2859, #2926, #2940 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2745, #2797, #2884, #2890, #2938, #3005 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2790, #2805, #2845, #2852, #2857, #2858, #2866, #2922, #2947, #2949 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2751, #2771, #2849, #2903 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2752 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #2803, #2809 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2800 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #2754, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755, #2885, #2937 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2916 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2936 `Al <- (ID<=8, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2757, #2889, #2917, #2970, #3022 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2779, #2784, #2911, #2912, #2931 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2777 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2767 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #2976 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2982 `Al <- (Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #2768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821, #2888 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2829 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #2774, #2804, #2973 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2873, #2990 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2785 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.1) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900, #2995 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2791, #2792, #2823, #2915 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #3000 `Al <- (Ba<=1, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2793, #2796, #2822, #2831, #2844, #2853, #2855, #2893, #2897, #2919, #2950, #2959, #2972, #3003 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Al, soglia 1 | #2963 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #2795, #2833, #2840, #2962, #3002, #3007, #3010 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2799 `Al <- (Ca<=1, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #2865 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2836, #2841, #2867, #2882, #2925, #2939, #2997 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2807 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2851, #2948 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2812 `Al <- (Ca<=0, ID<=12, Si<=0.6) [RHS<=1]` | #2988, #3025 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2832 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #2839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2834 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1]` | #2924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965, #3009 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #3008 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #2843 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2848 `Al <- (Ca<=2, K<=0.4, Na<=0, Si<=1.1, Type<=4) [RHS<=1]` | #2902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2935, #2992, #2994 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #2896 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #2898, #2920 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004, #3023 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2961 `Al <- (ID<=6, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=1]` | #2964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3250 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #3027, #3186, #3251, #3395 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3064, #3166, #3172, #3188, #3253, #3396 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3029, #3066, #3171, #3272, #3276, #3290, #3295, #3379, #3403 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3033, #3176, #3182, #3239, #3333, #3334, #3340 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3034 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3190, #3336 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3181 `Al <- (Ca<=1, ID<=12, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3035, #3047, #3113, #3114, #3178, #3192, #3204, #3262, #3311, #3335, #3371 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Al, soglia 0.9 | #3146 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #3036, #3037, #3128, #3163, #3177, #3254, #3255, #3256, #3257, #3258, #3259, #3301, #3313, #3375, #3397, #3398, #3399, #3400, #3401 | condizione ridondante × 19 |
| RHS=Al, soglia 0.9 | #3432 `Al <- (ID<=9, Na<=0.1, Si<=1) [RHS<=0.9]` | #3038, #3233 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3193, #3237, #3243, #3338 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3346 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #3042, #3445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3045, #3046, #3112 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3048 `Al <- (Ca<=2, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3060, #3115 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3051, #3085, #3207, #3283 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3080, #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3345 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3312 `Al <- (Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3058, #3314 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3173 `Al <- (ID<=7, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059, #3198, #3274 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3264 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #3061, #3315 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3063 `Al <- (ID<=2, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3164 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3120, #3123, #3299, #3305, #3378 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238, #3331 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3071, #3083, #3089, #3119, #3156, #3209, #3341, #3368, #3391, #3392 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3073 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3388 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3081, #3281 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3082 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3145 `Al <- (Ca<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3087, #3246, #3430 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3090 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #3439 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3091, #3092, #3093, #3094, #3096, #3099, #3111, #3136, #3137, #3138, #3199, #3288, #3386 | condizione ridondante × 13 |
| RHS=Al, soglia 0.9 | #3124 `Al <- (Ca<=1, ID<=12, K<=0, Si<=0.3) [RHS<=0.9]` | #3106, #3159, #3366 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3125, #3286, #3320, #3350 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3278 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3121, #3307 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3344, #3347, #3408, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #3442 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #3129, #3225, #3230, #3423 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202, #3417 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3418 `Al <- (Ba<=1, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3131, #3197, #3358, #3360 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3134 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3135, #3139, #3140, #3180, #3219, #3252, #3303 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3212 `Al <- (Ca<=1, ID<=10, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3141, #3203, #3277, #3302, #3317 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3419 `Al <- (ID<=12, Mg<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213, #3293, #3404 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3214, #3304 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3157 `Al <- (Ca<=1, K<=0, Mg<=1.2, Si<=0.2) [RHS<=0.9]` | #3221, #3438 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3165 `Al <- (ID<=7, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3196, #3372, #3373, #3374 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3175 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3167, #3168, #3170, #3270 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3194, #3195, #3267, #3268 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #3339 `Al <- (Ba<=1, ID<=12, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3179, #3183, #3185, #3191, #3263, #3265, #3337, #3446 | sbilanciata × 8 |
| RHS=Al, soglia 0.9 | #3184 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3229, #3324 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3189, #3332 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3218 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #3413 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3242, #3356 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3420, #3424 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3308, #3447 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3261, #3273, #3319, #3323 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3306 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3357 `Al <- (ID<=8, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=0.9]` | #3359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3381 `Al <- (Ca<=2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3465 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3450, #3451, #3453, #3472, #3534, #3572, #3588, #3604 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3459, #3460, #3462, #3463, #3469, #3473, #3584, #3600, #3636, #3657, #3712, #3713, #3714, #3754 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3493, #3599, #3711, #3726 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3466 `Al <- (Ca<=0, ID<=12, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3481, #3483 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3598, #3617, #3747 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3476 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #3524, #3563, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3477 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #3482, #3511, #3527, #3571, #3587, #3602, #3719 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3658 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #3478, #3701, #3720 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3512, #3528, #3542, #3696 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3601, #3606, #3705, #3725 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3490, #3492, #3495, #3561 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3509, #3525, #3591 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3510, #3526, #3592, #3671, #3724 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3497, #3513, #3515, #3531, #3560, #3593, #3595 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3491, #3514, #3516, #3530, #3532, #3533, #3562, #3594, #3596 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3494 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #3535, #3576, #3589, #3717 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3498 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3704 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3500, #3723, #3730 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3667 `Al <- (ID<=12, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3501, #3668, #3731 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3694 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #3507, #3517, #3520, #3565, #3566, #3569, #3642, #3645, #3746 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #3521 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3558, #3583, #3590, #3718 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3618, #3659, #3687, #3699, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3549 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #3674 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3666 `Al <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3564, #3629, #3656, #3727, #3736 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3611, #3641 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3627, #3664, #3734, #3748 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3737 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3707 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3672, #3703, #3706, #3709, #3728 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3684 `Al <- (Ba<=0, ID<=1, K<=0.4, Si<=0.6, Type<=0) [RHS<=0.8]` | #3700, #3710 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3766, #3774, #3785, #3960, #3976, #4007, #4014 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #4074 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #3767, #3963, #3965 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #4077, #4099 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3777 `Al <- (ID<=1, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3874, #3959 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3864 `Al <- (Ba<=0, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.7]` | #3791, #3792, #3865 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3809 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #3793, #3821, #3857, #3866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3795, #3805, #3807, #3808, #3820, #3859, #3861, #3971, #4012, #4058 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #3798 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #3803, #3806, #3837, #3839, #3855, #3888, #3900, #3901, #3929, #3946, #3947, #3951, #3986, #4011, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3944, #3950, #3983, #4098 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3813, #3814, #3882, #3895, #3908, #3941, #4034, #4071 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #3832, #4020, #4038, #4053, #4085, #4094 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3892, #3972, #4046, #4049, #4090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3911, #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4091 `Al <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3827, #3921, #4048 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3828 `Al <- (Ca<=0, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #3830, #3831, #3898, #3962, #3966, #3968 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4040 `Al <- (ID<=9, K<=0.3, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3833, #3924, #3995, #4044, #4088 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3844, #3883, #3884, #3886, #3938, #3952, #3990, #3994, #4003, #4031, #4042, #4057 | condizione ridondante × 11; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3843, #3876, #3880, #3897, #3939, #3948, #3987, #3999, #4035 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4052 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3845 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3878 `Al <- (ID<=8, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3856, #3894, #3903, #3904, #3925, #3974, #4056 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3922 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3860, #3862 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3869 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3916 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4037 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3881, #3907, #3964 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3905, #3906, #3975 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3887 `Al <- (ID<=7, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #4015, #4055 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3890 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3913, #3970 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4050 `Al <- (ID<=2, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=0.7]` | #3893 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4089 `Al <- (Ba<=0, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3918, #3997 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3919 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3988 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #3957, #3992, #4060, #4075 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3991 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3993 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4021 `Al <- (ID<=3, K<=1.2, Na<=0) [RHS<=0.7]` | #4092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4100, #4101, #4103, #4109 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4188 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=1) [RHS<=0.6]` | #4107, #4116, #4117, #4193, #4196, #4201, #4214, #4215, #4246, #4345, #4346, #4402, #4457 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.6 | #4163 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4110 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4125, #4130, #4157, #4297, #4439 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4127, #4129, #4159, #4261, #4296 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4169, #4190, #4194, #4317, #4322, #4399, #4427, #4469, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4289 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4138, #4139, #4291, #4381, #4405, #4406 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4151, #4383, #4391, #4408, #4413 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4143 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #4366, #4425, #4440 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4144 `Al <- (Ca<=0, ID<=5, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4146, #4147, #4149, #4182, #4207, #4360, #4361, #4364, #4379 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4202 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4307 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #4179, #4308, #4334 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4181, #4310, #4315, #4339, #4458 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4183 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4184, #4305, #4343 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4217 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4185, #4230, #4231, #4235, #4241, #4245, #4250, #4311, #4314, #4336, #4341, #4348, #4349, #4350, #4353, #4354, #4358, #4359, #4365, #4372, #4422, #4459, #4462 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4237 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4186, #4266, #4344, #4367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4187 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #4337, #4338 | sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4197, #4446, #4447 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4198 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4199, #4213 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4232 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #4238, #4362, #4370 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4233 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4268 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4234 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #4240, #4316 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4239 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #4267 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4244 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #4306, #4429 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4247 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4363 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4260 `Al <- (ID<=2, K<=1.2, Na<=0) [RHS<=0.6]` | #4464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4303 `Al <- (Ba<=0, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4352, #4460 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4437 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #4304 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4355 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4416 `Al <- (Ba<=0, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4551 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #4493, #4494, #4561, #4562, #4577, #4588, #4616, #4644, #4645, #4656, #4658, #4675, #4676, #4678, #4689, #4714, #4716, #4768, #4769, #4777 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4505 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #4513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4731 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4729 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4531, #4702, #4708 | sbilanciata × 3 |
| RHS=Al, soglia 0.5 | #4541 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #4703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4592 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #4607, #4611, #4612, #4615, #4617, #4625, #4672, #4673, #4688, #4744, #4767, #4771 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4733 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4610 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4665 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=0.5]` | #4680, #4684, #4786 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4670, #4693, #4742, #4754 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4846 `Al <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.1) [RHS<=0.4]` | #4889, #4891, #4898, #4955 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #4905 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5126 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5227 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5277 `Si <- (Al<=0.1, Ca<=0, ID<=3, Na<=1.2) [RHS<=1.2]` | #5127, #5178, #5215, #5279, #5281, #5282, #5284, #5310, #5346, #5528, #5529, #5530 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #5493 `Si <- (Al<=0.6, Ca<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5128 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5335 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #5129, #5381 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5518 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5131, #5470 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5133 `Si <- (Ca<=3, ID<=12, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5196, #5300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5201, #5304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5135, #5301, #5305, #5360, #5391, #5397, #5526 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5247, #5337, #5395 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5265 `Si <- (Al<=0.7, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5137, #5425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5138 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5142, #5179, #5375, #5378, #5379, #5383 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.2 | #5311 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5139, #5428, #5431, #5494 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5165 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #5141, #5167 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5334 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #5146, #5181, #5374, #5429, #5491 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5147 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #5149, #5341, #5358, #5363, #5364 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5343, #5359, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5531 `Si <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #5155, #5533 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5156, #5458 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5342 `Si <- (Al<=0.2, Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.2]` | #5159, #5324 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5426 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.2) [RHS<=1.2]` | #5160 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5376 `Si <- (Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6, Type<=1) [RHS<=1.2]` | #5169, #5454, #5465 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5170, #5171, #5436, #5476, #5519 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5174 `Si <- (Al<=1.2, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5312 `Si <- (Al<=0.1, Ca<=0, Na<=0.3, Type<=4) [RHS<=1.2]` | #5182, #5184, #5430 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5190, #5308 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5193 `Si <- (Ca<=0, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5230, #5231, #5243, #5299, #5309, #5328, #5351, #5352, #5353, #5389, #5451, #5452, #5486, #5505, #5535 | condizione ridondante × 15 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5317, #5362 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5508 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #5202, #5280, #5510, #5511, #5516 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5203 `Si <- (Al<=0, ID<=4, Mg<=0.5, Na<=1.2) [RHS<=1.2]` | #5204, #5205, #5512, #5513 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5211, #5212, #5266, #5270, #5386 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5217 `Si <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.2, Na<=0.5, Type<=3) [RHS<=1.2]` | #5223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5313 `Si <- (Al<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=1.2]` | #5221 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5268 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5222, #5413 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5380 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=1) [RHS<=1.2]` | #5228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5234 `Si <- (Ba<=0, K<=0, Na<=0, Type<=4) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5368 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0, Na<=0.5) [RHS<=1.2]` | #5237, #5392, #5449, #5507 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5440 `Si <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5239, #5438 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5520 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5468, #5469 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5296 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5248, #5295, #5302, #5303, #5340 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5249 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5461 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5540 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #5250, #5276, #5338, #5347, #5527 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5259 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5267 `Si <- (Al<=0.5, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5517 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #5286, #5367, #5447, #5464, #5489 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5446 `Si <- (Al<=0.3, Ba<=2, ID<=2, K<=0.5, Mg<=0.1, Na<=1.1) [RHS<=1.2]` | #5287, #5448, #5463 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5437 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #5323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5325 `Si <- (Al<=0.7, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1.2]` | #5388, #5450 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5344 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5354 `Si <- (K<=0, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5377 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5467 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5384 `Si <- (K<=0.1, Mg<=1.2, Na<=0, Type<=3) [RHS<=1.2]` | #5471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5385 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5411, #5415 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5398 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5462 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5405, #5407 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5422 `Si <- (ID<=5, K<=0.7, Na<=0) [RHS<=1.2]` | #5509, #5541, #5542, #5543 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5506 `Si <- (Al<=0.4, Ca<=0, Fe<=0, K<=0.2, Na<=0.3) [RHS<=1.2]` | #5453 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5544 `Si <- (Al<=0, ID<=3, Na<=1.2) [RHS<=1.1]` | #5622, #5623, #5628, #5684, #5685, #5689, #5730, #5738, #5765 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5545 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #5754 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5547 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1.1]` | #5548, #5549, #5550, #5556, #5606, #5610, #5663, #5664, #5669, #5674, #5831, #5832, #5833, #5839, #5840, #5841 | a parità di distanza, si tiene la prima nell'ordine del file × 15; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5552 `Si <- (Al<=0.3, Ca<=1, Mg<=1.2, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5634 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #5553, #5638, #5696, #5715, #5716, #5807 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5571 `Si <- (Ca<=0, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=1.1]` | #5555, #5573, #5631, #5697, #5700, #5751, #5756, #5780, #5781, #5783 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5761 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5718, #5760 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5639, #5847 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640, #5706, #5846 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5850 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5828 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5708 `Si <- (K<=0, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.1]` | #5565, #5670, #5705, #5711, #5721, #5750, #5852 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5625 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5569, #5588, #5690, #5791 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5710 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #5570, #5726 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5590, #5732 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5584, #5591, #5592, #5598, #5735 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5856 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #5576, #5583, #5585, #5586, #5647, #5822, #5834 | condizione ridondante × 7 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597, #5657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5595, #5743 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5594 `Si <- (ID<=4, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5688, #5733, #5741, #5748, #5838 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5599 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5646 `Si <- (Al<=0.6, K<=0, Na<=0, Type<=1) [RHS<=1.1]` | #5602 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5603 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.3, Type<=0) [RHS<=1.1]` | #5609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5608 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5666 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5613, #5701, #5752, #5784, #5792, #5825, #5827, #5835 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830, #5853 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5616 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #5687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5624, #5627 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5632 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #5633, #5662, #5675, #5694, #5702, #5809 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5816 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5642, #5775, #5817, #5829 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5644 `Si <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0, Type<=1) [RHS<=1.1]` | #5703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5652 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1.1]` | #5653, #5683 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5854 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #5658 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5677 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5774, #5793, #5794, #5837 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5767 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #5679 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5851 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5758 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5698 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5717 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719, #5722 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5799 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5713 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5723, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5728 `Si <- (Al<=0, K<=0.4, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5763 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5731 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.2) [RHS<=1.1]` | #5819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5742 `Si <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5826 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5745, #5777, #5796, #5797, #5836 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5801 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5806 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #5844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5857 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #5949, #6062, #6100 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #6119, #6168, #6169 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #5859, #5866, #5937, #5941, #5995, #6013, #6134, #6153, #6223 | condizione ridondante × 9 |
| RHS=Si, soglia 1 | #6135 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #6130 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #5996 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5861, #5930, #5938, #6069, #6072, #6073, #6074, #6147, #6228 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5863 `Si <- (Al<=0.2, Ca<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1]` | #5936, #5958, #5959, #5964, #5967, #5968, #5969, #5971, #5976, #5977, #5978, #5981, #6016, #6023, #6029, #6030, #6151, #6155, #6158, #6162, #6258 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1 | #5870 `Si <- (Al<=0.2, Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5998 `Si <- (Ca<=0, Mg<=0.1, Na<=0.3, Type<=1) [RHS<=1]` | #5871, #5993, #6003, #6033, #6034, #6035, #6036, #6037, #6049, #6070, #6084, #6087, #6089, #6093, #6149, #6186, #6197, #6206, #6207, #6229, #6232, #6233, #6248, #6251, #6265 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #5917 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5872, #5889, #6007, #6014, #6241, #6253 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6282 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #5875, #5877, #5890, #5892, #5896, #6024, #6025, #6028, #6239, #6242, #6243, #6244, #6245, #6247, #6249, #6250, #6259, #6264 | condizione ridondante × 18 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5910, #5924 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5878 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #5918, #5919 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #6131, #6271 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5882 `Si <- (ID<=7, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6006, #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883, #5887 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6097 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #5884, #6005, #6183 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5888 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #5885, #5886, #5920, #6008, #6096, #6182 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911, #6083, #6101 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #6112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5914 `Si <- (ID<=2, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5900, #5901, #6122, #6279 | sbilanciata × 4 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5933 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #5904, #6159 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6051 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #5905, #6125, #6144, #6224, #6276, #6284 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #5907, #6238, #6246 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5912 `Si <- (ID<=12, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #6102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6009 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #5928, #6010, #6128 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6011 `Si <- (Al<=0, K<=0.3, Na<=0.1, Type<=2) [RHS<=1]` | #5934, #6012 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5939 `Si <- (Al<=0, Ca<=2, K<=0.1, Na<=0.2, Type<=3) [RHS<=1]` | #6160 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5943 `Si <- (Al<=0.2, Ca<=3, ID<=4, K<=0, Mg<=0) [RHS<=1]` | #5944, #5974, #6018, #6026, #6054, #6061, #6066 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #5954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6080 `Si <- (Ba<=0, ID<=2, K<=1.2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5947, #5948, #6090, #6092, #6254 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5950 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #5953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6113 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5952 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5965 `Si <- (Al<=0.2, Ca<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1]` | #6202, #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5972 `Si <- (Al<=0.3, Ca<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5973, #6210 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5982 `Si <- (Ba<=0, Ca<=0, Mg<=0.2, Na<=0.4, Type<=0) [RHS<=1]` | #6032, #6175, #6177 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5983 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6217 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6127 `Si <- (Al<=0.3, K<=0, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #5984, #5985, #5986 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5988 `Si <- (Al<=0.6, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #5989, #5990, #6038, #6079, #6188, #6194, #6195, #6196 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6129 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6077, #6082, #6126, #6137 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6022 `Si <- (Al<=0.1, Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1]` | #6056, #6060 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6064 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #6057, #6189 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6058 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Na<=1.1) [RHS<=1]` | #6063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6098 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #6065 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6068 `Si <- (Ca<=2, K<=0, Mg<=1.2, Na<=0, Type<=1) [RHS<=1]` | #6140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6108 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.7) [RHS<=1]` | #6103, #6280 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6105 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.7) [RHS<=1]` | #6141, #6220 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6115 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #6185, #6261, #6262, #6278 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #6274 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #6133 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6222 `Si <- (Al<=0, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1]` | #6138 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6216 `Si <- (Ba<=0, K<=0, Na<=0, Type<=1) [RHS<=1]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6236 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6286 `Si <- (Al<=0.1, Ca<=0, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=0.9]` | #6338, #6346, #6347, #6349, #6351, #6352, #6353, #6357, #6358, #6359, #6360, #6378, #6380, #6396, #6397, #6495, #6498, #6500, #6503, #6544, #6546 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.9 | #6312 `Si <- (ID<=2, K<=1.2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6294, #6303, #6313, #6469, #6474 | sbilanciata × 5 |
| RHS=Si, soglia 0.9 | #6295 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #6310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6560 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #6296, #6394, #6533, #6538 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6306, #6307, #6318, #6470 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #6304 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6314, #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6510 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #6305, #6315, #6319, #6481 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #6308 `Si <- (ID<=12, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6309, #6354, #6450 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6372 `Si <- (Al<=0.1, K<=0, Na<=0, Type<=1) [RHS<=0.9]` | #6325, #6459, #6554 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6334 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6368, #6398, #6399, #6528, #6529 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6382 `Si <- (Al<=0.5, Ca<=0, ID<=9, K<=0.1, Na<=0.2) [RHS<=0.9]` | #6343, #6344, #6407, #6409, #6445, #6447, #6493, #6534, #6535, #6537 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #6473 `Si <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6355, #6377, #6395, #6419 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #6476 `Si <- (Al<=0, ID<=5, Mg<=0.2, Na<=0.8) [RHS<=0.9]` | #6363, #6428, #6479, #6562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6413 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6364 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6423 `Si <- (Al<=0.2, ID<=12, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6365 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415, #6417 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6386 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #6420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6410 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6456 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6411, #6468, #6499, #6505 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6449 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6440, #6452, #6454, #6489, #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6446 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #6494 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6451 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #6465 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6453 `Si <- (K<=0, Mg<=0.2, Na<=0, Type<=1) [RHS<=0.9]` | #6556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6483 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6639 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #6573, #6596, #6597, #6603, #6774, #6775, #6846, #6847, #6885 | condizione ridondante × 9 |
| RHS=Si, soglia 0.8 | #6574 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #6589, #6651, #6778 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6595, #6882 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6576 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6669 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6688 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6590, #6598, #6600 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6776 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #6594, #6601, #6869 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852, #6855 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6661 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #6608, #6611, #6612, #6613, #6621, #6662, #6670, #6759, #6858 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #6877 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #6623, #6874 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6625, #6633, #6691, #6723, #6729, #6835 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #6626 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6692, #6694, #6721, #6727, #6798, #6836 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6627 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6628 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6804 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6634 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #6796, #6797, #6839 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6643 `Si <- (Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6716, #6752 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6851 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6649 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6659 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #6672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6667, #6699, #6707 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6702 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6668, #6708 | sbilanciata × 2 |
| RHS=Si, soglia 0.8 | #6753 `Si <- (Ba<=0, Ca<=0, ID<=2, Na<=0.2) [RHS<=0.8]` | #6676, #6693, #6820, #6822, #6823, #6824, #6826, #6827, #6834, #6843 | condizione ridondante × 10 |
| RHS=Si, soglia 0.8 | #6678 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6700, #6705, #6751, #6856 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6719 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6783, #6786 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6728 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6789 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6887 `Si <- (Al<=0.1, ID<=12, Na<=0) [RHS<=0.7]` | #6912, #6959, #6974 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #6888 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6890, #6895 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6968 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6907, #6927, #6939 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #6915 `Si <- (Al<=0.1, Mg<=0, Na<=0, Type<=0) [RHS<=0.7]` | #6944, #6951 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6926 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6969 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6936, #6952 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6970 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #6938 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6958 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #6955 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6957 `Si <- (Al<=0, Ca<=1, ID<=1, Na<=0.9) [RHS<=0.7]` | #6972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #6981 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #6988, #6996 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #6982 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #6986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7007 `Si <- (Al<=0.1, ID<=12, K<=1.2, Na<=0) [RHS<=0.6]` | #6998, #7002, #7009, #7011, #7018, #7020, #7026, #7032, #7035, #7046 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #7041 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #7000, #7019 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7037 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0) [RHS<=0.6]` | #7004, #7030, #7034 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #7015 `Si <- (Al<=0.1, Ba<=0, ID<=12, Na<=0) [RHS<=0.6]` | #7012, #7013, #7031 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #7045 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7086 `Si <- (Al<=0.2, ID<=12, K<=0, Na<=0) [RHS<=0.5]` | #7062, #7063, #7105, #7106, #7109, #7114, #7115, #7116, #7121, #7127, #7134, #7138, #7140, #7150 | condizione ridondante × 14 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7102, #7108, #7143 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7097 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.5]` | #7099, #7117, #7119 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #7118 `Si <- (Al<=0.1, ID<=9, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.5]` | #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #7161 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #7170, #7171, #7185, #7187 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7303 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7251, #7270, #7276, #7304 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7265, #7277, #7279 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7259, #7260, #7264, #7275 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7261, #7273, #7286, #7288, #7299, #7300 | condizione ridondante × 6 |
| RHS=K, soglia 1.2 | #7262 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #7263, #7290, #7293, #7294 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7267 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=1.2]` | #7268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7269 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7296 `K <- (Al<=0.8, Mg<=0.2, Na<=0.3, Si<=0) [RHS<=1.2]` | #7297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7431 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #7308, #7315, #7327 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7311 `K <- (Al<=1.2, Ba<=0, Si<=0.1) [RHS<=1.1]` | #7416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7313 `K <- (Ba<=0, Ca<=2, Mg<=1.2, Na<=0.8) [RHS<=1.1]` | #7376 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7425 `K <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7314, #7336, #7340, #7404, #7429 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7424 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #7317, #7318, #7319, #7337, #7338, #7354, #7419 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7320, #7321, #7326, #7414 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7322, #7323, #7324, #7325, #7342, #7366, #7369, #7370, #7384, #7389 | condizione ridondante × 10 |
| RHS=K, soglia 1.1 | #7365 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1) [RHS<=1.1]` | #7328, #7377, #7385 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7329 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7421 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7333 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.9) [RHS<=1.1]` | #7335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7344, #7379 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7345 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=1.1]` | #7390, #7391 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7400 `K <- (Al<=0.5, Ba<=2, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #7348, #7349, #7350, #7398, #7399 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #7352 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #7355, #7381 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7361 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.2) [RHS<=1.1]` | #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7363, #7372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7432 `K <- (Al<=0, Na<=0.1) [RHS<=1.1]` | #7373 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7420, #7423 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7474 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=1.2) [RHS<=1]` | #7433, #7434, #7498, #7500, #7515, #7516, #7548, #7565, #7568, #7578, #7583 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=K, soglia 1 | #7540 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=1]` | #7435, #7569 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7436 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Type<=0) [RHS<=1]` | #7463, #7528 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475, #7577, #7582, #7584 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7440, #7470, #7484, #7513, #7575 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7563 `K <- (Ca<=1, Na<=0.9, Si<=1.2, Type<=2) [RHS<=1]` | #7443, #7444, #7482, #7483, #7494, #7537, #7561 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1 | #7445 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #7519 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7529 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7476 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #7448, #7472, #7499, #7501, #7514, #7566, #7567 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1 | #7450 `K <- (Al<=1.2, Ca<=2, Si<=0) [RHS<=1]` | #7590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7526, #7558, #7559, #7573, #7574, #7581, #7592 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7452, #7579, #7588 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7453 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7454 `K <- (Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2, Type<=2) [RHS<=1]` | #7461, #7487, #7532, #7542, #7546, #7557 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7531 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.2, Si<=0.6) [RHS<=1]` | #7455, #7534 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7469 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=3) [RHS<=1]` | #7457, #7467, #7538 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7473 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.2) [RHS<=1]` | #7517 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7524, #7541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7479 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.6) [RHS<=1]` | #7480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7570 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.2) [RHS<=1]` | #7481 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7486 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=3) [RHS<=1]` | #7555 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | #7488, #7490, #7550, #7551, #7552, #7553, #7554 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1 | #7503 `K <- (Ba<=0, Mg<=1.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7576 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7545 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7530 `K <- (Ba<=0, Ca<=5, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=1]` | #7520, #7535 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7560, #7587 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7564 `K <- (Al<=0.3, Ca<=1, Si<=1.2, Type<=4) [RHS<=1]` | #7571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7645 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=0.9]` | #7596, #7643, #7648, #7696, #7726 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7698 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.9, Type<=3) [RHS<=0.9]` | #7597, #7697 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7639 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #7598, #7642, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7709 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7748 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7602, #7607, #7608, #7609, #7610, #7612, #7686, #7687, #7688, #7743, #7744 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7664 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7712 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #7613, #7657, #7718, #7721, #7723, #7727, #7732, #7738 | sbilanciata × 8 |
| RHS=K, soglia 0.9 | #7715 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=2) [RHS<=0.9]` | #7614, #7636, #7637, #7638, #7654, #7655, #7713, #7714, #7717, #7736, #7739, #7756 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=K, soglia 0.9 | #7737 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.9]` | #7615, #7617, #7624, #7628, #7755 | sbilanciata × 5 |
| RHS=K, soglia 0.9 | #7616 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7618, #7661, #7662, #7685, #7700, #7706, #7734, #7735, #7754 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #7619 `K <- (Ba<=0, Mg<=1.2, Na<=1, Si<=1, Type<=0) [RHS<=0.9]` | #7625, #7627 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7747 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7620, #7626, #7710, #7751 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7622, #7623, #7692, #7746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7742 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7630, #7634, #7635, #7652, #7653 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #7632 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7641 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7741 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7640 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7646 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.9, Type<=4) [RHS<=0.9]` | #7672, #7680, #7683 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7670, #7681, #7729 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7703, #7705 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7731 `K <- (Al<=0.3, Ba<=1, Ca<=1, Si<=1) [RHS<=0.9]` | #7656, #7719 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7691 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7663, #7690, #7720, #7750 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7673, #7699 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7682 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #7671, #7704 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7678 `K <- (Al<=0.8, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7722 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7724 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7725 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #7749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7800 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #7761, #7784, #7787, #7829, #7888, #7893, #7935, #7957, #7969, #7996 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7958 `K <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=0.8]` | #7762 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8030 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #7763, #8099 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8078 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.3, Type<=3) [RHS<=0.8]` | #7765 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7880 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=0.5, Type<=3) [RHS<=0.8]` | #7766 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7789, #7869, #7871, #7874, #7890, #8004, #8026, #8033 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7840 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.2) [RHS<=0.8]` | #7772, #7850, #7918, #8091 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7773, #7781, #7987, #7989, #8044, #8115, #8116 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7920, #8062, #8063, #8093, #8098 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #8137 `K <- (Ba<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #7777, #8038 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7876 `K <- (Ca<=0, ID<=12, Si<=1) [RHS<=0.8]` | #7778, #7927, #7941, #8054, #8112, #8117, #8127, #8132 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8118 `K <- (Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7779, #8134 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7837, #7865, #7904, #7929, #8119 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #8028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #8041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8100 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.2) [RHS<=0.8]` | #7785 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7786 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7788 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #8074 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7900 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #7790, #7830, #7889 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7792, #7955, #8083 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7793, #7956 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7881, #7894, #8000, #8003, #8072 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7885, #7994, #8001, #8002, #8067 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7802 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.8]` | #8037, #8150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916, #7982 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7805, #7860, #7905, #7973, #8035, #8146, #8147 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8104 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.8]` | #7807, #7810, #7854, #8143 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #8122 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #7808, #8022, #8106, #8145 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7917 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7809 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7915 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #7812, #7843, #7847, #7853, #7912, #7985, #8045, #8131 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #8082, #8086, #8087 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7820 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=1, Type<=0) [RHS<=0.8]` | #7821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7825, #7827 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7898 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7826, #7886, #7963, #7993, #8015, #8069, #8070 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7828, #7965, #7967, #7968, #7975, #8040 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7833, #7875 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8025 `K <- (Ca<=1, Mg<=0.2, Si<=1.2, Type<=0) [RHS<=0.8]` | #7832 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7835 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.2, Type<=0) [RHS<=0.8]` | #7995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #7841, #8095, #8096 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8050, #8061 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7988, #7990 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8157 `K <- (Ca<=1, ID<=7, Na<=1.2) [RHS<=0.8]` | #7852, #7879, #8055, #8065, #8114, #8158 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8110 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #7859, #8079 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7939 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=1.1) [RHS<=0.8]` | #7861, #7862, #7928, #7937, #8043, #8133 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7922, #7923, #8094, #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7870 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.8) [RHS<=0.8]` | #8027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7895 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #7882, #7887, #8011, #8014 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7891 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #7970, #8005 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8006 `K <- (Al<=0.3, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7892, #7959 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7896, #8008, #8010 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7897, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7909, #8081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7919 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1, Si<=1.2) [RHS<=0.8]` | #7913, #7914, #7986, #8046, #8049, #8051, #8092, #8097 | sbilanciata × 8 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924, #7925, #8047, #8048, #8125 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #8126 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7981 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7934 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=0.8]` | #7933, #7960, #7966 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8085, #8124 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7984 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7946 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #8077 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7961, #8120 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7980 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #7953, #8102 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7964 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=1, Si<=1) [RHS<=0.8]` | #7978, #8017 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8142 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #7971 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7976 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1, Si<=1.2) [RHS<=0.8]` | #8013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7979 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.2) [RHS<=0.8]` | #7999, #8016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8009 `K <- (Al<=0.6, Ba<=0, Ca<=2, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #8007, #8073 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8076, #8107, #8108, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #8021, #8105, #8121, #8144 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8023 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #8139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8159 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8244, #8705 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8234 `K <- (Ba<=0, Fe<=0, ID<=5, Mg<=1.2, Si<=0.9) [RHS<=0.7]` | #8160, #8161, #8235, #8556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8236 `K <- (Ba<=0, Fe<=0, ID<=4, Mg<=1.2, Si<=1.2) [RHS<=0.7]` | #8162, #8301, #8303, #8382, #8385, #8396, #8472, #8655 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8169, #8555, #8558 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8440 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8574 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8166, #8391 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8168, #8172, #8173, #8201, #8288, #8300, #8334, #8342, #8343, #8351, #8412, #8413, #8414, #8490, #8491, #8504, #8506, #8516, #8519, #8521, #8576, #8577, #8611, #8666, #8695, #8727, #8730 | condizione ridondante × 27 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8177, #8345, #8346, #8452, #8453, #8469, #8476, #8659 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8179, #8347, #8451, #8454, #8468, #8471, #8477, #8561, #8660 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #8180 `K <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=1.2) [RHS<=0.7]` | #8370 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8439 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #8182, #8263, #8294, #8406, #8479 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8459, #8460, #8658, #8668, #8734 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8239, #8360, #8667, #8733 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8240 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #8185, #8211, #8225, #8296, #8407, #8475, #8495, #8735 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8187 `K <- (Al<=1, Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8508 `K <- (Al<=0.3, Ca<=1, ID<=12, Si<=0.4) [RHS<=0.7]` | #8188, #8624 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8189 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #8461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8467 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8191, #8197, #8238, #8367, #8661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8282, #8600, #8604 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8636 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8230 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8264, #8416, #8438, #8664, #8696 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8563 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.2, Na<=1.1) [RHS<=0.7]` | #8209, #8362, #8518, #8566, #8567, #8618 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8290 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #8212, #8292 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8298 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #8214, #8223, #8265, #8297, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8606 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #8215, #8642, #8676, #8691, #8711 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8216 `K <- (Al<=0.6, Ba<=0, Si<=0.1, Type<=2) [RHS<=0.7]` | #8634 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8257 `K <- (Al<=1, Ca<=1, Mg<=0.2, Si<=1.2, Type<=0) [RHS<=0.7]` | #8217, #8281, #8597 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8581 `K <- (Ca<=0, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8219, #8247, #8312, #8313, #8742 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8512 `K <- (Ca<=2, Mg<=1.2, Si<=0) [RHS<=0.7]` | #8220, #8259, #8321, #8404, #8428, #8483, #8536, #8635, #8637, #8650, #8653, #8677, #8692, #8712, #8715, #8724 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8222, #8474, #8492, #8493, #8753 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8224, #8431, #8455, #8520, #8564, #8612, #8617, #8669, #8713 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8645 `K <- (Al<=0.2, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8584 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8237, #8280, #8283, #8320, #8322, #8323, #8527, #8528, #8529, #8579, #8580, #8583, #8608, #8627, #8721, #8722, #8761 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8241 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=1.2, Type<=4) [RHS<=0.7]` | #8701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8242, #8707 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8243 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #8703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8245 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #8246, #8271, #8307, #8652 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8422, #8639, #8709 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8522, #8748 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8256, #8273, #8449, #8524, #8531, #8541, #8552, #8553, #8749 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8510 `K <- (Ca<=0, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8251, #8316, #8317, #8448, #8638, #8741, #8744 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8258, #8302, #8607, #8697, #8698, #8746, #8747 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8640 `K <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=0.7]` | #8253, #8673, #8710, #8769 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8387 `K <- (Ca<=1, ID<=1, Si<=1.2) [RHS<=0.7]` | #8260, #8758 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8319, #8378 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8272, #8523, #8526, #8544 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8286 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8596, #8632 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8276 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8737 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #8277, #8285, #8349, #8601, #8766 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8699 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8278, #8409, #8411 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8631 `K <- (Al<=0.7, Ba<=0, Ca<=2, Fe<=0, Si<=0.3, Type<=3) [RHS<=0.7]` | #8279, #8513, #8630 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8623 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8337, #8338, #8340, #8363, #8364, #8365, #8514, #8517, #8614, #8616, #8729 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8383 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=5, Mg<=1.2) [RHS<=0.7]` | #8304, #8381, #8557 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8389 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2) [RHS<=0.7]` | #8309, #8393 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8644 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #8314, #8374, #8684 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8315 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8554 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8325 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8335, #8356, #8415, #8663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8336 `K <- (Al<=1, Ca<=1, ID<=6, Na<=0.8, Si<=1.2) [RHS<=0.7]` | #8665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8339 `K <- (Al<=0.1, Ca<=1, ID<=12, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8366, #8515, #8615 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8353 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8456, #8656 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8355 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8694, #8718 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8466, #8657 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8423 `K <- (Al<=0.2, Ca<=1, Na<=1.1, Si<=1.2, Type<=4) [RHS<=0.7]` | #8368, #8372, #8547 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8690 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.4) [RHS<=0.7]` | #8369, #8633, #8765 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8371, #8425, #8444, #8720 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8373, #8424 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8375 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8376 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8379, #8591 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8539 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8398, #8401, #8572, #8598, #8767, #8768 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8408 `K <- (Al<=1.2, Ba<=0, ID<=1) [RHS<=0.7]` | #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8429 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #8410 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8417, #8560 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8421, #8427, #8675, #8700 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8434 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8445 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8646 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #8446, #8595, #8685 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8686 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #8447, #8532, #8587, #8590, #8647 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8450 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.3) [RHS<=0.7]` | #8537, #8672 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8462 `K <- (Ba<=0, ID<=7, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8457, #8585 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8463 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8465, #8569 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8755 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #8470 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8481, #8546, #8551 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8484, #8533, #8662 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8500 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #8752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8625 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8648, #8687, #8725 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8550 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8543, #8573, #8602 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8586 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8610 `K <- (Al<=0, Ca<=1, Mg<=1.2) [RHS<=0.7]` | #8643, #8688 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8628 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, Si<=1, Type<=2) [RHS<=0.7]` | #8629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8670 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.3, Type<=3) [RHS<=0.7]` | #8671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8745 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #8740, #8764 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9104 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9658 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9275, #9318, #9319, #9529 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8774 `K <- (Al<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #8779, #8785, #8904, #8905, #8920, #8969, #8991, #8996, #9029, #9037, #9047, #9081, #9087, #9128, #9139, #9187, #9189, #9239, #9244, #9264, #9300, #9659 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9692 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8911, #8912, #8954, #8964, #9039, #9043, #9173, #9188, #9276, #9277, #9280, #9425, #9448, #9655, #9656, #9663, #9670, #9671, #9672, #9677, #9682 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9074, #9683 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8782 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #9297, #9351 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9673 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #8786, #9065, #9094, #9225, #9235, #9245, #9518 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8787, #9694 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8788 `K <- (Al<=0.8, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8799, #9218, #9369 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8789, #8900, #9057, #9470 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8790, #8803, #8902 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9472 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=12, Na<=0.3) [RHS<=0.6]` | #8791, #8792 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056, #9079, #9255, #9364, #9516 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9058 `K <- (Al<=0.4, Ca<=2, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8795, #8901, #9012 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9223 `K <- (Ba<=1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #8798, #9366 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9197 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #8797, #9271 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9096 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8862, #9063, #9224, #9517 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9686 `K <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #8802, #9061, #9086 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8933 `K <- (Al<=1, Ca<=1, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=0.6]` | #8805, #8927, #8956, #8973, #9545 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8806, #8972, #8974, #9031, #9341, #9346, #9353, #9402, #9408, #9409, #9452, #9486, #9587, #9591 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8807 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.2) [RHS<=0.6]` | #8837, #9589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9166 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #8808, #8838 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8809, #8877, #8881, #9036, #9101, #9168 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8810, #8873, #8874, #8875, #8878, #9032, #9100, #9292, #9344, #9543 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9269 `K <- (Ba<=0, Mg<=0.6, Na<=0, Si<=1.2) [RHS<=0.6]` | #8811, #8882, #8887, #9099, #9511, #9535, #9536 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8886 `K <- (Ba<=0, Ca<=2, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8813, #9273 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8814 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8820, #8824 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8835, #8861, #9053 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #9076, #9213, #9519, #9522, #9542, #9581, #9621 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #9456 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #8821, #9688 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9114 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #8823 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9358 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #8825, #9009, #9011, #9155, #9204, #9206, #9285, #9356 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9226 `K <- (Ba<=0, ID<=12, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #8826, #9163 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8827 `K <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8860, #9401 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9371 `K <- (Al<=1, Ba<=0, ID<=8, Mg<=0.2, Na<=0.8) [RHS<=0.6]` | #8828, #8857, #8859, #9372, #9374, #9383, #9398, #9400 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #8830, #8831, #9378, #9379, #9380, #9381, #9520 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8833 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8832, #9209, #9210, #9212 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9580 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #8834, #9202 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8836, #9296, #9370, #9373, #9384, #9465, #9466, #9467 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9119, #9120, #9122, #9437, #9481, #9485, #9525, #9527 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9310, #9393, #9411, #9442, #9593 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #8845, #9577, #9605 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8846 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #8847, #8849, #9084, #9161, #9566, #9578 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9080 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8850, #9228, #9614 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8854 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8894, #9251, #9388 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9091 `K <- (Ca<=2, ID<=3, Na<=0.4, Si<=1.2) [RHS<=0.6]` | #8856, #8987, #9250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9357 `K <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #8858, #8992, #9010, #9153, #9162, #9205, #9286, #9399 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9290 `K <- (Ca<=2, Mg<=1, Si<=0) [RHS<=0.6]` | #8864, #8923, #8937, #8960, #9136, #9267, #9339, #9413, #9418, #9443, #9489, #9491, #9497, #9567, #9572 | condizione ridondante × 15 |
| RHS=K, soglia 0.6 | #9186 `K <- (Ba<=0, Na<=1.1, Si<=0, Type<=2) [RHS<=0.6]` | #8865, #8980, #8981, #9184, #9417, #9419, #9420, #9421, #9426, #9488, #9490, #9492, #9498, #9499, #9501, #9623 | condizione ridondante × 10; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8958 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8932, #9435, #9556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9232 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #8871, #9689 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8880 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #8876, #9103 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9048 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #8883, #9707 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8884 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #8953, #8979, #9181, #9298 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9395 `K <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8885, #9035, #9657 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8888, #9003 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9004 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #8889, #9375, #9474 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9687 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8890, #8891, #9200, #9385, #9389, #9454 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8892 `K <- (Al<=1.2, Ba<=0, ID<=12, Na<=0) [RHS<=0.6]` | #9005, #9387, #9691 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #9006, #9386, #9690 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9243, #9257 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8897 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #9097, #9376, #9469 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8898 `K <- (Al<=1.2, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #8940, #8994, #9007 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8899 `K <- (Al<=1.2, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8906 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #8907, #9127, #9195, #9495, #9496, #9568, #9570, #9615, #9622, #9624 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8908 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #9182 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8909, #8910, #8936, #9412, #9654 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8913 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8935, #8967, #9268, #9312, #9314, #9348, #9450, #9547, #9639 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8976 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #8915, #8961, #8970, #9033, #9287, #9405, #9569, #9571, #9573, #9574, #9617, #9618, #9619 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8916 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #9270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #9196, #9347, #9349, #9638 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9038, #9131, #9177, #9503, #9538 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8921 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9281, #9664 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9555 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9557 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9340 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #8926, #9193, #9299, #9444, #9630 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8957 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8928, #8931, #8955, #9434, #9523, #9544, #9546 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9633 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #8929, #9017 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9634 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.6]` | #8930, #9018, #9632, #9636 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #8934, #9016, #9635, #9637 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8938 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #9390, #9457, #9559 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8939 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #9222, #9563 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9433 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #9095, #9115, #9447, #9699 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959, #9414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9176, #9179, #9265, #9551, #9554 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9284 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #8965, #9645, #9678, #9681 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9072, #9552 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8971 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #9145, #9146, #9170, #9550 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9175, #9415, #9422, #9430 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9134 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9183, #9424 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9220 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9083 `K <- (Ca<=0, ID<=12, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #8993, #9236, #9403, #9575, #9603 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #9001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9000 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.2) [RHS<=0.6]` | #9002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9013, #9110, #9508 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9019 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0, Si<=1) [RHS<=0.6]` | #9311, #9350, #9548 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #9069 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9335, #9540, #9652 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9045 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9108, #9129, #9429, #9665 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9075 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #9050, #9514 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9052, #9054, #9360, #9361, #9626 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9055 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9391, #9471, #9473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9060, #9246, #9247 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9068, #9640 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9073, #9174, #9649 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9252 `K <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9089, #9263, #9700 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9106, #9140, #9142, #9172, #9322, #9528 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9118 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #9117, #9438, #9482, #9483, #9484, #9524 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9123, #9309, #9440, #9592 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #9600 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9178 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #9141, #9143, #9530 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9144, #9148, #9531, #9532 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9674 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9149, #9533 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9329 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9150, #9534, #9647 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9355 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #9152, #9203, #9560, #9629 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9612 `K <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0.2) [RHS<=0.6]` | #9154 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9156, #9157, #9158, #9159, #9160, #9359, #9561, #9562, #9579, #9582, #9625, #9627, #9628 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9169, #9549, #9553 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9207 `K <- (Ba<=0, ID<=4, Mg<=0.4, Na<=0.9, Si<=1.2) [RHS<=0.6]` | #9208, #9455, #9458 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9211 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9382, #9468, #9515 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9215 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #9362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9352 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9227, #9241, #9262, #9293, #9334, #9345, #9427, #9462, #9504, #9512, #9526, #9537, #9602, #9610, #9631, #9668, #9669, #9696 | condizione ridondante × 18 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9306 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #9301, #9305 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9302 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9303 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.9) [RHS<=0.6]` | #9304, #9441 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9307 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=0.6]` | #9316, #9394 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9320 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9644 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9326, #9330, #9648 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9666 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9333, #9650 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9407 `K <- (Al<=0, Ca<=1, Mg<=1.2, Type<=3) [RHS<=0.6]` | #9494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9539 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9428 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9451 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #9588 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9598 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #9502, #9558 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9601 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9757 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9758, #9943 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9770, #9803, #9820, #9944, #9963 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #9737 `K <- (Ca<=1, ID<=8, Mg<=1.2, Na<=0) [RHS<=0.5]` | #9713, #9714, #9720, #9771, #9784, #9973, #9975 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9746, #9815, #9838, #9842, #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9719, #9755, #9834, #9912, #9960 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9769 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #9721, #9745, #9754, #9840, #9900, #9905, #9913, #9962 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9843, #9844, #9858, #9924, #9925, #9928, #9931, #9935, #9936, #9955, #9959 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9723, #9845, #9917, #9941 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9800 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0) [RHS<=0.5]` | #9724, #9742, #9864, #9916 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9730 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #9790, #9791, #9794, #9827, #9828, #9866, #9887, #9895, #9921, #9923, #9942 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9733 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9751, #9768, #9801, #9808, #9811, #9832, #9848, #9849, #9927, #9953, #9954 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9744, #9807, #9899 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9810 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=0) [RHS<=0.5]` | #9743, #9806, #9812, #9813, #9814, #9926 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9759 `K <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0) [RHS<=0.5]` | #9750, #9788, #9804, #9817, #9823, #9824, #9833, #9836, #9837, #9839, #9855, #9859, #9907, #9932, #9934, #9948, #9949, #9951, #9958, #9961, #9965 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 10 |
| RHS=K, soglia 0.5 | #9763 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #9777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9802 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #9782, #9786, #9886, #9889 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9930 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9902 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #9976 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #10023, #10094, #10167 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #9978 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #10009, #10021, #10025, #10056, #10057, #10115, #10169 | condizione ridondante × 7 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #9981, #9986, #9990, #10004, #10035, #10059, #10066, #10085, #10088, #10102, #10106, #10107, #10108, #10116, #10118, #10142 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #10171 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #10034, #10165 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #10168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10149 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #10080 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10100 `K <- (Al<=0.1, Ca<=1, ID<=1, Si<=0.7, Type<=0) [RHS<=0.4]` | #10164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10183, #10210, #10300, #10306, #10311, #10319 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10186, #10187, #10204, #10221, #10223, #10278, #10313 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10192 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10222, #10314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10193 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10211, #10251, #10298, #10310, #10318 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.3 | #10197 `K <- (Al<=0, Na<=0, Si<=0.2) [RHS<=0.3]` | #10194, #10220, #10224, #10249, #10264, #10277, #10305, #10315, #10320, #10322 | condizione ridondante × 10 |
| RHS=K, soglia 0.3 | #10297 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #10198, #10242 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #10283 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #10268, #10269, #10304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10328 `K <- (Al<=0, ID<=8, Na<=0) [RHS<=0.2]` | #10330, #10335, #10337, #10348, #10352, #10363, #10372, #10378, #10388, #10396, #10397, #10399, #10404, #10413, #10424, #10427, #10438, #10442, #10446, #10447, #10458, #10461, #10490, #10494, #10507, #10513, #10524, #10542, #10546, #10548, #10557, #10561, #10562, #10563, #10570 | condizione ridondante × 35 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10340, #10384, #10518, #10525, #10537, #10550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10403 | condizione ridondante × 1 |
| RHS=Ca, soglia 11 | #10749 `Ca <- (RI<=1.2) [RHS<=11]` | #10748, #10750, #10751, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #10755 `Ca <- (Si<=1.2) [RHS<=10]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10760 `Ca <- (Al<=0.6) [RHS<=9]` | #10761, #10764, #10769 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10788 `Ca <- (Al<=1, Na<=1.2) [RHS<=8]` | #10774, #10785, #10787 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10776 `Ca <- (Al<=1.2, Si<=1.2, Type<=4) [RHS<=8]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10782, #10792 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10840 `Ca <- (ID<=12, K<=0.5, Na<=0.7) [RHS<=7]` | #10793, #10837 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10795 `Ca <- (Al<=0.8, Na<=1.2, Si<=1.2) [RHS<=7]` | #10844, #10851 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10830 `Ca <- (Al<=0.9, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10796, #10800, #10842, #10843, #10852, #10863 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10828 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #10798, #10829, #10864 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10801, #10803, #10806, #10819, #10820, #10822 | sbilanciata × 6 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10823 `Ca <- (K<=1.2, Si<=0.7, Type<=4) [RHS<=7]` | #10804, #10845 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10856 `Ca <- (Al<=0.2, ID<=12, K<=0.4) [RHS<=7]` | #10809 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10825 `Ca <- (K<=1.2, Na<=0) [RHS<=7]` | #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10831, #10855, #10861 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10867, #10965 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975, #11006 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10871, #10895 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10896 `Ca <- (Al<=0.2, Ba<=0, Si<=1.1) [RHS<=6]` | #10872, #10968, #10991 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10873, #10959 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10875 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #10874, #10880, #10931 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10881, #10900, #10940, #10982 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10882 `Ca <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=6]` | #10897, #10923, #10984, #11000 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #10941 `Ca <- (Al<=1.2, Mg<=1.2, Type<=3) [RHS<=6]` | #10883, #10884, #10935, #10943, #10950, #10964, #10966, #10979, #10981, #10986 | condizione ridondante × 10 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10973 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #10887, #10888, #10889, #10890, #10892, #10936 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #10946 `Ca <- (Al<=0.8, Ba<=0, Na<=0.5, Si<=1.2) [RHS<=6]` | #10891, #10953 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10894 `Ca <- (Ba<=0, K<=0, Si<=1.1) [RHS<=6]` | #10967 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10994 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10899, #10988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10901 `Ca <- (Ba<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10921, #10933, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10903 `Ca <- (Al<=0.5, Na<=0, Type<=4) [RHS<=6]` | #10960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10906 `Ca <- (Al<=0.2, Si<=1.1, Type<=1) [RHS<=6]` | #10942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10963 `Ca <- (Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=6]` | #10915, #10920, #10976 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10916, #10934, #10938 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10926, #10928 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10944, #10945, #10947, #10948 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #10955 `Ca <- (Al<=0.8, Na<=1.2, Si<=1.1, Type<=1) [RHS<=6]` | #10951, #10954 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10952 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11004 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #10956 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10969, #10998 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10970 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #10987, #10997 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10980 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #11001 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11012, #11260 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11013, #11158, #11283 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11014 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11017 `Ca <- (Al<=0.5, ID<=12, Na<=0) [RHS<=5]` | #11025, #11078, #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11031 `Ca <- (Al<=1, Mg<=1.2, Na<=0.3) [RHS<=5]` | #11018, #11166, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11227 `Ca <- (K<=1.2, Na<=0.8, Si<=0.1) [RHS<=5]` | #11021, #11029, #11056, #11133, #11184, #11195, #11228, #11289 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11026 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11028, #11130 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11239 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2) [RHS<=5]` | #11032, #11142, #11177 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11036, #11045, #11051, #11052, #11053, #11094, #11095, #11144, #11145, #11147, #11152, #11171, #11175, #11178, #11222, #11240, #11267, #11285, #11286, #11287 | condizione ridondante × 20; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11109, #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11079, #11101 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11104 `Ca <- (K<=0.3, Si<=0, Type<=4) [RHS<=5]` | #11040, #11042, #11043, #11054 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11143 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #11046, #11151, #11179, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11047 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #11211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11048 `Ca <- (ID<=12, K<=0.5, Si<=0.2) [RHS<=5]` | #11275, #11279 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11050 `Ca <- (ID<=12, K<=0.3, Si<=1.2) [RHS<=5]` | #11080, #11119, #11120, #11271 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183, #11193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11181 `Ca <- (Al<=0.5, Ba<=0, Na<=0.4, Si<=0.7) [RHS<=5]` | #11057, #11058, #11065, #11191 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #11233 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #11059, #11063, #11071, #11072, #11075, #11077, #11235, #11236 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180, #11190 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11182, #11192 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186, #11197 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11232 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #11066, #11187, #11198 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11188 `Ca <- (Al<=0.7, Ba<=0, Na<=0.9, Si<=0.2) [RHS<=5]` | #11067, #11199 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11230 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #11068 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11069, #11189, #11200, #11224, #11290 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11070 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11073, #11074 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11081 `Ca <- (K<=0.5, Na<=1.2, Si<=0, Type<=0) [RHS<=5]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082, #11093 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11085, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11086 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11262, #11274 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11099 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #11090 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11092 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11242 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #11097, #11203 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11100 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #11149, #11204 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139, #11255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11157, #11259 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11137, #11168, #11270 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11213, #11225, #11291 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11112, #11165, #11253 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11221, #11268, #11284 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11132 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11249 `Ca <- (Al<=0.3, K<=0.2, Si<=1.2, Type<=0) [RHS<=5]` | #11121, #11194 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11134 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #11231, #11292 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11161 `Ca <- (K<=0.2, Mg<=1.2, Type<=3) [RHS<=5]` | #11146, #11150, #11202, #11219, #11220, #11223, #11263, #11266 | condizione ridondante × 8 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11176 `Ca <- (Al<=1.2, Mg<=1.2, Type<=0) [RHS<=5]` | #11162, #11163, #11164, #11169 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11247, #11248 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11273 `Ca <- (Al<=0.3, ID<=12, Na<=0.6, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11446 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=4]` | #11293, #11308, #11310, #11323, #11324, #11332, #11334, #11352, #11373, #11380, #11383, #11385, #11386, #11413, #11414, #11433, #11434, #11435, #11443, #11444, #11447, #11474, #11481, #11482, #11483, #11484, #11492, #11510, #11512, #11514, #11544, #11594, #11595, #11597 | condizione ridondante × 19; sbilanciata × 15 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295, #11348 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11307 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0) [RHS<=4]` | #11296, #11321, #11363, #11472, #11518 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11298 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #11407, #11523, #11602 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11409, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #11520 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11410, #11605 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11303 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #11367 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586, #11589 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11306 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11333, #11338, #11381, #11450, #11451, #11469, #11485, #11528, #11552, #11555, #11596 | condizione ridondante × 12 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11331, #11337, #11379, #11382 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11375, #11411, #11445, #11508, #11529, #11553, #11554 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11400 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=1.2, Type<=5) [RHS<=4]` | #11326, #11327 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11335 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #11328, #11330, #11336, #11384, #11387 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11590 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #11329, #11593 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11522 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #11339, #11486 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11341 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11346, #11369, #11416 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11345 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #11415, #11423, #11502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11489 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #11347 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11599 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.9, Type<=3) [RHS<=4]` | #11350 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351, #11370, #11477, #11551 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11353 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #11427 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11354 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #11359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11426, #11428, #11429, #11430 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11362 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11365, #11376, #11464, #11575 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11366 `Ca <- (Al<=0.1, Ba<=0, Na<=1, Si<=0.5, Type<=2) [RHS<=4]` | #11601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11437 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #11374, #11438 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11377, #11598 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11388 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #11573, #11608 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11465 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #11395, #11535 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11584 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398, #11399, #11587 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11591 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #11401, #11530, #11588 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11449 `Ca <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=4]` | #11402, #11468, #11473, #11496, #11557 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11404 `Ca <- (Al<=0.8, ID<=12, Si<=0) [RHS<=4]` | #11406, #11580 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11405 `Ca <- (Al<=0, ID<=10, Si<=1.2) [RHS<=4]` | #11538 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11408 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #11517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11412 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #11509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11419, #11431 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11436 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=4]` | #11532, #11534 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11558, #11560, #11567 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11493 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=4]` | #11448, #11550, #11556, #11565, #11566, #11568 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11516 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #11454 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11475 `Ca <- (ID<=12, K<=0.3, Na<=1.1, Si<=1.2) [RHS<=4]` | #11476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11574 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #11490, #11506 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11498 `Ca <- (Al<=0.5, Na<=1.2, Si<=0.2, Type<=0) [RHS<=4]` | #11505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11504 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11545 `Ca <- (Ba<=2, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=4]` | #11531, #11583, #11585 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11536 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.2) [RHS<=4]` | #11578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11537 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11561 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11549 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11610 `Ca <- (Al<=0, ID<=12, Na<=0.3) [RHS<=3]` | #12302, #12377 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11612, #11628, #11796, #11799, #12013, #12160, #12212 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11622 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #11613, #11616, #11840, #11909, #11976, #12107, #12246, #12256 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11936 `Ca <- (Al<=0.1, K<=0.5, Mg<=1.2, Si<=0.9) [RHS<=3]` | #11615, #11618, #11675, #11676, #11680, #11681, #11905, #11937, #11949, #11967, #12073, #12074, #12080, #12199, #12433, #12487 | sbilanciata × 8; condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #11807, #12026, #12042, #12305, #12360, #12399, #12459 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11619, #11624, #11908, #12253 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12217 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #11620, #11626, #11640, #11914, #11962, #11984, #12022, #12096, #12097, #12102, #12103, #12222, #12248, #12281 | sbilanciata × 7; condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11621 `Ca <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=0) [RHS<=3]` | #12098, #12396 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #11623, #12134, #12207, #12361, #12362, #12366, #12457 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12227 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=3]` | #11625, #11989, #12018, #12276 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629, #12411 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11631, #11669, #11670, #11671, #11786, #11792, #11793, #11964, #12049, #12054, #12055, #12057, #12058, #12110, #12113, #12115, #12168, #12235, #12237, #12238, #12304, #12479, #12480 | condizione ridondante × 23 |
| RHS=Ca, soglia 3 | #11632 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #12064, #12214, #12325 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11635 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #11637, #11686, #11845, #11881, #11888, #11889, #12189, #12203, #12239, #12240, #12351, #12353, #12371, #12379, #12380, #12387, #12388, #12392, #12393, #12482 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11759, #11761, #11942, #12376, #12383, #12386, #12400, #12462, #12463 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11673 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #11639, #11926, #11994 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11641, #11948 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12177 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #11642 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12012 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #11643, #12322 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11644 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.2, Si<=0.5) [RHS<=3]` | #11707, #12005 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #11654, #11873, #12002, #12007, #12228 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11647, #11649, #11711, #12004, #12312 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #11648, #11710, #12185, #12418, #12421, #12423 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11650, #11712, #11804, #12186, #12309, #12318, #12470 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12472 `Ca <- (Ba<=0, ID<=12, Na<=0.8, Si<=0.2) [RHS<=3]` | #11651, #11656, #12316, #12317 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11652 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #12299 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11653, #12008 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11655, #11802, #12006, #12184, #12471 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11657 `Ca <- (ID<=12, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #12324, #12469 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #11658, #11954, #12070, #12323, #12473 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11661, #11725, #12397 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12128 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #11663, #11667, #11728, #11753 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11664 `Ca <- (Al<=0, K<=0.2, Na<=1, Type<=0) [RHS<=3]` | #11931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11665 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Type<=0) [RHS<=3]` | #11998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #12000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11672 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #12374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11674 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #11934 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11677, #11682, #12123, #12489 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11678, #12077 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11882 `Ca <- (K<=0.4, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=3]` | #11679, #11700, #11702, #11941, #12016, #12078 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11684 `Ca <- (Ba<=0, ID<=4, Si<=0.2) [RHS<=3]` | #11953, #12062 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11687, #11688, #11689, #11695, #11696, #11763, #11764, #11766, #11768, #11769, #11770, #11772, #11777, #11778, #11826, #11836, #11847, #11852, #11853, #11854, #11855, #11872, #11876, #11879, #11880, #12033, #12043, #12091, #12095, #12151, #12153, #12154, #12156, #12194, #12195, #12196, #12204, #12267, #12268, #12274, #12337, #12338, #12339, #12427, #12428, #12430, #12431 | condizione ridondante × 37; sbilanciata × 10 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11834, #12023 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11692 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.2, Si<=1.2, Type<=1) [RHS<=3]` | #11691, #11775, #11890, #11892, #12100 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #12284 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #11693, #11699, #11705, #11771, #11773, #11813, #11835, #11848, #11856, #11865, #11893, #12021, #12241, #12272, #12273, #12290, #12331 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12432 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12076, #12190, #12275 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11697, #11833, #11858, #11870, #12017, #12099, #12340, #12346 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11698, #11706, #11829, #11842, #11862, #11863, #12224, #12250, #12342 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11885 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=3]` | #11701, #11704, #11871, #11945, #12291 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703, #11957, #12130 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11708, #11709, #11874 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12321 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #11713, #11875, #12165, #12313 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #11714, #11734, #12133, #12172 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173, #12174 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11717, #11718, #11743, #11744 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11720 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12142 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #11723, #11737, #12139 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11726, #11727, #11742 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11729, #11929, #12031, #12307 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11735, #11736, #12081 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12147 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11921, #11928, #12137, #12140 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12450 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #11745, #11919 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11746 `Ca <- (Al<=0.2, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12148 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11932 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11755, #11756 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #12389, #12452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #11944, #12381, #12451 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12277 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #11767, #12083, #12084, #12085, #12086, #12092 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11774, #11832, #11868, #12345, #12349 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #11839, #12106 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12478 `Ca <- (ID<=1, Na<=0.7, Si<=1.1) [RHS<=3]` | #11780, #12052, #12063, #12229 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12474 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #11781, #12048 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11783 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12010, #12161 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #11784, #12056, #12059, #12109, #12236, #12409 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11785, #11790, #12402, #12404, #12481 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #11787, #12111 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11794 `Ca <- (Al<=1.2, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=3]` | #11791, #12112, #12114, #12167 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12180 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #11797, #12405 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11800 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #12182, #12415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12416 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Si<=0.5) [RHS<=3]` | #11801, #12183, #12417 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #11803, #12003, #12419, #12422 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #11805, #12187, #12410 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12466 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11819, #11844, #11901, #11977, #12093, #12150, #12197, #12355, #12364, #12365, #12384, #12439 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11895 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=1.2, Type<=2) [RHS<=3]` | #11810, #11812, #11849, #11850, #11851, #11915, #12152, #12198, #12244, #12327, #12328, #12329, #12330, #12333, #12372, #12486 | condizione ridondante × 10; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #11946 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.3, Si<=0.1) [RHS<=3]` | #11811, #11935, #11943, #11947, #12269, #12403 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11814, #11815, #11821, #11894, #11907, #11975, #12242, #12332, #12335, #12437, #12446 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11816, #11897, #11902, #11906, #11978, #11981, #11992, #12191, #12245, #12247, #12262, #12336, #12373, #12436, #12440, #12483 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12271 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | #11817, #11866, #11878, #11896, #11911, #12219, #12225, #12243, #12251, #12252, #12254, #12258, #12259, #12295, #12334, #12485 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12279 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #11818, #11822, #11823, #11827, #11841, #11860, #11861, #11886, #11887 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #12094 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=3]` | #11820, #11824, #12192, #12493 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #12283 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11828, #11877, #12044, #12045, #12200, #12341, #12343, #12344, #12348, #12484, #12492, #12495 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830, #11831, #11867, #11869, #12201, #12494 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12105 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12292 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #11838, #12215 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12285 `Ca <- (K<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=3]` | #11843, #11859, #11864 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11846, #11988, #12101, #12294, #12354, #12394, #12460, #12461 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #12216, #12280, #12491 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11884 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #11913, #12047, #12435, #12447, #12490 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12202, #12249 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11898 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Na<=1.2, Type<=2) [RHS<=3]` | #11899, #11903, #12155, #12193, #12205, #12255, #12263 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12090, #12438 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11904, #11912, #11966, #11980, #11987, #12434, #12445 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12257 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #11910, #12261 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11916 `Ca <- (Al<=0.8, Na<=1, Si<=0, Type<=0) [RHS<=3]` | #11923, #11955, #12126 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11917 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12378 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #11920, #11956, #12129, #12145, #12395, #12464 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11927 `Ca <- (Al<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=3]` | #12176, #12385 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11951 `Ca <- (K<=0, Na<=1.2, Si<=0) [RHS<=3]` | #12050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11959 `Ca <- (Ba<=0, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #12144, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12221 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=3]` | #11960, #11979 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11961 `Ca <- (Ba<=0, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11963 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #12218, #12260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11973, #12441, #12442, #12443 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11982, #12352, #12359, #12382, #12488 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12226 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=3]` | #11985, #12444 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #11993, #12087, #12088, #12089, #12264, #12448 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11999 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #12001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12036, #12356 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12039 `Ca <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12496, #12497 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12061 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #12060, #12164, #12424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079, #12082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #12455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12135, #12391 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12308 `Ca <- (ID<=12, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #12157, #12162, #12163, #12319, #12320 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #12311 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=1) [RHS<=3]` | #12159, #12315 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12181 `Ca <- (Al<=0.8, Ba<=0, ID<=12, Si<=0) [RHS<=3]` | #12188, #12406, #12425, #12426 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #12206 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=3]` | #12449, #12458 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12477 `Ca <- (ID<=12, Na<=0, Si<=0.5) [RHS<=3]` | #12314 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #12501, #12579, #12584, #12604, #12605, #12606, #12608, #12627, #12833, #12846, #12865, #13251, #13351, #13359, #13420, #13562, #13566, #13602, #13606, #13607, #13610, #13718, #13719, #13723, #13796, #13880, #13928, #13929, #13930, #13958, #13965, #14056 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 2 | #12502 `Ca <- (Al<=0.1, ID<=12, Na<=0) [RHS<=2]` | #12580, #12817, #13306, #13539, #13909, #14038 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #13362 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12853 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #12854, #13102, #13639, #13876, #13961 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12506, #12510, #12642 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #12630, #12834, #13649 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13972 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #12508, #12840 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12509, #12513, #12515, #12516, #12542, #12792, #12793, #12795, #12842, #12843, #13262, #13279, #13284, #13295, #13534, #13681, #13910, #14016, #14024 | condizione ridondante × 15; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12511, #12551, #12845, #13949 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12818, #12831, #13285, #13286, #13296, #13888, #13983, #14065 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12519, #12585, #12587, #12588, #12590, #12592, #12593, #12823, #12824, #12825, #12827, #12828, #13297, #13300, #13537, #13685, #13889, #13890 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #12520, #12521, #12810, #13552, #13559, #13707, #13809 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #13560 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #13303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12548, #12835, #13304, #13942, #13982, #14063 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12526 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=2]` | #13264 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12528 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #12529, #13314, #13389 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12530 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #13460 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12532, #13214, #13783, #13865 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #12533, #12617, #13250, #13317, #13524, #13576, #13898 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #12695, #12726, #12746, #12898, #12930, #13213, #13277, #13379, #13511, #13638, #14043 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #13201, #13925, #14003 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #12690, #13219, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12538, #12710, #12745, #12904, #13004, #13206, #13320, #13401, #13417, #13421, #13520, #13737, #13903, #13904, #14046 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13907 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=2]` | #12539, #12689, #12727, #12752, #12993, #12994, #13006, #13212, #13221, #13222, #13325, #13380, #13391, #13397, #13637, #13785, #13792, #13908 | condizione ridondante × 14; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13722 `Ca <- (Al<=0.5, ID<=12, Si<=0) [RHS<=2]` | #12540, #12607, #13111, #13112, #13405, #13407, #13408, #13409, #13816 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #12543, #13946 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12547, #12832, #13975, #13981, #14095 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12549, #12836, #13970 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12550, #12552, #12837, #12839, #13287, #13950 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12553, #12555, #12560, #13428, #13540, #13543, #13682, #13691, #13692, #13741, #13742, #13747 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13436 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #12554, #13437, #13446, #13448, #13556, #13687, #13744 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12556, #12814, #13301, #13536, #13548, #13625, #13684, #13739, #13815 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12557 `Ca <- (ID<=12, K<=1.1, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #12558, #13299, #13545, #13557, #13694, #13699, #13749, #13750, #13807 | sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13870 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #12559 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #12561, #12807, #13278, #13441, #13547, #13553, #13554, #13693, #13698, #13705, #13708, #13709, #13711, #13810 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #13690, #13713, #13754 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12563 `Ca <- (ID<=12, K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12650, #13746 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #12564, #13549, #13550, #13701, #13702, #13703, #13704, #13706, #13753, #13812 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #12565, #13555, #13710, #13811 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12566, #13546, #13695, #13697, #13700, #13808 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12567 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #12601, #12767, #12782, #13388, #13582, #13623 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12761 `Ca <- (Al<=0.4, K<=0, Na<=0.7, Si<=0.3, Type<=2) [RHS<=2]` | #12570, #12571, #12760 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12830 `Ca <- (Al<=0.1, Ba<=1, K<=0, Na<=0.7, Si<=0.5) [RHS<=2]` | #12572, #12611 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12573 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #12574, #13236 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13066 `Ca <- (Ba<=0, Fe<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575, #13254 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13875 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #12577, #12633, #13342 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12578, #12632, #13339, #13341, #14054 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581, #13538 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #12772, #13561, #13570, #13618, #13619, #13624 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13298 `Ca <- (Ba<=0, ID<=10, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12586, #12591, #12826, #13280, #13281, #13288, #13290 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13103 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #12589, #12648, #13107, #13260, #13410, #13655 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12595 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #12602, #13418 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769, #13764, #13905 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12599 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #12600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12603 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #12770, #13224, #13229, #13266, #13267, #13568, #13580, #13584 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12610 `Ca <- (ID<=10, K<=1.2, Mg<=0, Si<=0.2) [RHS<=2]` | #12844, #13432 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12867 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12612, #13140, #13591 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13527 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=0) [RHS<=2]` | #12613, #12615, #12623, #12750, #12868, #12931, #12932, #12963, #12967, #12968, #12969, #12970, #13143, #13180, #13242, #13371, #13385, #13422, #13505, #13506, #13596, #13661, #13667, #13669, #13671, #13936, #13940, #13956, #14066, #14088, #14089 | condizione ridondante × 25; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13247 `Ca <- (Al<=0, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12614, #12621, #12622, #12917, #12957, #13517, #13528, #13666, #13933, #14090 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #12873, #13142, #13144, #13496, #13665, #13679, #14074 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485, #13588, #13662 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13986 `Ca <- (Ba<=0, Mg<=0.5, Si<=0, Type<=2) [RHS<=2]` | #12620, #12927, #12928, #13165, #13181, #13245, #13427, #13458, #13526, #13594, #13668, #13670, #13672, #13677, #14025 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #12625, #13423, #14091 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12628 `Ca <- (Al<=1.2, ID<=12, K<=0, Na<=0.6, Si<=1) [RHS<=2]` | #13648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12652 `Ca <- (Al<=1.1, ID<=7, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #12629, #12638, #13109, #13110, #13654, #13660 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12635 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #12634, #12637, #13652, #13653 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12636 `Ca <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #14020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12639, #13651, #13656 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13608 `Ca <- (Al<=0, ID<=12, K<=0.1, Na<=1.1) [RHS<=2]` | #12641, #12643, #13261, #13962 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12644 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #13657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12645 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #12654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13605 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.1) [RHS<=2]` | #12646, #13615 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12649 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Na<=0.5, Si<=0.5) [RHS<=2]` | #13263 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13105, #13353, #14053 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #12728, #13037, #13051, #13052, #13053 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13038 `Ca <- (Al<=1.1, Ba<=0, K<=0.2, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=2]` | #12656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13503 `Ca <- (Al<=0.7, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=2]` | #12657, #12658, #12666, #12667, #12675, #12731, #12732, #12733, #12739, #12749, #13031, #13034, #13043, #13050, #13056, #13456, #13490, #13495, #13500, #13501, #13504, #13508, #13817, #13818, #13819, #13853, #13856 | condizione ridondante × 15; sbilanciata × 12 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12659, #12660, #12716, #12717, #12857, #13019, #13020, #13197, #13204, #13216, #13452, #13454, #14011 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #12703 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #12661, #12662, #12663, #12665, #12708, #12725, #12755, #13028, #13058, #13062, #13402, #13404, #13462, #13467, #13514, #13820, #13839, #13861 | condizione ridondante × 12; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12738 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.2) [RHS<=2]` | #12664, #12715, #13018, #13398, #13923, #13924 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13845 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12668, #12670, #13136, #13141 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12669, #12869, #12893, #12894, #12918, #13022, #13138, #13139, #13463, #13473, #13512, #13521, #13837 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13243 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #12671, #13239, #13848 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13049 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #12672 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14002 `Ca <- (Al<=0.4, Ba<=1, K<=1, Mg<=0.3, Na<=0.9) [RHS<=2]` | #12674, #13200, #13202, #13488, #13842, #13927, #13997 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13895 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #12676, #12707, #12954, #12977, #12978, #13077, #13198, #13728, #13787 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12677 `Ca <- (Ba<=1, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12953, #13074, #13115 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13075 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #12678, #12975, #12991, #13076, #13085, #13098, #13116, #13117, #13118, #13149, #13151, #13152, #13158, #13160, #13177, #13179, #13191, #13192, #13390, #13400, #13849, #13855, #13862, #13867 | condizione ridondante × 18; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12679 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #12724, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12712 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #12680, #12887 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13932 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12693, #12971, #12972, #13196, #13987, #14082 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13630 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #12682, #13205, #13207, #13771, #13831, #13916, #13921, #13996 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12684, #12730, #13047, #13471, #13513, #13823, #13824, #13825, #13826, #13827, #13828, #13829, #13830, #13833, #13834 | condizione ridondante × 11; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12700 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #12685, #12989 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13733 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #12686, #13099, #13190, #13732, #13778, #13790 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12687, #12706, #12722, #12751, #12754, #12942, #13393 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12718 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12688, #12874 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12691, #12711, #13394, #13629, #13767, #13858, #13859, #13860, #14006 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13375 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #12692, #12701, #12775, #12929, #13005, #13079, #13578, #13795, #13797, #14034, #14035, #14041 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13931, #13985 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #13090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12697 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #13095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13122, #13173, #13507 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13906 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #12699, #13736 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12705, #12734, #12735, #12736, #12753, #12757, #12905, #12907, #12908, #13148, #13189, #13491, #13493, #13518, #13635, #13756 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #13097 `Ca <- (K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12709, #12990, #13091 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13011, #13054, #13064, #13912, #13913 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12714, #12912, #12913, #13127, #13759 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12723 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12719, #12877, #12921, #12926, #12933, #13169, #13395, #13475 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12720 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #13164, #13852 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14047 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #12995, #14039 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #12756, #13484, #13636, #13777 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #12923, #12940, #12941, #12943, #13057, #13170, #13176, #13187, #13499, #13502 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12743, #12890, #12910, #12935, #13055, #13125, #13126, #13128, #13133, #13159, #13857 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12758, #12864, #14071, #14077 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13252 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #12759, #12765, #13581, #13621 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13646 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #12763, #12764, #12768, #13227, #13233, #13579 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12773 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0.6, Type<=0) [RHS<=2]` | #12778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12780 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12781 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #13620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13572 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #12785 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12787 `Ca <- (Al<=0.4, K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #12788 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12791 `Ca <- (ID<=12, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #13577, #13603 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12794 `Ca <- (Al<=0.7, ID<=12, Mg<=0, Na<=0.4) [RHS<=2]` | #13740 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12796 `Ca <- (Al<=0, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=2]` | #14015 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #12821, #12848, #12849, #12850, #13282, #13294, #13367, #13429, #13430, #13535, #13641, #13683, #13726, #13738, #13955, #13974, #13979, #13980, #14092, #14093, #14094 | condizione ridondante × 21; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #13696, #13945, #14017 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12804 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #14018 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12815, #13748 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13544, #13715, #13716, #13814 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13973 `Ca <- (Al<=0.2, ID<=12, K<=0, Si<=0.7) [RHS<=2]` | #12819 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #12820, #13355, #13874, #13959 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13978 `Ca <- (Al<=0.8, ID<=2, K<=0, Si<=1.1) [RHS<=2]` | #12822, #13642, #13643, #13976 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13564 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #12829, #13563 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12838, #13869, #14062 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13872 `Ca <- (ID<=6, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #12841, #13108, #13650, #13686, #13743 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #12851, #13361, #13647, #13960 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12856, #12899, #13134, #13479, #13843 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #12858, #13008 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #13046, #13060 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12861, #13786 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13274 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #12862, #13316, #13329 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12863 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #12866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12870 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.9, Si<=0.3) [RHS<=2]` | #12897, #12924, #12925, #13012, #13129, #13146, #13182, #13183, #13185, #13186, #13593, #13598, #13835, #14067 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12872 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #12915, #12916, #13023, #13042, #13131, #13184, #13663, #13675, #13676, #13838, #14072 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12889 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #12878, #13135, #13476 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12885, #13478, #13481 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13530 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12881, #12883, #13147, #13238 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12882 `Ca <- (Al<=1.1, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #12937, #13480, #13482 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13847 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13457 `Ca <- (Al<=1.2, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #12888, #13515 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #12892, #13014, #13015, #13188 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12903 `Ca <- (Al<=0.7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=2]` | #12900, #12902, #13121, #13123, #13157, #13171, #13172, #13174, #13175 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12906 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.3, Si<=1.2) [RHS<=2]` | #12909, #12938, #13013, #13035, #13036, #13120, #13124, #13492, #13863 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13822 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13137, #13166, #13846 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #12919, #13167, #13220 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13168 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #12936, #13531 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12946, #14031, #14044 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13082 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #12955, #13081, #13084, #13087, #13119 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12956, #12983 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13248 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13237 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12959, #13780 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14026 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #12961, #13381, #13472 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13902 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #12964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13988 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13194, #13195, #13425, #13426, #13937, #13939, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12982 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=3) [RHS<=2]` | #12997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12987 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12992, #13211, #13326, #13900, #14004 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12999 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=2]` | #13000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13798 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080, #13372, #13794, #14027 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13844 `Ca <- (Al<=1.1, Ba<=1, Mg<=0.1, Na<=1.2, Si<=0.3, Type<=4) [RHS<=2]` | #13007, #13009, #13027 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13592 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=2]` | #13010, #13599 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13510 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=2]` | #13017, #13059 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13024 `Ca <- (Al<=0.2, Ba<=1, K<=1.2, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #13048, #13840, #13866 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595, #13674 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #13030, #13851 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13487 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.4) [RHS<=2]` | #13033, #13040 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13044, #13061, #13208, #13632, #13917, #13919, #13920, #13922, #14009 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #14010 `Ca <- (Al<=0.3, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13519 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13063, #13832 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13255 `Ca <- (Fe<=0, ID<=1, K<=1.2, Na<=0.7, Si<=1.1) [RHS<=2]` | #13065, #13069, #13071, #13533 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13092 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #13073, #13088, #13089, #13093, #13114, #13153, #13154, #13161, #13162, #13163, #13178, #13763, #13779, #13782, #13850 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #13086 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=2]` | #13094, #13770 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #13096, #13231, #13268, #13374, #13571, #13793, #13799, #13800, #14045 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13882 `Ca <- (ID<=12, K<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #13100, #13343 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13101 `Ca <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13340, #13348, #13349 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13106 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13494 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13132, #13841 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #13145, #14070 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13899 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #13155, #13769 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13199, #13755, #13773, #13774, #13791 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13203 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #13451, #13464, #13465, #13466 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13775, #13789 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13776, #13788 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13459 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Si<=1.2) [RHS<=2]` | #13217, #13461, #14012 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13218, #13628 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13244 `Ca <- (Al<=0.2, K<=0.4, Mg<=1, Si<=0.2) [RHS<=2]` | #13522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13256, #13406, #14051 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13276, #13330, #13331, #14013 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13271, #13993 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13766, #13915, #13999, #14000 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13273 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #13633, #13765 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13275 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #14001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13289, #13714, #13813 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13313 `Ca <- (Al<=0.2, K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #14042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13901, #14032 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #14008 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13324, #13334, #13634, #13757, #13758, #13760, #13761, #13762, #13772 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13354 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #13345 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13363 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13352, #13887, #14052, #14057 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #14060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13509 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13399, #13403 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13416 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13567, #14040 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13541, #13614, #13873 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13443 `Ca <- (ID<=3, K<=0.6, Mg<=1.2, Na<=1) [RHS<=2]` | #13542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13445, #13551, #13751 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13453 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13486, #14087 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13989 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #13468, #13678 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13470 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #13483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13477 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #13516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13712, #13752 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13565 `Ca <- (Al<=0, K<=0, Na<=0.9, Si<=1.2) [RHS<=2]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #13587, #14079, #14080 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13590 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #13589, #13597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13673 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #13600, #13601, #13664, #13680 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13611, #13977 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13616 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #13883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13911, #13914, #13918, #13995, #14007 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13644 `Ca <- (ID<=4, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13984 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #13891 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13689 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13727 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #13893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992, #13994 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13854 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Na<=1.2, Si<=0.6, Type<=4) [RHS<=2]` | #13926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13963, #14064 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #13885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13990 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #13991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14096 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #14097, #14098, #14123, #14126, #14130, #14131, #14132, #14141, #14148, #14154, #14156, #14160, #14181, #14206, #14207, #14220, #14221, #14236, #14237, #14246, #14251, #14268, #14270, #14274, #14307, #14323, #14327, #14331, #14337, #14370, #14371, #14372, #14373, #14376, #14387, #14390, #14395, #14396, #14400, #14401, #14402, #14458, #14467, #14524, #14526, #14528, #14529, #14536, #14577, #14578, #14587, #14595, #14603, #14623, #14636, #14643, #14652, #14653, #14670, #14679, #14687, #14688, #14705, #14732, #14744, #14784, #14819, #14849, #15151, #15170, #15193, #15198, #15208, #15209, #15227, #15234, #15238, #15260, #15272, #15302, #15303, #15305, #15311, #15313, #15323, #15337, #15352, #15394, #15427, #15440, #15447, #15448, #15449, #15451, #15493, #15494, #15495, #15517, #15522, #15549, #15553, #15559, #15566, #15590, #15594, #15595, #15596, #15597, #15598, #15660, #15662, #15668, #15671, #15675, #15681, #15683, #15707, #15743, #15759, #15765, #15770, #15776, #15783, #15784, #15792, #15802, #15838, #15851 | condizione ridondante × 117; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #15766 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #14099, #14375 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14100, #14103, #14104, #14366, #14369, #14378, #14708, #14709, #15229, #15767 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14710 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15771 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #14105, #14399, #15274 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14128, #14218, #14309, #14624 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14110, #14205, #14310, #14644 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14112, #14125, #15301 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14114, #14267, #14365, #14500, #15239 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14501 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14117, #14278, #14308, #14312, #14508, #14645, #15246, #15749 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14118 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14139, #14313, #14579, #15678 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15306 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #14120, #14143, #15190, #15191, #15249, #15250 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14145 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14121, #14260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14122, #14628, #14635 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14290, #14315, #14625 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14129, #14137, #14318, #15241 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15343 `Ca <- (ID<=3, K<=1.2, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14133, #14200, #14275, #14276, #14531, #14534, #15187, #15254, #15345, #15350, #15434, #15670 | sbilanciata × 6; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #14134, #14157, #14158, #14161, #14162, #14163, #14180, #14324, #14329, #14530, #14532, #14638, #14697, #15181, #15219, #15221, #15228, #15236, #15244, #15247, #15349, #15351, #15429, #15554, #15556, #15563, #15742, #15747 | condizione ridondante × 28 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14316, #14317, #15240 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14136 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14521, #14592, #15255, #15273 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14140 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14149, #14150, #15185 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15300 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14146 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14147 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #14228, #14505, #15233, #15259, #15269, #15271 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15324 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #14152, #14265, #14357, #14470, #15140, #15419, #15443, #15452, #15453 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #14898, #14921, #15377, #15393, #15706, #15815, #15816 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15371, #15392, #15415, #15620, #15814, #15836 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14165, #14189, #14702, #15606 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14690 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14166, #14254, #14259, #14609, #14632 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14168 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14170 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.6, Si<=1.2) [RHS<=1]` | #14169, #14171, #14174, #14657, #14659, #14660, #14661, #14662 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14172 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #14173, #14188, #14217, #14245, #14568, #14663, #14664, #14665, #14666, #14696, #15202, #15245 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14713, #14714, #14715, #14721, #15507, #15508, #15605, #15607, #15610 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14178 `Ca <- (Al<=0, Ba<=0, ID<=9, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14215, #14296, #14557, #14569, #14667, #14676, #15425, #15544, #15546 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14243, #14247, #14545, #14614, #14677 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15505 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14183, #14190, #14271, #14408, #14409, #14411, #14537, #14539, #14669, #14706, #14722, #14723, #14724, #15222, #15253, #15270, #15334, #15348, #15428, #15518, #15562, #15576, #15663, #15754, #15755, #15772, #15782, #15787, #15910, #15911, #15912, #15913 | condizione ridondante × 25; sbilanciata × 7 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14241, #14244, #14550, #14611, #14684, #15212, #15265 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14185 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14546, #14685 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14240, #14242, #14249, #14608, #14689 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14191, #14203, #14281, #14549, #14554, #14556, #14647, #14654, #14655, #14672, #14686, #14695, #15180, #15552, #15574, #15603, #15604, #15613, #15616, #15687, #15713, #15738, #15739 | condizione ridondante × 23 |
| RHS=Ca, soglia 1 | #15547 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14194, #14224, #14286, #14287, #14292, #14300, #14498, #14585, #14586, #14627, #14639, #14641, #15693 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14195, #14223, #14238, #14606, #15188, #15189, #15257, #15339, #15347, #15558 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #14222, #15028, #15176, #15182, #15199, #15220, #15256, #15336, #15341, #15342, #15664 | condizione ridondante × 9; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14199 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #14297, #14499, #14517, #15175 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14201, #14535, #15435, #15500, #15564, #15565, #15599 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14202 `Ca <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14367, #14553, #14555, #15545, #15548, #15551, #15614 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15166 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.9) [RHS<=1]` | #14204, #14993, #14994, #15030, #15167, #15168, #15171, #15321, #15322, #15423, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14208, #14210, #14211, #14213, #14214, #14216, #15329, #15454, #15617 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14328 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #14209, #14219, #14330, #14576, #14692, #14703, #15183, #15697 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14212 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.2) [RHS<=1]` | #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15192 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14226, #14583, #14598 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14235, #14589, #14602, #15258 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15335 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14229, #15433, #15436, #15501, #15577 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14607 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14230, #14239, #14552 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14231 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #14613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15205 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14232, #14234, #14597, #14599, #15225, #15261, #15263 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15223 `Ca <- (ID<=6, K<=1.2, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233, #14590, #15196, #15262 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14248 `Ca <- (Al<=0.6, Ba<=0, ID<=11, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #14616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15197 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14250, #14289, #14301, #14514, #14622, #14640 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14252 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14255, #14630, #14633 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14253, #14564, #14565, #14566, #14567, #14631, #14648 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14256 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15561 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #14257, #14637, #15560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15224 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #14258, #14600, #15211, #15266 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14262, #14476 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14263 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14264, #14266, #14479, #14480, #14487, #14488, #14649, #14917 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15520 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #14269, #14397, #14680, #15781 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14527, #15338, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14277 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14295, #14299, #14507, #14511, #14516, #15163, #15330, #15748 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14279, #14280, #14509, #15178, #15325, #15750 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14282 `Ca <- (ID<=11, K<=0.5, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14283, #14284, #14285, #14510, #14513, #14610, #14620, #15720 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14570 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14291, #14601, #14619, #15328 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14293 `Ca <- (ID<=12, K<=0.3, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #15729, #15733, #15740 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15201 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14294, #14515, #15686, #15688, #15691 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14305 `Ca <- (ID<=12, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14303, #14304, #15718, #15723, #15724, #15730, #15734 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14314 `Ca <- (Al<=0.7, ID<=12, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #14503, #15677 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14320 `Ca <- (Al<=0.1, K<=1.2, Na<=0, Type<=0) [RHS<=1]` | #15283, #15287, #15580, #15588 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14332, #14334, #14343, #14344, #14345, #14346, #14356, #14358, #14361, #14363, #14766, #14775, #14776, #14777, #14786, #14895, #14919, #14985, #15033, #15061, #15062, #15148, #15354, #15372, #15379, #15471, #15472, #15473, #15475, #15487, #15488, #15527, #15635, #15800, #15866, #15868 | condizione ridondante × 34; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15158 `Ca <- (Al<=1, K<=0, Mg<=1.2, Si<=0) [RHS<=1]` | #14333, #14469, #14484, #14485, #14731, #15442, #15455, #15892 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14335 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14338, #14802, #15406 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15160 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #14336, #14355, #14746, #14747, #14748, #14767, #14863, #15466, #15709, #15863, #15901 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14412, #14893, #15465 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #14349, #15462, #15794 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15161 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #14341, #14350, #14359, #14797, #14833, #15150, #15362, #15364, #15467, #15533, #15843, #15859, #15876, #15893 | condizione ridondante × 10; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14351 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14443, #14794 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14763 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14758, #14906, #15038 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14442, #14907, #15040 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14729, #15117, #15541, #15895 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15762 `Ca <- (Al<=0.3, ID<=12, K<=0, Si<=0.2) [RHS<=1]` | #14368, #14642, #14656 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14374 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14377, #14379, #14380, #14407, #14558, #15230 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14384 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.4, Si<=1.2) [RHS<=1]` | #14712, #15172 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14385 `Ca <- (Al<=0.1, ID<=11, K<=0, Na<=0.4, Si<=1.2) [RHS<=1]` | #14386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14388 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #14393, #15277 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14389 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #14391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15785 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #14392, #15778 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15515 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #14398, #15758 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15314 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #14403, #15315 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15773 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #14406 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15521 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #14410, #15788 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414, #14896, #14939, #14975, #15366, #15618 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14423, #14435, #14915, #14924, #14958 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14970 `Ca <- (Al<=1.1, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.8, Si<=0.4) [RHS<=1]` | #14417, #14441, #14925 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14418, #14912, #14942 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14932 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #14419, #15479, #15480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14422, #14427, #14956, #14977 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14949 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #14424, #14425, #14945, #14968 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15700 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=1]` | #14426, #14436, #14440 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428, #14940 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14429 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14430 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #14432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14741 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14437, #14781, #14976, #15031, #15065, #15622, #15809 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15376 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.8) [RHS<=1]` | #14438, #14439, #14447, #14910, #14967, #14990, #15373, #15378, #15380, #15469, #15478, #15481, #15486, #15645 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14753, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15861 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14982 `Ca <- (Al<=0.2, Ba<=1, K<=1, Mg<=0.7, Na<=1.2, Si<=0.3) [RHS<=1]` | #14445, #14446 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15011, #15086, #15648 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #15024 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15156 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Si<=0) [RHS<=1]` | #14455, #14785, #14837, #14862, #14865, #14869, #15007, #15708, #15833, #15834 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14457, #14462, #14734, #14742, #14822, #14879, #14880, #15015, #15016, #15090, #15098 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #14459 `Ca <- (Ba<=1, K<=0, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=1]` | #14829, #15320 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14460 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=1]` | #14769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15828 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #14463, #14464, #14468, #15410, #15808 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15797 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #14465, #15805 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #14482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14483, #14737, #14745, #14828, #15862 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15137 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #14486, #14495, #14778, #14808, #14838, #14871, #14875, #14883, #15141, #15289, #15374, #15445, #15591, #15830, #15832, #15837, #15846, #15847 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 1 | #15290 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #14494, #14774, #14791, #14839, #14979, #14980, #15060, #15367, #15382 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15242 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14502 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15194 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.1, Si<=0.6) [RHS<=1]` | #14506 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15235 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14518 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14519, #14716, #14717, #14718, #14719, #14720, #15509, #15512, #15611, #15612, #15719, #15907, #15908 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #14522 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #15284, #15286, #15812 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15437 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15309, #15438, #15669, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #14540, #14698, #14699, #14725, #14726, #15665, #15757, #15779, #15915 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14542 `Ca <- (ID<=12, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #14541, #14562, #14673 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14681 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14544, #14646, #14682 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14547 `Ca <- (ID<=7, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15213, #15267 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15179 `Ca <- (ID<=7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14548, #15203 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15503 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #14551, #15661, #15763 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14559 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #15674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15543 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14561 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #15721 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15698 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #14572 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14574 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #14573, #14575, #14617 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14580 `Ca <- (Al<=0.3, ID<=12, K<=0.3, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14582 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15164 `Ca <- (Al<=0.5, Ba<=0, K<=0, Na<=0) [RHS<=1]` | #14584, #14594, #14604, #14605, #14650, #14711, #14727, #14820, #14821, #14992, #15184, #15232, #15237, #15251, #15268, #15296, #15383, #15417, #15430, #15492, #15516, #15519, #15575, #15673, #15679, #15682, #15791, #15818, #15835, #15854 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #14651 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #14591 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14593, #15204 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15248 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=1]` | #14596 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15206 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #14612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #14618, #14704, #15326, #15608, #15690, #15715, #15716, #15717, #15727, #15731, #15735 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14621 `Ca <- (Al<=1.2, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15692, #15725, #15726, #15728 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15327, #15736, #15737 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15680 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #14629, #15676 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14671 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=1.2, Si<=1.1) [RHS<=1]` | #15550, #15602, #15615 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15752 `Ca <- (Ba<=0, ID<=12, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #14691, #15510, #15511, #15609, #15753, #15914 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15756 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14694, #15909 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #15865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14735, #14739, #14743 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14740 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15388 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14770, #14771, #15381, #15387 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #14780 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14782, #14783, #15064, #15066, #15067 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14756 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14755, #14811, #15039 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14904 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14905 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14815 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14761, #14908, #14927, #15891, #15900, #15905 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14834 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=1, Si<=0.1) [RHS<=1]` | #14764, #14798, #14914 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14765 `Ca <- (Al<=1.2, K<=0.3, Mg<=0.7, Na<=0.8, Si<=0) [RHS<=1]` | #14773, #14841, #14872, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14772 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #15389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15063, #15386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14790, #14832, #15075, #15116, #15118, #15119, #15402, #15644, #15896 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15404 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #14810, #14946 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14799 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #14805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14902 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14806 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14801, #15405 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15149 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14803, #14807, #14812, #14814, #14831, #14963, #15317, #15370, #15407 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14813 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14809, #15408 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #14938, #15396, #15640 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14817 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14824 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #14957, #14978 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15115, #15414, #15418, #15654 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15592 `Ca <- (K<=0.3, Mg<=1, Na<=0.3, Si<=0) [RHS<=1]` | #14827, #14846, #15831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14830 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14973 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #14840 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14842 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14843 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #15421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14844 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #15894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15655, #15656, #15657 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15845 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #14851, #14866, #14937, #15397, #15639 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15694 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #14852, #14857, #15043, #15051, #15625 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15825 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14855 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15129 `Ca <- (K<=1.2, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #14861, #14870, #15008, #15009, #15010, #15130, #15131, #15710, #15711, #15789, #15874, #15887, #15888, #15898 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14867, #14884, #15365 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15824 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=0.4) [RHS<=1]` | #14868, #14885 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15827 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14873 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14890 `Ca <- (Al<=1.2, Ba<=1, K<=0, Mg<=1.2, Na<=0.8, Si<=0.3) [RHS<=1]` | #14887, #14888, #14889, #14894, #15463 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #14901, #15464, #15491 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14897, #14918, #14935, #15474, #15476, #15477, #15482 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14903 `Ca <- (Al<=0.6, Ba<=1, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #14930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14923, #14934 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14913 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #14920, #15636 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15572 `Ca <- (K<=0.1, Mg<=1.2, Na<=0, Type<=0) [RHS<=1]` | #14916, #14943, #15021 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15807 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14933, #14955, #14964 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14936 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=1]` | #14944, #14951, #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #15484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14950, #14954 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15806 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14952, #14953 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15790 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #14971 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15409, #15483 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15490 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1, Si<=0.3, Type<=3) [RHS<=1]` | #14984, #14986, #15489 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14987 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15385 `Ca <- (Al<=0.1, Ba<=0, Mg<=1, Na<=0.7, Si<=0.7) [RHS<=1]` | #14988, #15705 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15361 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #14989, #15532, #15811 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14995 `Ca <- (K<=0, Mg<=1.1, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14998, #15006, #15027, #15122, #15579 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14997 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #14996, #15002, #15005, #15102, #15106, #15110, #15120, #15121 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15000, #15001, #15583 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15023 `Ca <- (K<=0.2, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15003, #15013, #15109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107, #15582 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15897, #15899 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15025, #15099, #15103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15104, #15111 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15100, #15101, #15105 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15076 `Ca <- (Al<=0.3, K<=0.3, Mg<=1, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15034, #15071, #15081, #15638, #15641 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #15036 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15035, #15052 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15903 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15037 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15587 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15041, #15042, #15044, #15045, #15046, #15048, #15049, #15133, #15585, #15623, #15624, #15626, #15627 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15132 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15047, #15530, #15531, #15578, #15628, #15871, #15878 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15885 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15050 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15631 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15054, #15055, #15056 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15875 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #15057, #15059, #15087, #15538, #15633, #15649, #15886 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15058 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15068, #15078, #15091, #15113, #15647 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15069 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15093, #15094, #15621, #15651 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15072 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #15070, #15637 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15883 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #15073, #15529, #15534, #15535, #15536, #15537, #15540, #15629, #15869, #15870, #15877, #15879, #15880, #15884, #15889, #15890 | sbilanciata × 12; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15077 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15872 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15082, #15523, #15539, #15646, #15858 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15528 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #15124, #15867 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15904 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15128 `Ca <- (K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15873 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15134 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #15586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15159 `Ca <- (Al<=0.2, K<=0, Mg<=1.2, Si<=0.1) [RHS<=1]` | #15444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15186 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #15218, #15685, #15689 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15264 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #15210, #15243 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #15215 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15310 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #15279, #15312 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15304 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15601, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15384 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=1]` | #15703 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15395 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15844 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #15412 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15426 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15431 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #15432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15468 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #15470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15504 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #15768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15581 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #15906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15589 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #15842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15821 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #15653 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15699 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #15701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15801 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0) [RHS<=1]` | #15704 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15714 `Ca <- (Al<=0.9, Ba<=0, ID<=12, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.5) [RHS<=1]` | #15741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15722 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15769 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #15786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #15817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15826 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #15839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15881 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #15882, #15902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #15916 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #15917, #15918, #15919, #15920, #15921, #15922, #15923, #15925, #15930, #15936, #15937, #15938, #15939, #15940, #15941, #15942, #15943, #15946, #15947, #15948, #15949, #15950, #15951, #15958, #15961, #15962, #15963, #15964, #15965, #15966, #15969, #15970, #15971, #15972, #15974, #15975, #15976, #15977, #15981, #15982, #15983, #15984, #15987, #15988, #15989, #15990, #15991, #15992, #15993, #15994, #15995, #15996, #15999, #16001, #16005, #16006, #16007, #16008, #16009, #16010, #16012, #16013, #16014, #16016, #16017, #16018, #16019, #16020, #16021, #16022, #16023, #16032, #16034, #16037, #16040, #16044, #16045, #16046, #16047, #16051, #16053, #16054, #16055, #16056, #16057, #16059, #16061, #16063, #16064, #16065, #16066, #16067, #16068, #16069, #16070, #16071, #16072, #16073, #16074, #16075, #16076, #16077, #16078, #16080, #16086, #16088, #16089, #16090, #16091, #16092, #16093, #16095, #16098, #16099, #16101, #16102, #16104, #16105, #16106, #16108, #16115, #16118, #16122, #16123, #16124, #16125, #16126, #16127, #16128, #16129, #16130, #16131, #16132, #16134, #16135, #16140, #16143, #16146, #16151, #16166, #16169, #16173, #16176, #16178, #16180, #16182, #16187, #16194, #16199, #16201, #16203, #16205, #16208, #16212, #16214, #16219, #16221, #16230, #16234, #16236, #16241, #16245, #16248, #16250, #16252, #16256, #16258, #16281, #16283, #16285, #16290, #16292, #16294, #16333, #16335, #16341, #16344, #16346, #16348, #16356, #16358, #16363, #16366, #16369, #16372, #16376, #16378, #16381, #16384, #16386, #16390, #16392, #16398, #16402, #16404, #16409, #16418, #16421, #16423, #16425, #16428, #16431, #16436, #16438, #16444, #16446, #16451, #16452, #16453, #16454, #16459, #16461, #16462, #16465, #16467, #16469, #16470, #16471, #16472, #16473, #16474, #16476, #16478, #16479, #16481, #16482, #16484, #16487, #16488 | condizione ridondante × 225; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #15926, #15978, #15986, #16192, #16233, #16480 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15931, #16030, #16189 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #15956 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15967, #15985, #16062, #16168, #16188, #16207, #16237, #16368, #16432, #16441, #16458, #16466, #16468 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #15997 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #15957, #15979, #16036, #16041, #16043, #16048, #16049, #16052, #16079, #16082, #16083, #16084, #16085, #16094, #16100, #16116, #16119, #16120, #16138, #16141, #16156, #16164, #16175, #16216, #16218, #16224, #16226, #16280, #16286, #16289, #16336, #16339, #16362, #16379, #16411, #16443, #16448, #16492, #16493 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #15998 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16050, #16121, #16152 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16000 `Ca <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16223 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16002, #16149, #16150, #16155, #16190, #16191, #16279, #16338, #16359, #16360, #16364, #16395, #16414, #16494 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16035 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #16058, #16081, #16103 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16039 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Na<=0.7) [RHS<=0]` | #16042, #16117, #16217, #16229 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #16133 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #16139, #16142, #16144, #16147, #16165, #16167, #16172, #16174, #16177, #16179, #16181, #16183, #16193, #16196, #16200, #16202, #16204, #16206, #16211, #16213, #16215, #16220, #16222, #16231, #16235, #16240, #16242, #16247, #16249, #16251, #16253, #16257, #16260, #16282, #16284, #16287, #16291, #16293, #16329, #16334, #16337, #16343, #16345, #16347, #16353, #16357, #16361, #16365, #16367, #16371, #16373, #16377, #16380, #16382, #16385, #16389, #16391, #16393, #16403, #16407, #16413, #16419, #16422, #16424, #16427, #16430, #16435, #16437, #16439, #16445, #16447 | condizione ridondante × 66; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #16288 `Ca <- (ID<=2, K<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #16145, #16185, #16405 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16148 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #16330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16153 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #16160, #16331, #16332, #16349 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16154 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16450 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #16161, #16238, #16246, #16351 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #16163 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #16162, #16352 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16225 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16170, #16171, #16209 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16255 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #16261, #16270, #16274, #16311, #16312, #16313, #16316, #16322 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16269 `Ca <- (Al<=0, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=1) [RHS<=0]` | #16308, #16321, #16324 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16300 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #16314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16350 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16429 `Ca <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #16355 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16383 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16498 `Ba <- (Ca<=12) [RHS<=3]` | #16496, #16500, #16501, #16502, #16504 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16844 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #16508 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16509 `Ba <- (Al<=0, Na<=1.2, Si<=0.7) [RHS<=2]` | #16547, #16657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669, #16834 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16519, #16520, #16521, #16523, #16593, #16644, #16645, #16684, #16719, #16767, #16790, #16792, #16798, #16810, #16830, #16851 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16571 `Ba <- (K<=1.2, Na<=0.2, Type<=3) [RHS<=2]` | #16522, #16573, #16717, #16738, #16747 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16643 `Ba <- (Al<=0.4, K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16525, #16583 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16528 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #16801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16679 `Ba <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #16529, #16638 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16530, #16602, #16603, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16599 `Ba <- (Al<=0, Mg<=1.2, Type<=1) [RHS<=2]` | #16533, #16774, #16793, #16826, #16829 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16535, #16538, #16541, #16575, #16642, #16646, #16647, #16749, #16754, #16807, #16808, #16811 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16731 `Ba <- (K<=0.4, Si<=1.2, Type<=1) [RHS<=2]` | #16536, #16577, #16601, #16606, #16633, #16637 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16639, #16665, #16713 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16543, #16544, #16715, #16751 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16545, #16619, #16743 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16697 `Ba <- (Al<=0.4, K<=1.2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16548, #16588, #16628 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16560, #16561, #16721, #16724 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16782 `Ba <- (Ca<=2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | #16550, #16582, #16620, #16627, #16710 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16576, #16655 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16553, #16565, #16653, #16664, #16707, #16709, #16813 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16563 `Ba <- (Al<=0.6, K<=1.2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16623 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16555 `Ba <- (Al<=0.2, K<=0.8, Na<=1.1, Si<=0.8, Type<=4) [RHS<=2]` | #16621, #16722 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16698 `Ba <- (Al<=0.5, K<=0.7, Na<=1.2, Si<=0.1) [RHS<=2]` | #16564, #16570, #16624, #16660, #16661, #16699, #16702, #16772, #16776 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16566 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569, #16631 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16580 `Ba <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=2]` | #16572, #16675, #16716 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16765 `Ba <- (K<=0.1, Mg<=1.2, Type<=2) [RHS<=2]` | #16574, #16591, #16739 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708, #16817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16672 `Ba <- (Ca<=3, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16600, #16605, #16714, #16728, #16733, #16818 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16762 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.2) [RHS<=2]` | #16581, #16632, #16654, #16685, #16689, #16763, #16778 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16630, #16701 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16696 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #16589, #16693, #16695 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16594, #16635, #16651, #16705, #16706, #16712, #16752, #16753, #16755, #16781, #16784, #16786, #16787 | condizione ridondante × 13 |
| RHS=Ba, soglia 2 | #16595 `Ba <- (Ca<=2, ID<=12, Si<=0.7) [RHS<=2]` | #16681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16741 `Ba <- (Al<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16597, #16663, #16837 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16678 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #16598, #16720, #16809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16607, #16618, #16750, #16785 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16819 `Ba <- (K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16608, #16656, #16729, #16788, #16852 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16839 `Ba <- (Ca<=3, K<=0.2, Si<=1.2) [RHS<=2]` | #16617, #16730, #16820 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16659 `Ba <- (Al<=0.1, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16636, #16662, #16764 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16779 `Ba <- (Mg<=1.2, Si<=0) [RHS<=2]` | #16670 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16676, #16677, #16683, #16691, #16692, #16761 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16797 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #16703, #16760 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16745 `Ba <- (ID<=12, K<=0.1, Mg<=1.2) [RHS<=2]` | #16758, #16783 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16756 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.2) [RHS<=2]` | #16746, #16769, #16791 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16795, #16796 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16825 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=2]` | #16805, #16831 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16847 `Ba <- (K<=0.1, Si<=1.2) [RHS<=2]` | #16849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16854 `Ba <- (Al<=0.7, ID<=12, Na<=0) [RHS<=1]` | #17335, #17424 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16856 `Ba <- (Al<=0.1, ID<=3, Na<=1.2) [RHS<=1]` | #16989, #17227, #17336 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17427 `Ba <- (ID<=1, K<=1.2, Na<=0.6) [RHS<=1]` | #16857, #17486 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17412 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=1]` | #16860, #16883, #16940, #17265, #17328, #17330, #17416, #17417, #17464 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16861 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=1.2, Type<=4) [RHS<=1]` | #16889, #16916 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #16951, #17053, #17065, #17235, #17240, #17305, #17543 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #16959, #17058, #17245, #17247, #17546 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16865, #16879, #16934, #16968, #17060, #17073, #17250, #17281, #17298, #17341, #17395, #17484 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #17242 `Ba <- (Al<=0.4, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #16866 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17539 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.2) [RHS<=1]` | #16867, #16931, #16932, #17054 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17535 `Ba <- (Al<=0.7, ID<=10, K<=1.2, Si<=0.8) [RHS<=1]` | #16868, #17351 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16869, #16933, #16982, #17150, #17152, #17352 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #17091, #17092, #17109, #17153, #17154, #17155, #17386, #17565 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17156, #17332 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16875 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #17093, #17141, #17387 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #17309 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #16880, #16956, #17059, #17072, #17230, #17285, #17455 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17284 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #16881, #16882, #17338, #17396 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #17447, #17448, #17497 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16927 `Ba <- (Ca<=0, K<=0.3, Na<=0.5, Si<=0.9) [RHS<=1]` | #16885, #17118, #17119, #17421 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16886, #17120, #17121, #17122, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17137, #17138, #17139, #17345, #17445 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17516 `Ba <- (Ca<=0, K<=0.1, Mg<=1.2) [RHS<=1]` | #16887, #17446, #17452 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17273 `Ba <- (Al<=0.2, ID<=12, K<=0.1, Type<=0) [RHS<=1]` | #16888, #17531 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16890, #17077 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17415 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.8) [RHS<=1]` | #16891, #16892, #17078, #17355, #17356, #17518 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17453 `Ba <- (K<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16898, #16948, #17014, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16899, #16974 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16984, #16985, #16986, #17191, #17192, #17388, #17514 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #16903, #17552 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17110 `Ba <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1]` | #16905, #17136, #17205 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16915, #16944, #16973, #17004, #17213, #17317, #17589 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #17325 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #16907, #17029, #17030, #17032, #17037, #17039, #17043, #17159, #17160, #17161, #17162, #17165, #17166, #17167, #17180, #17181, #17266, #17267, #17300, #17358, #17360, #17361, #17362, #17364, #17457, #17465, #17466 | condizione ridondante × 26; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #16910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17112 `Ba <- (Ca<=1, K<=0.4, Mg<=0.7, Si<=0.9) [RHS<=1]` | #16909, #16914, #17113, #17209, #17490 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17079, #17082, #17084, #17085, #17090, #17098, #17114, #17218, #17331, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #17507 `Ba <- (Al<=0.3, Mg<=1, Si<=1.2, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17506 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17314, #17320 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16920 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #17271, #17471 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #16922, #17269, #17311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16941, #16943, #17270, #17315, #17468, #17469 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17015 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #16928, #17443, #17461, #17573 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17340 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17283, #17384, #17392, #17394 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #16930, #17055, #17062, #17264, #17538 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16935 `Ba <- (Al<=1.2, ID<=12, K<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #16981 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988, #17187, #17211, #17282, #17342, #17410, #17429, #17475, #17530 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17587 `Ba <- (Al<=1, K<=1.2, Mg<=0.3, Si<=1, Type<=0) [RHS<=1]` | #16937, #17080, #17087, #17100, #17101, #17102, #17581, #17586, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17003, #17008, #17481 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #16950, #17064, #17231, #17253, #17511, #17521, #17575 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16952 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #17237, #17544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16953 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #17068, #17224, #17225, #17233 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17069 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.2) [RHS<=1]` | #16954, #16955, #17052, #17229, #17234, #17303, #17454, #17487, #17545 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17243, #17337 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16962, #17246, #17339, #17528 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16963 `Ba <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #17252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16969 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #17348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17279 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.2) [RHS<=1]` | #16970, #17519 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16972 `Ba <- (Ca<=0, K<=0.5, Si<=1.2, Type<=3) [RHS<=1]` | #17134, #17196, #17198, #17199, #17363, #17365, #17366, #17367, #17368, #17369 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #16976, #17189, #17306, #17488, #17489 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16990, #17228, #17578 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #16991, #16995 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17095 `Ba <- (Ca<=0, ID<=12, Si<=0.5) [RHS<=1]` | #16992, #17040, #17056, #17057, #17074, #17075, #17076, #17096, #17259, #17260, #17261, #17326, #17327, #17450, #17451, #17477, #17579 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993, #17542 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17275, #17536, #17537 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16996 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #16997, #17249 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #16998, #17151, #17256, #17263, #17524 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #16999, #17149, #17527, #17551 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17312 `Ba <- (Al<=1.2, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17000, #17001, #17009 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17343, #17418 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17006, #17398 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17011, #17104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17020 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #17044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17021 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #17145, #17184 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17022 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #17135, #17140, #17185, #17381 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17322 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #17023, #17441 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17024 `Ba <- (Al<=0.3, Ca<=0, Na<=1.2, Si<=0.5) [RHS<=1]` | #17117, #17123, #17125, #17126, #17378, #17379 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17561 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17025, #17033, #17174, #17562 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17027 `Ba <- (Al<=0.4, Ca<=0, Na<=1.1, Si<=0.8) [RHS<=1]` | #17163, #17164, #17176, #17194, #17268, #17359, #17375, #17467, #17472 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17028 `Ba <- (Al<=0.2, Ca<=0, Na<=1.2, Si<=0.9) [RHS<=1]` | #17124, #17175, #17177, #17374, #17376 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17458 `Ba <- (Ca<=0, Na<=0.5, Type<=4) [RHS<=1]` | #17034, #17168, #17173, #17178, #17371, #17372 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17563 `Ba <- (Ca<=0, Na<=1, Si<=0.1) [RHS<=1]` | #17035, #17470 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17036 `Ba <- (Al<=0.4, Ca<=0, Na<=1.2, Si<=0.1) [RHS<=1]` | #17171, #17172, #17370 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17459 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #17038, #17041, #17302, #17420, #17444, #17449, #17560 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17324 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #17042, #17301 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049, #17050 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17493 `Ba <- (Al<=0.4, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=1]` | #17051, #17108, #17347, #17419 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17061 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5, Si<=1.2) [RHS<=1]` | #17549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17480, #17541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #17485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #17239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17503 `Ba <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17088, #17106 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17400 `Ba <- (Al<=0.8, ID<=12, Si<=0.1) [RHS<=1]` | #17094, #17295 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17111 `Ba <- (Ca<=6, K<=0.4, Mg<=0.2, Si<=0) [RHS<=1]` | #17144, #17333, #17510 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17147, #17206, #17214, #17319, #17440, #17508, #17564 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17148, #17272, #17478, #17534 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17157 `Ba <- (K<=0, Na<=1.2, Si<=0) [RHS<=1]` | #17293, #17571 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17520 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #17169, #17170, #17179, #17182, #17195, #17373, #17377, #17380 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #17462 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #17183 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17186 `Ba <- (Ca<=2, ID<=12, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17390, #17393 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17554 `Ba <- (Al<=0.6, Ca<=3, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #17197, #17553 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17439 `Ba <- (Al<=0.2, Ca<=0, K<=0.5, Si<=0.2) [RHS<=1]` | #17200 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17474 `Ba <- (Al<=0.3, Ca<=0, Si<=0.4, Type<=4) [RHS<=1]` | #17201 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #17202, #17436, #17498 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17460 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #17207, #17353, #17413, #17442, #17496, #17517 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17215 `Ba <- (Al<=0.4, K<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #17318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17219 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #17533 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17221 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #17532 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17255 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17262 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #17254, #17479 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #17357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17576, #17577 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17286, #17391, #17547 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17313 `Ba <- (Al<=1.2, K<=0.3, Na<=1.2, Si<=0) [RHS<=1]` | #17334, #17422 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17344 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #17483 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17423 `Ba <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=1]` | #17569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17512 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #17523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17526 `Ba <- (Al<=1.2, ID<=12, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #17548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17673, #17674, #17676, #17737, #17738, #17790, #17811, #17812, #17884 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #17596 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #17612, #17805 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17597 `Ba <- (Al<=0.6, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17690, #17693, #17696, #17788 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17870 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #17598, #17672, #17734 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17599 `Ba <- (Al<=0.2, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #17670, #17731, #17735, #17856 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17618, #17653, #17654, #17715, #17762, #17779, #17818, #17838, #17840, #17865 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17607 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #17652, #17807 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17610, #17634, #17635, #17682, #17756, #17809, #17843, #17890 | condizione ridondante × 8 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17744, #17746, #17747, #17759 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17619 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #17841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17621 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #17723, #17729, #17766, #17837 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17622 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #17722 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17714, #17774 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17706 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.5) [RHS<=0]` | #17631, #17710, #17712, #17719, #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17632 `Ba <- (Al<=0.2, ID<=12, K<=1.2, Na<=0) [RHS<=0]` | #17833, #17854, #17858 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17851 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #17637, #17638, #17659, #17660, #17799, #17800, #17846, #17847, #17878 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #17806 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #17639, #17658, #17664, #17669, #17679, #17683, #17702, #17713, #17808 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17879, #17888 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17845 `Ba <- (Al<=0, ID<=12, K<=0.4, Mg<=0.6) [RHS<=0]` | #17661, #17662, #17791, #17801 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17730 `Ba <- (Al<=0.2, Ca<=1, ID<=8, Na<=0.8, Si<=0.1) [RHS<=0]` | #17665, #17666, #17667, #17668, #17689, #17692, #17694, #17695, #17732, #17733, #17786, #17787, #17855 | sbilanciata × 10; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17671 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.8, Si<=0.8) [RHS<=0]` | #17697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17848 `Ba <- (Al<=0, ID<=12, K<=0.3) [RHS<=0]` | #17675, #17698, #17739, #17792, #17813, #17814, #17885 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #17677 `Ba <- (Al<=0, ID<=12, K<=1.2, Na<=0.6, Si<=0.5) [RHS<=0]` | #17740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17684 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #17685, #17757 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17687, #17783, #17852, #17853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17832 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #17705, #17709, #17728, #17822, #17823 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17834 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0, Si<=0.5) [RHS<=0]` | #17707 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17830 `Ba <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0]` | #17726, #17828 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17750, #17873 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17776 `Ba <- (Al<=0, K<=0.3, Mg<=1.2, Si<=0.5) [RHS<=0]` | #17775 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17815 `Ba <- (Al<=0, ID<=12, K<=1.2, Si<=0.5) [RHS<=0]` | #17794, #17880 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17810 `Ba <- (Al<=0.3, ID<=2, K<=1.2, Si<=0.1) [RHS<=0]` | #17868, #17883 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17871 `Ba <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17898 `Fe <- (Ba<=12) [RHS<=1]` | #17892, #17894, #17896, #17897, #17900 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #18016 `Fe <- (Al<=0.2, ID<=12, K<=0.6) [RHS<=0]` | #17902, #17982, #18015 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #17952, #18017, #18028, #18165 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018, #18079 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17999 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17996 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #18152 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17980, #18004, #18036 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17919 `Fe <- (Mg<=1.2, Si<=0.1, Type<=2) [RHS<=0]` | #17930, #17947, #18131 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18132 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #17920, #17929 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17921, #17943, #18005, #18021, #18104 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #18047, #18093, #18095 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18041 `Fe <- (Al<=0.2, Mg<=1.2, Na<=1.2) [RHS<=0]` | #17925, #17974, #18019, #18054 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17927 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #17940, #17945 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17928 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #17946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931, #17969 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18038 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #17932, #17933, #17955, #17963, #17965, #17977, #17985, #18006, #18105, #18111, #18116, #18155 | condizione ridondante × 12 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17935, #17986, #18087 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18002, #18096, #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17944 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #17962, #18147 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17949, #17995, #18014, #18112 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #17958, #18057, #18127 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17954, #17976, #17978, #17987, #18003, #18022, #18031, #18115, #18130, #18133, #18134, #18148, #18149 | condizione ridondante × 13 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17956, #17957, #17970, #17971, #18045 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17972 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #17959, #18046 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17960 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #18122, #18143 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18070 `Fe <- (Al<=0.3, ID<=7, Si<=1.2) [RHS<=0]` | #17968 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18075, #18083 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17988, #18059, #18069, #18138 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18108 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.2) [RHS<=0]` | #17989, #18013, #18097, #18106 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17991 `Fe <- (Al<=0.2, ID<=12, Mg<=1.2) [RHS<=0]` | #18139 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18026, #18145 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18011 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #18055, #18080 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18023 `Fe <- (Al<=0.5, ID<=12, Na<=1.2, Si<=0.4) [RHS<=0]` | #18142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18024 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #18025, #18144 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18063 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #18027, #18118, #18120, #18163 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18101 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18082 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #18032, #18099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18044, #18129 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18051, #18103, #18124, #18126, #18128, #18173 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #18136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #18091, #18119, #18121 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18067 `Fe <- (K<=0, Mg<=1.2, Na<=1.2) [RHS<=0]` | #18135, #18157 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18084 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #18172 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18089 `Fe <- (Al<=0, Mg<=1.2) [RHS<=0]` | #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18166 `Fe <- (ID<=9, Na<=0.3, Si<=1.2) [RHS<=0]` | #18169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18184 `Type <- (Ba<=12) [RHS<=6]` | #18177, #18179, #18181, #18182, #18183 | sbilanciata × 5 |
| RHS=Type, soglia 6 | #18178 `Type <- (Na<=1.2) [RHS<=6]` | #18180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196, #18199 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18197 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #18194 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #18189, #18201 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18213, #18216 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #18214 `Type <- (Al<=0.2, Mg<=0.4, Na<=0, Si<=0.3) [RHS<=4]` | #18205, #18219, #18220, #18221 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 3 | #18226 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #18222 | condizione ridondante × 1 |
| RHS=Type, soglia 3 | #18223 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #18225, #18227 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18231 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #18228, #18229, #18232, #18234, #18236, #18237, #18246, #18247, #18272, #18273, #18278, #18292, #18300, #18301, #18302, #18304 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #18299 `Type <- (Al<=0, Mg<=0.9, Si<=0) [RHS<=2]` | #18230, #18240, #18249, #18257, #18258, #18261, #18283, #18294 | condizione ridondante × 8 |
| RHS=Type, soglia 2 | #18262 `Type <- (Al<=0, K<=0.5, Mg<=0.5, Si<=0.1) [RHS<=2]` | #18235, #18264, #18288 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18280 `Type <- (Al<=0, Ca<=2, Mg<=0.4, Si<=0.1) [RHS<=2]` | #18238, #18287, #18291 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18244 `Type <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=2]` | #18251, #18290 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18297 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #18248, #18263, #18286, #18298 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #18254 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #18285 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18306 `Type <- (ID<=12, Mg<=1, Na<=0.3) [RHS<=1]` | #18433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18350, #18419 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18308 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #18335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18309, #18314, #18332, #18346, #18409, #18434, #18454 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #18344 `Type <- (Ba<=1, ID<=7, Na<=0.5) [RHS<=1]` | #18310, #18329, #18431, #18455 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18330 `Type <- (ID<=8, K<=1.2, Na<=0.3) [RHS<=1]` | #18311, #18345, #18432, #18446 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18404 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #18313, #18328, #18340, #18343, #18383, #18421, #18425, #18430 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18417, #18440 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18441 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18321 `Type <- (Al<=0.2, ID<=6, Na<=0.7) [RHS<=1]` | #18373 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18347 `Type <- (Ba<=1, ID<=12, Na<=0) [RHS<=1]` | #18323, #18459 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18327 `Type <- (ID<=3, K<=0.3, Na<=1.2) [RHS<=1]` | #18324, #18352 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18339, #18349, #18361, #18371 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18334, #18378, #18393, #18396 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18385 `Type <- (ID<=1, K<=1.2) [RHS<=1]` | #18341, #18364, #18406, #18420 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18351, #18381 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18411 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #18353, #18412 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18384 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #18357 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18359 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424, #18456 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18375 `Type <- (Al<=0.2, ID<=12, K<=0, Na<=0.7) [RHS<=1]` | #18377, #18388, #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #18408 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #18391 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18395 `Type <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.6) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18402 `Type <- (Al<=0.4, ID<=12, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #18399, #18401 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18427 `Type <- (Al<=0.4, Ca<=2, ID<=12, Si<=0.4) [RHS<=1]` | #18403 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18449 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #18410, #18426, #18439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18442 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18429, #18437, #18445 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18443 `Type <- (Al<=0.9, ID<=8, Na<=0.5, Si<=1.2) [RHS<=1]` | #18444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18496, #18579, #18610, #18626, #18629, #18638, #18648, #18704, #18723, #18738 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18461 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #18611, #18628, #18739 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18462 `Type <- (Al<=0, ID<=10, Na<=0) [RHS<=0]` | #18469, #18472, #18489, #18494, #18495, #18514, #18515, #18516, #18517, #18518, #18519, #18523, #18524, #18542, #18543, #18544, #18545, #18546, #18547, #18548, #18549, #18550, #18551, #18552, #18553, #18558, #18559, #18560, #18561, #18562, #18563, #18565, #18568, #18570, #18571, #18572, #18584, #18587, #18590, #18591, #18592, #18601, #18604, #18605, #18606, #18608, #18609, #18614, #18615, #18616, #18617, #18620, #18623, #18632, #18644, #18646, #18655, #18658, #18662, #18666, #18680, #18682, #18683, #18684, #18685, #18686, #18687, #18692, #18696, #18699, #18709, #18711, #18719, #18720, #18721, #18722, #18725, #18737 | condizione ridondante × 75; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18743 `Type <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=0]` | #18463, #18466, #18613, #18630, #18633, #18639, #18714, #18717, #18740 | sbilanciata × 9 |
| RHS=Type, soglia 0 | #18631 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #18464, #18715, #18741 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18465 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #18513, #18521, #18695, #18697 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18526 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #18468, #18607, #18691 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471, #18484, #18501, #18594 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18500 `Type <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18475, #18483, #18599 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18583 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #18477, #18485, #18491, #18492, #18502, #18503, #18508, #18582, #18595, #18602, #18612, #18625, #18693, #18729, #18732, #18733 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18600 `Type <- (Al<=0.5, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18478, #18486, #18504, #18596 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18499, #18580, #18581, #18726, #18727, #18728 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 0 | #18498 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18511 `Type <- (Al<=0, ID<=6, K<=0.2, Na<=1.2) [RHS<=0]` | #18512, #18529, #18705 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18718 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18525 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #18622, #18624, #18689, #18690 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18531 `Type <- (Ca<=2, ID<=4, K<=0, Mg<=0.2, Si<=0.1) [RHS<=0]` | #18532, #18566, #18618, #18619, #18688 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18635 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #18534, #18555, #18621, #18657, #18701 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18536 `Type <- (Ca<=2, ID<=3, K<=0, Mg<=0.2, Si<=0.3) [RHS<=0]` | #18564, #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18554, #18556, #18557, #18647, #18710, #18724, #18731 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18573 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #18585, #18643, #18645, #18654, #18665, #18667, #18681, #18713 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18597 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18712 `Type <- (ID<=1, Na<=0.7, Si<=1.2) [RHS<=0]` | #18634, #18656, #18694 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18650 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #18659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16497 | `Ba <- (Na<=1.2) [RHS<=3]` | 1845 |
| 16502 | `Ba <- (Fe<=12) [RHS<=3]` | 2328 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 72.38%; il minimo è 72.38%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 9171 regole riduce il termine quadratico di circa **4.2 volte** ((18747/9171)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5403 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_4/soglia_12/rfd_potate_glass_86_4_soglia_12.csv`
