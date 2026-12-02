# Potatura semantica delle RFD — glass_22_1, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_22_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 15256 |
| RFD rimosse | 3491 |
| Riduzione | 18.6% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 15256 |
| Cluster con più di una RFD | 800 |
| Cluster da una sola RFD | 14456 |
| RFD con donor set vuoto (non fuse) | 13898 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.51x |

## Lettura del risultato

La riduzione è 18.6% (3491 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 800 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 2 regole; rappresentante scelta: #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16614 | `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | 3 | 191 | 0.0000 | 0.0000 | **rappresentante** |
| 16715 | `Ba <- (K<=0.9, Na<=0.7, Si<=0.5, Type<=5) [RHS<=2]` | 4 | 190 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #16715 ha 4 attributi LHS contro 3 di #16614, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.8. Cluster di 19 regole; rappresentante scelta: #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7776 | `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | 4 | 4 | 1.4000 | 0.0000 | **rappresentante** |
| 7842 | `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | 4 | 5 | 3.6000 | 0.2000 | sbilanciata (somma distanze 3.6000 contro 1.4000) |
| 7853 | `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | 4 | 5 | 2.6000 | 0.2000 | sbilanciata (somma distanze 2.6000 contro 1.4000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #7776 ha la somma di distanze minima (1.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #7842 (3.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #28, #58, #62, #118, #131 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #30, #35, #63, #110, #121, #133, #135, #176, #209, #236, #281 | condizione ridondante × 11 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #61, #277 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #55, #64, #116, #117, #128, #134, #246 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #38 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #41, #47, #56, #113, #122, #245, #278 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #46, #90, #92, #94, #132, #159, #206, #225, #234, #243, #290 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #66, #173, #210, #214, #259 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #168, #169, #222, #250, #288 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #107, #148, #183, #221, #260, #282 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #119, #141, #197, #199, #224, #261, #293 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #238 `Na <- (Al<=0.8, ID<=3, K<=0.4, Si<=0.2) [RHS<=1.2]` | #114 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #200 `Na <- (Ca<=2, ID<=2, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #126 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #274, #276 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #269 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #152 `Na <- (Ca<=2, ID<=2, Si<=0.2) [RHS<=1.2]` | #172, #216, #280 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #270 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #193, #284, #286, #289 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #267 `Na <- (Al<=0, Ca<=2, Mg<=1, Si<=0.1) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #275 `Na <- (Al<=0.3, K<=0.1, Si<=0, Type<=1) [RHS<=1.2]` | #196 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #376 `Na <- (Al<=0.4, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.1]` | #294, #297, #346, #354 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #299, #355, #356, #377, #399 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #307, #331, #341, #349, #361, #364, #374, #375, #384, #400 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #302 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #304, #311, #314, #315, #318, #322, #326, #328, #336, #386, #396 | condizione ridondante × 11 |
| RHS=Na, soglia 1.1 | #305 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #344, #373, #381 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.1 | #368 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #403 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #371 `Na <- (Al<=0.4, Ca<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #406 `Na <- (Ca<=0, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #392 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #456 `Na <- (Ca<=0, K<=0.2, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #409, #457 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #412, #415, #416, #420, #427, #431, #437, #444, #446, #450, #451, #454 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1 | #411 `Na <- (Al<=0.2, ID<=12, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=1]` | #418, #432 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #414 `Na <- (Al<=0.5, ID<=7, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1]` | #417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #430, #435, #447 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1 | #422 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #501 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #464, #466, #470, #485, #489, #490, #516 | condizione ridondante × 7 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #484 `Na <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #478, #498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #524 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #518, #534, #549 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #520 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=0.8]` | #522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #586 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #569, #578 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #604 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #602, #603, #605, #607, #623 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #628 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #614 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #648 `Na <- (Al<=0, ID<=9, K<=1.2, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #654, #658 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #707, #748, #753, #754 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #716 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #708, #760, #809 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #766, #768, #778 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #804 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #781, #786 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #783 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, K<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #784, #787 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867, #918 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #916 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #859, #860, #894 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1009 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1030 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #927, #929, #945, #969, #974, #1073, #1101, #1102, #1115 | condizione ridondante × 9 |
| RHS=Mg, soglia 1 | #943 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1]` | #1063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #963, #965, #985, #992, #1053 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #999 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1096 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #1000, #1033 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #1001, #1013, #1064, #1067, #1111 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1015 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1151 `Mg <- (Al<=0, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1125, #1132, #1160, #1166, #1232, #1279, #1289, #1344, #1345, #1347, #1375, #1382, #1383 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.9 | #1134 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1192, #1203, #1209, #1231 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1188 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1206, #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1404 `Mg <- (Al<=0, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.9]` | #1189, #1190, #1304 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1193 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1204, #1439 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1420 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1215, #1311, #1403 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1396 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #1218 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1219 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1220, #1317 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1234 `Mg <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #1239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1314 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1300 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1339 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1312 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1319 `Mg <- (Al<=0.3, Ca<=2, ID<=12, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1444 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #1649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1465 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1484 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1467, #1623 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1508 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1474 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1518, #1566, #1575, #1590, #1596, #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1632 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #1653, #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1702 `Mg <- (Al<=0.4, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.7]` | #1798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1717 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #1758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1740 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1755, #1779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771, #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1772 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #1782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1781 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1934 `Mg <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.5]` | #1935, #1946, #1947 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2202 `Mg <- (Al<=0.1, ID<=4, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2170, #2189, #2203 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2193 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #2197, #2215, #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2198, #2208 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2233 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5126 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5227 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5540 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #5127, #5178, #5182, #5184, #5215, #5250, #5276, #5277, #5279, #5281, #5282, #5284, #5310, #5312, #5338, #5346, #5347, #5430, #5527, #5528, #5529, #5530 | condizione ridondante × 22 |
| RHS=Si, soglia 1.2 | #5493 `Si <- (Al<=0.6, Ca<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5128 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5335 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #5129, #5381 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5131, #5237, #5248, #5296, #5302, #5303, #5340, #5368, #5392, #5470, #5507, #5518 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5201, #5304 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5135 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5197, #5249, #5301, #5305, #5360, #5391, #5397, #5526 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5245, #5247, #5337, #5395 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5138 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5142, #5375, #5378 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5311 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5139, #5428, #5431, #5494 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5165 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #5141, #5167 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5342, #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5491 `Si <- (Al<=0.6, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5146, #5181, #5334, #5374, #5429 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5152, #5343, #5359, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5150, #5190, #5194, #5308, #5341, #5367, #5517 | condizione ridondante × 7 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5287, #5446, #5448, #5463, #5488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531, #5533 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5156, #5458 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5166 `Si <- (Al<=0, Na<=0.1, Type<=3) [RHS<=1.2]` | #5313 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5169 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6, Type<=3) [RHS<=1.2]` | #5454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5377 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5170 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5171 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5174, #5371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5500 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5189 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5199 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5198, #5317, #5318, #5323, #5362, #5437 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5344, #5508, #5510, #5511, #5516, #5534 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5393, #5399, #5417 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5270, #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5222 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.5, Type<=1) [RHS<=1.2]` | #5223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5469 `Si <- (Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #5236, #5468 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5239 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5438, #5440 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5520 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5257 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5265, #5426 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5258 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5259 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5273, #5519 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5262, #5268 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5266 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5267, #5336 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5474 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5324 `Si <- (Al<=0.2, ID<=12, K<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.2]` | #5449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5356 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5384 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445, #5461 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5379 `Si <- (Ca<=0, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #5383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5385 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5411 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5405, #5407 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5523 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5546, #5608, #5728, #5763 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5856 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #5547, #5548, #5549, #5550, #5556, #5576, #5583, #5585, #5586, #5606, #5610, #5647, #5663, #5664, #5669, #5674, #5679, #5767, #5822, #5831, #5832, #5833, #5834, #5839, #5840, #5841 | condizione ridondante × 26 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5553, #5634, #5638, #5696, #5715, #5716, #5847 | condizione ridondante × 7 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554, #5723, #5757 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5555 `Si <- (Al<=0.7, Ca<=0, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5756 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5761 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5807 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5755, #5843, #5850 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5683, #5828 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5572 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #5593, #5595, #5743 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5601, #5737 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5594, #5598, #5688, #5733, #5741, #5748, #5838 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5731, #5830, #5853 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #5808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5626, #5627, #5764 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5629 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5802, #5803 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5632 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #5633, #5702, #5809 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5818 `Si <- (Ba<=0, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5643, #5644 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5652 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1.1]` | #5653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5662 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5675, #5694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5666 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5783, #5784 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5703, #5749 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5758 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5706 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=4) [RHS<=1.1]` | #5816, #5846 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5717 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5799, #5815 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5718 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5745 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5775, #5777, #5796, #5797, #5814, #5826, #5836 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6119, #6168, #6169 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #5859, #5866, #5937, #5941, #5995, #6013, #6134, #6140, #6153, #6223 | condizione ridondante × 10 |
| RHS=Si, soglia 1 | #5860 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #6130, #6135 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5861 `Si <- (Al<=0.9, Ca<=0, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #6072, #6074, #6147 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6282 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #5863, #5875, #5877, #5890, #5892, #5896, #5936, #5958, #5959, #5964, #5967, #5968, #5969, #5971, #5976, #5977, #5978, #5981, #6016, #6023, #6024, #6025, #6028, #6029, #6030, #6151, #6155, #6158, #6162, #6239, #6242, #6243, #6244, #6245, #6247, #6249, #6250, #6258, #6259, #6264 | condizione ridondante × 40 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5917, #6014, #6253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #5874, #5909, #6238 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5878, #5918, #5919, #5924, #5944, #6018, #6054, #6066 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5939, #6133, #6139, #6160, #6274, #6277 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5882, #5911, #5912, #5999, #6006, #6101, #6102, #6137, #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5921 `Si <- (ID<=3, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5883, #5915, #6109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6097 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #5884, #6005, #6183 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5887 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5889 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #5983, #6007, #6077, #6241 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #6112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5933 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #5904, #6159 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6009 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #5928, #6010, #6128, #6138, #6219, #6222 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5996 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5930, #5938, #6069, #6073, #6228 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6011 `Si <- (Al<=0, K<=0.3, Na<=0.1, Type<=2) [RHS<=1]` | #5934, #6012, #6218 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5942 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #6022, #6059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5947 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5950, #5955, #6092, #6212 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5953, #6080, #6090 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6113 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5952 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6026 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #5974, #6061 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6232 `Si <- (Al<=0.6, Ca<=0, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5993, #6033, #6049, #6197 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6129 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6032 `Si <- (Ba<=0, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1]` | #6175, #6177 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6064 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #6057, #6189 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6252 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #6236, #6237 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6560 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #6286, #6296, #6338, #6346, #6347, #6349, #6351, #6352, #6353, #6357, #6358, #6359, #6360, #6378, #6380, #6394, #6396, #6397, #6495, #6498, #6500, #6503, #6533, #6538, #6544, #6546 | condizione ridondante × 26 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6294, #6312, #6313, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6295 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #6310, #6329, #6355, #6377, #6390, #6395, #6419, #6427 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311, #6385, #6460 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6309 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #6420 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6330 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #6431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6334 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6398, #6411, #6440, #6468, #6505 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418, #6426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6354 `Si <- (Al<=0.8, Ca<=1, ID<=12, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6399, #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6369 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #6451, #6465, #6522 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #6563 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #6374, #6415 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6410 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6417 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #6435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6425 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6446 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #6494 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6510 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #6478 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6483 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6575, #6595, #6773 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6590 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6598, #6724, #6805 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852, #6855 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6661 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #6608, #6611, #6612, #6613, #6621, #6662, #6670, #6759, #6858 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #6625 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6691, #6723, #6835 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6626, #6692, #6694, #6721, #6727, #6798, #6836 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #6628 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6627, #6634, #6770 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6668 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #6629, #6702, #6708 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6796, #6839 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6633 `Si <- (Al<=0.2, Ba<=0, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #6842 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6729 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6667, #6874, #6879 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #6671 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #6672, #6700, #6703 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #6699 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6722 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6795 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6742 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6872 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6782 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #6784, #6799, #6802, #6830, #6831, #6844 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.8 | #6785 `Si <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6804 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6797, #6840 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6911 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #6899, #6900, #6903, #6904, #6920, #6924, #6934, #6964, #6965 | condizione ridondante × 9 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6928 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #6940, #6948, #6949 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #6958 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #6955 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7045 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7102 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #7100 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7251, #7252, #7253, #7256, #7261, #7265, #7270, #7271, #7273, #7276, #7277, #7278, #7279, #7282, #7283, #7284, #7285, #7286, #7287, #7288, #7289, #7298, #7299, #7300, #7301, #7303, #7304 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7302 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #7268, #7269 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7312, #7343 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7352 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306, #7355 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7311 `K <- (Al<=1.2, Ba<=0, Si<=0.1) [RHS<=1.1]` | #7387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7314, #7331, #7335, #7336, #7339, #7340, #7347, #7348, #7349, #7350, #7351, #7358, #7368, #7375, #7394, #7395, #7396, #7398, #7399, #7400, #7409, #7418, #7425, #7426, #7427, #7428, #7429, #7430 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7320 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=1.2, Type<=5) [RHS<=1.1]` | #7321, #7344, #7377, #7378, #7379 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 1.1 | #7322 `K <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=2) [RHS<=1.1]` | #7323, #7325, #7397 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.1 | #7414 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #7326 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7328, #7385 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7329 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7332, #7360, #7393, #7421 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7370 `K <- (Ba<=0, Ca<=2, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=1.1]` | #7342, #7389 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7345 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=1.1]` | #7390, #7391 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7405 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7363 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #7365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7366, #7369 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7367, #7392 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7372 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7407 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #7381, #7382 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7386 `K <- (Ba<=0, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #7406 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7417 `K <- (Ca<=1, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7415 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7423 `K <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #7420 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7433 `K <- (Ba<=0, ID<=12, Mg<=0.7, Si<=1.2) [RHS<=1]` | #7434, #7454, #7565 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7436 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Type<=0) [RHS<=1]` | #7488, #7489, #7490, #7514, #7515, #7516, #7517, #7551, #7552, #7554 | condizione ridondante × 10 |
| RHS=K, soglia 1 | #7473 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.2) [RHS<=1]` | #7437, #7474 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7443, #7444, #7462, #7464, #7475, #7502, #7537, #7577 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #7445 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #7439, #7441, #7491, #7504, #7506, #7519 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7440 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7448 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.2) [RHS<=1]` | #7463, #7499, #7500, #7528 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7449 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #7453, #7459, #7460, #7465, #7468, #7470, #7480, #7492, #7503, #7505, #7507, #7508, #7518, #7544, #7545, #7561, #7562, #7563, #7580, #7588, #7589 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #7452 `K <- (Al<=0.7, Ca<=1, Si<=0.5) [RHS<=1]` | #7579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7456 `K <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #7457, #7466, #7467 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #7587 `K <- (Ba<=0, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #7458, #7566 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7471 `K <- (Ba<=1, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #7510, #7585 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #7472 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.2) [RHS<=1]` | #7501, #7560, #7567, #7568, #7586 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7476 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #7498, #7529, #7548, #7550 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7524 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #7477, #7541 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7479, #7575 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7570 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.2) [RHS<=1]` | #7481 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7525 `K <- (Al<=0.2, Ca<=1, Na<=1.2, Type<=3) [RHS<=1]` | #7482, #7483, #7494, #7571 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7486 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=3) [RHS<=1]` | #7487, #7555, #7557 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7538, #7539 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7520 `K <- (Al<=1.2, Ba<=0, Mg<=0.6, Na<=1.2, Si<=1) [RHS<=1]` | #7530, #7535 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7536, #7556 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7531 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.2, Si<=0.6) [RHS<=1]` | #7534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7532 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.2, Si<=1.2) [RHS<=1]` | #7546, #7569 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7540 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=1]` | #7542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7582, #7584 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7578 `K <- (Al<=1.1, Ba<=0, Ca<=3, ID<=12, Mg<=1.2) [RHS<=1]` | #7553 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7642 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #7598 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7643, #7645, #7646, #7676, #7680, #7682 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7602, #7608, #7612, #7743, #7744 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #7751 `K <- (Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7603, #7606, #7619, #7620, #7625, #7626, #7677 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #7604 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=3) [RHS<=0.9]` | #7605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7607, #7615, #7616, #7617, #7621, #7624, #7632, #7633, #7637, #7639, #7640, #7654, #7656, #7658, #7659, #7674, #7679, #7690, #7695, #7713, #7714, #7715, #7717, #7718, #7719, #7722, #7730, #7731, #7736, #7737, #7739, #7741, #7745, #7750, #7757 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7610, #7611, #7663, #7664, #7687, #7688, #7691 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #7613 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #7630, #7636, #7641, #7712, #7738, #7755 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #7686 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #7614, #7638, #7655, #7716, #7740, #7756 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #7657 `K <- (Al<=1.2, Ca<=1, Mg<=1.2, Si<=0.5) [RHS<=0.9]` | #7628, #7629, #7721, #7723, #7727, #7732 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7634 `K <- (Al<=0.4, Ba<=1, Ca<=1, Na<=1.2, Si<=1.1) [RHS<=0.9]` | #7635, #7652, #7653 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7647 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=0.9]` | #7648, #7681, #7702 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7703, #7704, #7705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7671 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1, Si<=1) [RHS<=0.9]` | #7673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7672 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=1.2, Si<=1.2) [RHS<=0.9]` | #7726 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7689 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #7724, #7733 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7696 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=0.9]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7747 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7710 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7758 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #7759, #7760, #7768, #7770, #7786, #7789, #7791, #7795, #7801, #7803, #7805, #7807, #7808, #7809, #7810, #7818, #7822, #7834, #7837, #7851, #7855, #7856, #7859, #7860, #7861, #7862, #7863, #7864, #7865, #7866, #7868, #7869, #7871, #7873, #7878, #7890, #7901, #7902, #7905, #7906, #7907, #7909, #7910, #7911, #7917, #7921, #7922, #7923, #7924, #7925, #7930, #7939, #7952, #7973, #7981, #8004, #8024, #8025, #8031, #8032, #8034, #8059, #8075, #8079, #8081, #8089, #8090, #8094, #8104, #8105, #8106, #8110, #8113, #8118, #8119, #8129, #8136, #8139, #8141, #8142, #8146, #8147, #8148, #8149, #8153, #8156 | condizione ridondante × 77; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7761, #7762, #7771, #7784, #7787, #7788, #7790, #7796, #7800, #7820, #7821, #7823, #7824, #7825, #7827, #7829, #7830, #7848, #7875, #7883, #7888, #7889, #7893, #7900, #7931, #7933, #7934, #7935, #7957, #7958, #7960, #7966, #7969, #7971, #7972, #7991, #7996, #8038, #8096, #8135, #8137, #8138, #8152 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.8 | #8101 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.8]` | #7763, #7764, #7872, #8099, #8103 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8066 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #7766, #7772, #7835, #7849, #7918, #7995, #8091 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7870 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.8) [RHS<=0.8]` | #7767, #7874 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7773 `K <- (Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7826, #7828, #7920, #8092, #8093, #8095 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #7812, #7842, #7847, #7850, #7853, #7882, #7887, #7912, #7913, #7914, #7992, #7994, #8045, #8046, #8049, #8050, #8051, #8067 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #7781, #7831 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7779, #7780, #7832, #7852, #7904, #7928, #7929, #8021, #8022, #8023, #8114, #8133, #8134, #8157, #8158 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7782 `K <- (Al<=1.1, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.8]` | #8028 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8100 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.2) [RHS<=0.8]` | #7785, #7792 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7884, #7997, #8000 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #8001, #8002 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7802 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.8]` | #8037, #8150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #8143 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7811 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #7833 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #8062, #8063, #8098 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7840 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.2) [RHS<=0.8]` | #8060 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7841 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #8061 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7843 `K <- (Al<=1.1, Ba<=0, ID<=7, Mg<=1.2) [RHS<=0.8]` | #7885, #7985, #7986 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7845, #7886, #7897, #7898, #7899, #7987, #7988, #7989, #7990, #7993, #8044, #8068, #8069, #8070, #8071, #8115, #8116 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7916 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #7854 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7879 `K <- (Ca<=1, ID<=7, Si<=1.2) [RHS<=0.8]` | #7937, #8052 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7946 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #7880, #7892, #7959, #8006 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7881 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=0.6, Type<=4) [RHS<=0.8]` | #8013, #8073 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7891 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #7894, #7895, #7961, #7970, #8003, #8005, #8007, #8009, #8011, #8014 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 5 |
| RHS=K, soglia 0.8 | #7896 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #8008, #8010 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7915 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #7944, #8128, #8131 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7919 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1, Si<=1.2) [RHS<=0.8]` | #8097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7976, #7998, #8074 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #7951, #8039, #8085, #8123, #8124 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7953, #8080, #8084, #8102, #8109, #8111, #8144 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7955, #8083 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7963 `K <- (Al<=1.2, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=0.8]` | #7962, #7965, #7967, #7968, #7975, #8015 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7964 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=1, Si<=1) [RHS<=0.8]` | #7978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7977 `K <- (Ba<=0, Ca<=5, Mg<=0.1, Na<=0.8, Si<=1.2) [RHS<=0.8]` | #7979, #8016, #8017 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7980 `K <- (Ba<=0, Ca<=8, Mg<=0.4, Na<=1.2, Si<=0.3) [RHS<=0.8]` | #7983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7999 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #8072 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #8012, #8121 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8026 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Si<=1.2, Type<=3) [RHS<=0.8]` | #8027, #8033, #8035 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8055 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #8043, #8065 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8047 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=10, Na<=1.2) [RHS<=0.8]` | #8048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8159, #8163, #8164, #8165, #8166, #8167, #8175, #8176, #8177, #8178, #8179, #8181, #8186, #8188, #8191, #8197, #8199, #8200, #8203, #8216, #8229, #8232, #8238, #8242, #8243, #8244, #8248, #8250, #8252, #8253, #8254, #8255, #8256, #8257, #8258, #8264, #8273, #8274, #8275, #8276, #8278, #8284, #8286, #8287, #8314, #8315, #8324, #8325, #8326, #8329, #8331, #8332, #8333, #8335, #8336, #8337, #8338, #8340, #8344, #8345, #8346, #8347, #8348, #8353, #8354, #8355, #8356, #8357, #8358, #8363, #8367, #8374, #8377, #8386, #8391, #8392, #8397, #8402, #8403, #8409, #8410, #8411, #8415, #8416, #8417, #8418, #8422, #8433, #8436, #8438, #8442, #8445, #8446, #8447, #8451, #8452, #8453, #8454, #8456, #8457, #8462, #8467, #8468, #8469, #8470, #8471, #8474, #8476, #8477, #8478, #8481, #8482, #8484, #8485, #8486, #8488, #8492, #8493, #8498, #8500, #8503, #8505, #8507, #8508, #8525, #8534, #8535, #8542, #8546, #8551, #8554, #8560, #8561, #8570, #8574, #8584, #8585, #8593, #8596, #8599, #8605, #8607, #8614, #8619, #8624, #8625, #8632, #8639, #8640, #8644, #8646, #8647, #8649, #8651, #8656, #8659, #8660, #8661, #8663, #8664, #8665, #8674, #8675, #8684, #8694, #8696, #8697, #8698, #8699, #8702, #8703, #8705, #8706, #8707, #8709, #8710, #8716, #8718, #8719, #8729, #8736, #8738, #8743, #8746, #8749, #8755, #8765, #8768 | condizione ridondante × 186; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8160, #8161, #8162, #8184, #8190, #8192, #8217, #8234, #8235, #8236, #8239, #8303, #8304, #8360, #8361, #8382, #8399, #8400, #8459, #8460, #8463, #8464, #8465, #8466, #8472, #8480, #8556, #8557, #8568, #8569, #8597, #8600, #8603, #8604, #8657, #8658, #8667, #8668, #8733, #8734 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8502 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=1.2) [RHS<=0.7]` | #8169, #8514, #8645 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8180 `K <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=1.2) [RHS<=0.7]` | #8231, #8370 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8194, #8196, #8263, #8294, #8295, #8364, #8365, #8398, #8406, #8439, #8479, #8616, #8767 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8185 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8211, #8296, #8299, #8362, #8407, #8431, #8455, #8475, #8495, #8520, #8564, #8612, #8617, #8618, #8623, #8669, #8713, #8735 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8187 `K <- (Al<=1, Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8189, #8272, #8461 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8195, #8210, #8213, #8282, #8289, #8291, #8380, #8381, #8562 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8292 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #8209, #8212, #8290, #8563, #8566, #8567 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8265 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8214, #8223, #8297, #8298, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8221 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #8435 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8222, #8384, #8394, #8395, #8592, #8753 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8240 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #8224, #8225, #8301, #8385, #8396, #8655 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8226, #8227, #8752, #8754 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8230, #8368, #8371, #8372, #8423, #8425, #8444, #8720 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8747, #8748 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8277, #8285, #8369, #8375, #8376, #8426, #8540, #8545, #8548, #8595, #8630, #8631, #8633, #8641, #8670, #8673, #8685, #8686, #8690, #8700, #8708, #8766, #8769 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8518 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330, #8689, #8704, #8739 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8379, #8682 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8737 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #8349, #8601 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8373, #8424 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8401 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.1, Type<=4) [RHS<=0.7]` | #8539, #8547, #8572, #8598 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8421 `K <- (Al<=0.8, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8427, #8430 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8434 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8449, #8450, #8531, #8533, #8582, #8648, #8662, #8687, #8723, #8725 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8671 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.1, Si<=0.3, Type<=3) [RHS<=0.7]` | #8513 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8517 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=12, Type<=0) [RHS<=0.7]` | #8636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8524 `K <- (Ba<=0, Ca<=8, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8537, #8541, #8552, #8553, #8672 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8549 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8543, #8544, #8550, #8573 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8555 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8628, #8629 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8587 `K <- (Al<=0.4, Ba<=0, Na<=0.8, Si<=0.2, Type<=3) [RHS<=0.7]` | #8586, #8589, #8590 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8773 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #8770, #8771, #8786, #8787, #8788, #8789, #8790, #8793, #8794, #8795, #8796, #8797, #8798, #8799, #8800, #8801, #8802, #8803, #8809, #8813, #8815, #8817, #8818, #8821, #8826, #8834, #8835, #8842, #8846, #8847, #8849, #8850, #8853, #8854, #8856, #8861, #8862, #8866, #8877, #8879, #8881, #8883, #8886, #8893, #8894, #8899, #8900, #8901, #8902, #8903, #8913, #8914, #8916, #8918, #8919, #8921, #8922, #8924, #8927, #8928, #8929, #8930, #8931, #8932, #8933, #8934, #8935, #8939, #8948, #8952, #8957, #8958, #8959, #8962, #8963, #8965, #8966, #8968, #8971, #8982, #8983, #8984, #8987, #8988, #8989, #9006, #9008, #9009, #9010, #9011, #9012, #9036, #9038, #9041, #9045, #9046, #9050, #9051, #9052, #9053, #9054, #9055, #9056, #9057, #9058, #9060, #9061, #9062, #9063, #9064, #9065, #9066, #9067, #9070, #9071, #9072, #9073, #9074, #9075, #9076, #9078, #9079, #9080, #9082, #9084, #9085, #9086, #9088, #9089, #9090, #9091, #9093, #9094, #9096, #9101, #9102, #9104, #9105, #9106, #9107, #9108, #9111, #9113, #9126, #9129, #9130, #9134, #9135, #9140, #9141, #9142, #9143, #9144, #9145, #9146, #9147, #9148, #9149, #9150, #9152, #9153, #9154, #9155, #9156, #9157, #9158, #9159, #9160, #9161, #9162, #9163, #9164, #9168, #9169, #9170, #9171, #9172, #9174, #9177, #9178, #9183, #9185, #9194, #9199, #9202, #9213, #9214, #9216, #9217, #9218, #9219, #9220, #9221, #9223, #9224, #9225, #9226, #9228, #9229, #9232, #9233, #9235, #9245, #9246, #9247, #9248, #9249, #9250, #9251, #9252, #9253, #9254, #9255, #9256, #9259, #9261, #9263, #9265, #9266, #9271, #9273, #9274, #9275, #9278, #9279, #9281, #9283, #9284, #9317, #9318, #9319, #9320, #9321, #9322, #9323, #9324, #9325, #9326, #9327, #9328, #9329, #9330, #9331, #9332, #9333, #9335, #9336, #9355, #9356, #9357, #9358, #9359, #9360, #9361, #9362, #9364, #9365, #9366, #9367, #9368, #9369, #9386, #9388, #9391, #9397, #9414, #9424, #9434, #9435, #9440, #9450, #9470, #9471, #9473, #9478, #9500, #9503, #9505, #9506, #9510, #9516, #9517, #9518, #9519, #9522, #9523, #9528, #9529, #9530, #9531, #9532, #9533, #9534, #9542, #9544, #9545, #9546, #9547, #9548, #9549, #9550, #9551, #9552, #9553, #9554, #9555, #9556, #9557, #9563, #9566, #9578, #9579, #9580, #9581, #9582, #9583, #9590, #9594, #9601, #9607, #9609, #9614, #9616, #9621, #9625, #9626, #9630, #9632, #9639, #9641, #9642, #9643, #9644, #9645, #9646, #9647, #9648, #9649, #9650, #9651, #9652, #9658, #9660, #9664, #9665, #9666, #9673, #9674, #9678, #9679, #9680, #9681, #9683, #9685, #9686, #9690, #9693, #9694, #9695, #9697, #9700, #9707 | condizione ridondante × 356; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8867 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8781, #9131, #9538 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9430, #9539 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #8804, #8805, #8973, #8992, #9123, #9285, #9286, #9410, #9560, #9561, #9562, #9608, #9612, #9627, #9628, #9629 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9166 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #8808, #8838 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8812 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #8827, #8828, #8830, #8832, #8833, #8859, #8897, #8955, #8956, #9023, #9097, #9203, #9208, #9209, #9210, #9211, #9212, #9215, #9222, #9268, #9270, #9272, #9313, #9316, #9375, #9376, #9377, #9382, #9437, #9438, #9455, #9459, #9468, #9469, #9514, #9515, #9524, #9525, #9527 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8825 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #8857, #8858, #8860, #8967, #9204, #9205 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9000 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.2) [RHS<=0.6]` | #8831, #9004, #9200, #9207, #9296, #9385, #9389, #9454, #9458, #9465, #9466, #9467, #9474, #9520, #9600 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8836, #9370, #9373, #9381, #9384 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8999, #9120, #9483 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #8997, #9003, #9125 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9048 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #8871, #9432, #9689 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8888 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8889, #8890, #8891, #9687 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #9634, #9635, #9637, #9638 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8926, #9193, #9196, #9197, #9338, #9340, #9404, #9436, #9444 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #9447, #9699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #9109, #9383 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9002 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #9378, #9380 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #9013, #9688 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9508 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9016, #9017, #9018, #9019 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9175, #9176 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9535 `K <- (Al<=0.9, Ba<=0, Na<=0, Si<=1.2) [RHS<=0.6]` | #9099, #9536 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9117 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #9118, #9119, #9122, #9371, #9372, #9374, #9379, #9398, #9399, #9400, #9401, #9481, #9482, #9484, #9485 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.6 | #9121 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.5, Type<=4) [RHS<=0.6]` | #9124, #9310, #9393, #9442 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #9133 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #9179, #9540 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9299 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.4) [RHS<=0.6]` | #9349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9301 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9302 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9311, #9312, #9314 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9304 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=0.6]` | #9347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.1) [RHS<=0.6]` | #9307, #9308, #9315, #9394 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9453 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #9309, #9411, #9593, #9636 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9390 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9415 `K <- (Al<=1.2, Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #9422, #9423, #9428 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9416 `K <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=1.2, Type<=3) [RHS<=0.6]` | #9429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9719, #9721, #9722, #9723, #9725, #9733, #9734, #9738, #9741, #9744, #9745, #9748, #9751, #9754, #9755, #9756, #9758, #9763, #9768, #9769, #9772, #9777, #9778, #9780, #9789, #9801, #9807, #9808, #9809, #9811, #9832, #9834, #9840, #9843, #9844, #9845, #9848, #9849, #9850, #9856, #9858, #9863, #9879, #9899, #9900, #9901, #9902, #9905, #9912, #9913, #9917, #9920, #9924, #9925, #9927, #9928, #9930, #9931, #9935, #9936, #9938, #9941, #9943, #9953, #9954, #9955, #9959, #9960, #9962 | condizione ridondante × 69 |
| RHS=K, soglia 0.4 | #9991 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #9992, #9995, #9996, #10006, #10007, #10024, #10055, #10058, #10064 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #10200 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #10183, #10189, #10190, #10193, #10202, #10209, #10210, #10211, #10226, #10251, #10275, #10298, #10299, #10300, #10306, #10310, #10311, #10318, #10319 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10338, #10339, #10340, #10344, #10346, #10361, #10364, #10365, #10368, #10370, #10379, #10381, #10383, #10384, #10387, #10390, #10394, #10398, #10400, #10403, #10405, #10408, #10420, #10421, #10422, #10425, #10434, #10443, #10470, #10516, #10517, #10518, #10522, #10525, #10532, #10537, #10550 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 3 | #16504 `Ba <- (Type<=12) [RHS<=3]` | #16496, #16498, #16499, #16500, #16501, #16502 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16547 `Ba <- (Al<=0, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16509, #16657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16568, #16604 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669, #16834 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16798 `Ba <- (Al<=0.1, K<=0.7, Na<=1.2) [RHS<=2]` | #16515, #16520, #16521, #16523, #16636, #16684, #16764, #16769, #16792, #16827 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16678 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #16519, #16598, #16644, #16645, #16659, #16719, #16720, #16746, #16767, #16790, #16809, #16810, #16830, #16851 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16522, #16573, #16747 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16525, #16583, #16643 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16756 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.2) [RHS<=2]` | #16528, #16593, #16791, #16801 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16529 `Ba <- (Al<=0, Na<=1.2, Type<=4) [RHS<=2]` | #16679, #16829 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16603 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16599 `Ba <- (Al<=0, Mg<=1.2, Type<=1) [RHS<=2]` | #16533, #16638, #16774, #16826 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16808 `Ba <- (Al<=1.2, Ca<=3, Mg<=1.2, Na<=0.5) [RHS<=2]` | #16535, #16646, #16754 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16753 `Ba <- (K<=0.8, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16752, #16784 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16537 `Ba <- (Ca<=3, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #16639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16538, #16541, #16575, #16642, #16647, #16749, #16807, #16811 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16542 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #16665 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16543 `Ba <- (Ca<=1, K<=0.7, Na<=1.2, Si<=0.5) [RHS<=2]` | #16544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16620, #16721, #16724 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16782 `Ba <- (Ca<=2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | #16550, #16627, #16710 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16709 `Ba <- (K<=0.8, Na<=1.2, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16664, #16707 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16563 `Ba <- (Al<=0.6, K<=1.2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16623 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16555 `Ba <- (Al<=0.2, K<=0.8, Na<=1.1, Si<=0.8, Type<=4) [RHS<=2]` | #16621, #16722 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16560 `Ba <- (Al<=0.4, K<=0.7, Na<=1.2, Si<=1.2, Type<=4) [RHS<=2]` | #16561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16566 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16567 `Ba <- (Al<=0.3, K<=0.8, Na<=1.2, Si<=0.3, Type<=4) [RHS<=2]` | #16634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16570, #16698 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16717 `Ba <- (Ca<=3, Mg<=1.2, Na<=0.2) [RHS<=2]` | #16571, #16738 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16591 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #16574, #16739, #16765, #16796 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16839 `Ba <- (Ca<=3, K<=0.2, Si<=1.2) [RHS<=2]` | #16577, #16617, #16730 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16579, #16733 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16580 `Ba <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=2]` | #16675, #16716 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16763 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.2) [RHS<=2]` | #16581, #16778, #16825, #16831 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16755 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=2]` | #16582, #16786 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16628, #16697 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16696 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #16589, #16693, #16695 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16731 `Ba <- (K<=0.4, Si<=1.2, Type<=1) [RHS<=2]` | #16594, #16601 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16602 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16672 `Ba <- (Ca<=3, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16605, #16818 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16606, #16608, #16819 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16610 `Ba <- (Al<=0.3, Ca<=1, K<=0.9, Na<=1, Si<=0.5) [RHS<=2]` | #16629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16611 `Ba <- (Al<=0.4, Ca<=1, K<=0.9, Na<=1, Si<=0.3) [RHS<=2]` | #16630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16612 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16715 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16713 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16619 `Ba <- (K<=0.9, Na<=0.9, Si<=0) [RHS<=2]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16626 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16685 `Ba <- (Al<=0.2, K<=0.6, Na<=1.2, Si<=1.2) [RHS<=2]` | #16632, #16654, #16658, #16689, #16762 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16705 `Ba <- (K<=0.7, Na<=1.2, Si<=1.2, Type<=4) [RHS<=2]` | #16633, #16712 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16637 `Ba <- (Al<=1, Ca<=3, Mg<=0.7, Si<=1.2) [RHS<=2]` | #16787, #16788, #16852 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16640 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.2, Si<=0.3) [RHS<=2]` | #16824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16656 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16660 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #16661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16741 `Ba <- (Al<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16663 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16676 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #16677, #16805 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16681 `Ba <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=2]` | #16837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16683, #16691, #16692, #16761 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16776 `Ba <- (Al<=0.4, Ca<=3, Si<=0.1, Type<=4) [RHS<=2]` | #16702, #16772 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760, #16797, #16800 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16706 `Ba <- (K<=1.2, Na<=0.9, Si<=1.2, Type<=3) [RHS<=2]` | #16781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16750 `Ba <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=2]` | #16785 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16758 `Ba <- (ID<=12, K<=0.1, Na<=1.2) [RHS<=2]` | #16783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16845 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #16793 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16795 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16840 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17427, #17486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #16858, #17280, #17299, #17576, #17577 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045, #17051 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17464 `Ba <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #16860, #16911, #16913 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #17065, #17240, #17264, #17305 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16952 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #16864, #16960, #17237, #17247, #17544, #17546 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16963 `Ba <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #16968, #17250 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17262 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #16866, #17479 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16869 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #17147, #17214, #17290, #17294, #17309, #17319, #17440 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #17298, #17395 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16880 `Ba <- (Ca<=2, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=1]` | #17186, #17390, #17393 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16881 `Ba <- (Ca<=1, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16882, #17284, #17396 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16883, #16899, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #17273 `Ba <- (Al<=0.2, ID<=12, K<=0.1, Type<=0) [RHS<=1]` | #16888, #17151, #17263, #17531 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16897 `Ba <- (Al<=1.2, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #17083, #17329, #17347, #17419 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16898, #16948, #17453, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389, #17512 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #17191, #17192 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16903 `Ba <- (Ca<=2, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #17552 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16905 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=1]` | #17205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16906 `Ba <- (Ca<=2, Mg<=1.2, Na<=1, Si<=0.1) [RHS<=1]` | #17004 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16909 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #17112, #17209 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17506 `Ba <- (Al<=0.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17499, #17507 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17113 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.2) [RHS<=1]` | #16914, #17490 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17314 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17320 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16920 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #17271, #17471 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #17269 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16922 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #17311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16923, #16926, #17143, #17216, #17217, #17310, #17434, #17435, #17572 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16941, #16943, #17270, #17315 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17538 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.2) [RHS<=1]` | #16930, #17255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17539 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #17540 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16934, #17252, #17341, #17484 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17317 `Ba <- (Al<=1.2, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #16944 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17064 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #17053, #17235, #17543 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17068 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.2) [RHS<=1]` | #16953, #17224, #17226 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #17052, #17229, #17234, #17303, #17454, #17545 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16955, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16967 `Ba <- (Al<=0.5, ID<=11, Mg<=1.2, Na<=0.2) [RHS<=1]` | #16956, #17455 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17549 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16964, #16990, #17228, #17578 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16969 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #17348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17582 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16975, #17580, #17581, #17584 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17286 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #16976, #17070, #17188, #17306, #17391, #17392, #17394, #17547, #17548 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16995 `Ba <- (Ca<=1, ID<=11, K<=0.4, Si<=0.5) [RHS<=1]` | #16981 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17152 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16982, #17054, #17150 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16985 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0.3, Si<=1) [RHS<=1]` | #16984, #16986 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16991 `Ba <- (Ca<=1, ID<=12, K<=0.4, Si<=0.4) [RHS<=1]` | #17067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993, #17542 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17537 `Ba <- (Al<=1.2, ID<=12, K<=0.4, Si<=0.2) [RHS<=1]` | #16994, #17536 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16996 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #16997, #17066, #17071, #17238, #17244, #17304 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17000, #17001, #17002, #17009, #17423, #17478, #17534, #17569 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17008 `Ba <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #17003, #17481 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17343, #17418 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17011 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #17103 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17567 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17555 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17017 `Ba <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.4) [RHS<=1]` | #17019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17021 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #17184 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17322 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #17023, #17441, #17442, #17460, #17496 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17050 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #17055, #17062 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17245 `Ba <- (Al<=0.4, ID<=11, Na<=0.4, Si<=1.2) [RHS<=1]` | #17058 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17072 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.2) [RHS<=1]` | #17059, #17230, #17285 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17073 `Ba <- (Ca<=2, ID<=12, Na<=0.1, Si<=1.2) [RHS<=1]` | #17060, #17281 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17243 `Ba <- (Al<=0.2, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1]` | #17061, #17337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17480 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17069 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.2) [RHS<=1]` | #17487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17331 `Ba <- (K<=0.3, Na<=1, Si<=1.2, Type<=0) [RHS<=1]` | #17079, #17080, #17082, #17084, #17085, #17087, #17098, #17100, #17101, #17102, #17114 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #17106 `Ba <- (Al<=0.8, Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #17081 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #17090, #17218, #17583, #17591 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17108 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17135 `Ba <- (Al<=0.6, Ca<=1, K<=0.8, Na<=0.6, Si<=0.4) [RHS<=1]` | #17136, #17140, #17185, #17381 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17146 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #17503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17272 `Ba <- (Al<=0.6, ID<=12, K<=0, Type<=0) [RHS<=1]` | #17148 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #17527, #17528, #17533, #17551 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17155 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #17313, #17334 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17462 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #17183 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17211 `Ba <- (Al<=1.2, ID<=10, K<=0.1, Mg<=1.2) [RHS<=1]` | #17187, #17532 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17432 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #17197 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17206, #17207, #17353, #17508, #17517, #17564 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17215 `Ba <- (Al<=0.4, K<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #17318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17239 `Ba <- (Al<=0.7, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #17241, #17242 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #17246, #17339 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #17249, #17407 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #17253 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #17256 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #17274, #17340, #17384, #17526 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17400 `Ba <- (Al<=0.8, ID<=12, Si<=0.1) [RHS<=1]` | #17275 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #17520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17342 `Ba <- (Al<=1.2, ID<=10, K<=0.1, Na<=1.2) [RHS<=1]` | #17282, #17530 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #17485 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17316 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17398 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17514 `Ba <- (Ca<=1, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17388 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17429 `Ba <- (ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #17475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17489 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #17469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17523 `Ba <- (Al<=0.8, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #17525 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17535 `Ba <- (Al<=0.7, ID<=10, K<=1.2, Si<=0.8) [RHS<=1]` | #17541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17553 `Ba <- (Al<=0.6, Ca<=3, Mg<=1.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #17554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17587 `Ba <- (Al<=1, K<=1.2, Mg<=0.3, Si<=1, Type<=0) [RHS<=1]` | #17586, #17588 | sbilanciata × 2 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17596, #17597, #17598, #17612, #17672, #17690, #17693, #17696, #17734, #17750, #17788, #17795, #17805, #17810, #17868, #17869, #17870, #17873, #17883 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #17777 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17599, #17665, #17666, #17667, #17668, #17689, #17692, #17694, #17695, #17730, #17731, #17732, #17733, #17735, #17786, #17787, #17855, #17856, #17860, #17881 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17610, #17616, #17617, #17620, #17622, #17624, #17625, #17631, #17634, #17635, #17636, #17639, #17657, #17658, #17664, #17669, #17678, #17679, #17682, #17683, #17684, #17685, #17702, #17706, #17712, #17713, #17714, #17716, #17717, #17722, #17736, #17756, #17757, #17774, #17778, #17798, #17808, #17809, #17843, #17857, #17886, #17890 | condizione ridondante × 42 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17744, #17746, #17747, #17755, #17759 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17775, #17776 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17863 `Ba <- (Al<=0.3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0]` | #17670, #17871 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17687, #17707, #17783, #17852, #17853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17833 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #17688, #17834, #17854 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #17900 `Fe <- (Type<=12) [RHS<=1]` | #17892, #17893, #17894, #17895, #17896, #17897, #17898 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #17991 `Fe <- (Al<=0.2, ID<=12, Mg<=1.2) [RHS<=0]` | #17902, #17982, #18016, #18023, #18071, #18073, #18139, #18141 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #17952, #17992, #18017, #18030, #18062, #18063, #18101 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018, #18079 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #17906, #18102, #18164, #18168 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17908 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #18037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17940 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #17910, #17914, #17927, #17944, #17945, #18043 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #17941 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #17911, #17928, #17946 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17912 `Fe <- (Al<=1.2, Na<=0.3, Si<=0.2) [RHS<=0]` | #17999, #18153 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17915 `Fe <- (Al<=1.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #17996, #18152 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18090, #18113, #18140 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17967, #17980, #18004, #18032, #18036, #18082, #18099 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #17947 `Fe <- (Al<=0.7, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17919, #17930, #17942 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #17970, #18045, #18103, #18132 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17921, #17925, #17943, #18005, #18020, #18021, #18041, #18054, #18104 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #17951, #17958, #18047, #18057, #18093, #18095, #18127 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17923 `Fe <- (ID<=1, Na<=0.4) [RHS<=0]` | #18011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18175 `Fe <- (Al<=0.2, Type<=0) [RHS<=0]` | #17929, #17961, #18015 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #17931, #18014, #18085, #18112 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17986 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18064 `Fe <- (K<=0, Na<=0.1) [RHS<=0]` | #17936 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17948, #17988, #17989, #18013, #18059, #18069, #18097, #18106, #18108, #18109, #18137, #18138, #18156 | condizione ridondante × 13 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17949 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17956, #17957, #17971, #18122, #18123, #18126, #18128, #18173 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #17972 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #17959, #18046 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18144 `Fe <- (Al<=0.5, ID<=9, K<=0.7, Si<=0.7) [RHS<=0]` | #17960, #18145 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17962, #17976, #17978, #17987, #18022, #18107, #18130, #18133, #18134, #18136, #18147, #18148, #18149 | condizione ridondante × 13 |
| RHS=Fe, soglia 0 | #18125 `Fe <- (ID<=9, K<=0.2, Na<=0.4, Si<=1.2) [RHS<=0]` | #17968 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18084 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #17969, #18172 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17974 `Fe <- (Al<=0.2, Mg<=1.2, Type<=1) [RHS<=0]` | #18019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17979 `Fe <- (Al<=0.7, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #18117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18025, #18026 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18012 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #18070, #18072 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18024 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #18124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18027, #18028, #18091, #18118, #18119, #18120, #18121, #18163, #18165 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089, #18159, #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18042, #18044, #18052, #18067, #18129, #18135, #18157 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #18142 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18143 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #18051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18074 `Fe <- (Al<=0.4, ID<=12, Si<=0.2) [RHS<=0]` | #18075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18166 `Fe <- (ID<=9, Na<=0.3, Si<=1.2) [RHS<=0]` | #18169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18179 `Type <- (Ca<=12) [RHS<=6]` | #18177, #18182, #18183, #18184 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18195, #18197, #18200 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194, #18201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18297 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #18235, #18248, #18262, #18263, #18264, #18280, #18286, #18288, #18298 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #18239 `Type <- (Al<=0, Ca<=3, Na<=0.1, Si<=0.1) [RHS<=2]` | #18238, #18244, #18251, #18287, #18290, #18291 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18306 `Type <- (ID<=12, Mg<=1, Na<=0.3) [RHS<=1]` | #18307, #18350, #18419 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18308 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #18335, #18454 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18310 `Type <- (Al<=1.2, ID<=7, Na<=0.5) [RHS<=1]` | #18312, #18329, #18331, #18344, #18371, #18431, #18433, #18443, #18455 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18311 `Type <- (Al<=1.2, ID<=8, Na<=0.3) [RHS<=1]` | #18330, #18336, #18345, #18359, #18367, #18432, #18438, #18446 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18313 `Type <- (Al<=1.2, ID<=2, Na<=1.2) [RHS<=1]` | #18328, #18343, #18430 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #18384 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #18314, #18332, #18346, #18434 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18315 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #18372 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18373, #18417, #18440 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18327 `Type <- (ID<=3, K<=0.3, Na<=1.2) [RHS<=1]` | #18352, #18357 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18355, #18378, #18393, #18396 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394, #18410, #18415, #18426, #18437, #18439, #18449, #18450 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18339 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #18349, #18360, #18361, #18429, #18444, #18445 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18341 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #18364, #18406, #18420 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18348 `Type <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.5) [RHS<=1]` | #18427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18428 `Type <- (Al<=0.2, Ca<=2, ID<=12, Si<=0.6) [RHS<=1]` | #18351, #18381, #18418 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411, #18412 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18376 `Type <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #18441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18392, #18442 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18395 `Type <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.6) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18401 `Type <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #18399, #18402, #18403 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18456 `Type <- (Ca<=1, ID<=12, Mg<=1.2) [RHS<=1]` | #18457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18610, #18626, #18629, #18638, #18738 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18463, #18475, #18483, #18490, #18500, #18599, #18630, #18650, #18659, #18714, #18716, #18740 | condizione ridondante × 12 |
| RHS=Type, soglia 0 | #18464 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #18631, #18715, #18718, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18468 `Type <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #18607 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18736 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #18470 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471, #18484, #18501, #18525, #18526, #18594, #18622, #18624, #18689, #18690, #18691 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18478 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18486, #18504, #18597, #18600 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #18648 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #18496, #18579, #18704, #18723 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18498, #18499, #18531, #18532, #18534, #18536, #18555, #18566, #18580, #18581, #18618, #18619, #18621, #18635, #18657, #18658, #18660, #18687, #18688, #18701, #18726, #18727, #18728 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 11 |
| RHS=Type, soglia 0 | #18596 `Type <- (Al<=0.3, ID<=5, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18593, #18598 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16497 | `Ba <- (Na<=1.2) [RHS<=3]` | 575 |
| 16500 | `Ba <- (K<=1.2) [RHS<=3]` | 820 |

Copertura: Cov(A→B) = 97.90%, Cov(B→A) = 68.97%; il minimo è 68.97%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 15256 regole riduce il termine quadratico di circa **1.5 volte** ((18747/15256)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13898 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_1/soglia_12/rfd_potate_glass_22_1_soglia_12.csv`
