# Potatura semantica delle RFD — glass_64_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_64_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 10706 |
| RFD rimosse | 8041 |
| Riduzione | 42.9% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 10706 |
| Cluster con più di una RFD | 2458 |
| Cluster da una sola RFD | 8248 |
| RFD con donor set vuoto (non fuse) | 6823 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.07x |

## Lettura del risultato

La riduzione è 42.9% (8041 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2458 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 8 regole; rappresentante scelta: #11434 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11373 | `Ca <- (Ba<=2, K<=0.9, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | 5 | 630 | 0.4797 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 11433 | `Ca <- (K<=0.9, Mg<=1.2, Na<=1, Type<=2) [RHS<=4]` | 4 | 577 | 0.5610 | 0.0970 | sbilanciata (somma distanze 0.5610 contro 0.4777) |
| 11434 | `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | 4 | 639 | 0.4777 | 0.0000 | **rappresentante** |

La regola #11373 ha 5 attributi LHS contro 4 di #11434, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 31 regole; rappresentante scelta: #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16598 | `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | 3 | 71 | 3.9824 | 0.1410 | sbilanciata (somma distanze 3.9824 contro 1.6386) |
| 16768 | `Ba <- (Al<=0.1, Ca<=4, K<=0.1) [RHS<=2]` | 3 | 116 | 3.9988 | 0.1392 | sbilanciata (somma distanze 3.9988 contro 1.6386) |
| 16827 | `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | 3 | 79 | 1.6386 | 0.0000 | **rappresentante** |
| 16830 | `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]` | 3 | 78 | 1.8108 | 0.0127 | sbilanciata (somma distanze 1.8108 contro 1.6386) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #16827 ha la somma di distanze minima (1.6386). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #16768 (3.9988). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43, #220 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #21, #105, #230, #253 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #130 `Na <- (Ca<=1, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #28, #34, #114, #118, #235 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #30, #141, #206, #281, #282 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #46, #234, #277 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #45, #92, #94, #107, #109, #110, #119, #121, #133, #135, #232, #236, #240, #242, #256, #258 | condizione ridondante × 17 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #36, #131, #152, #216, #221, #238 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #134 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #37, #116, #246 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #38, #41, #56, #117, #122, #244, #278 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #229 `Na <- (Al<=0.1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #42 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #245 `Na <- (Al<=0.7, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.2]` | #47, #113 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #55 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #58 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #61, #214 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #261, #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71, #167 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #79 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #142, #165, #168, #193, #237, #269, #270, #273, #284, #285, #286, #288, #289 | condizione ridondante × 13 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #276, #290 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #124 `Na <- (Al<=0, Ca<=4, ID<=3) [RHS<=1.2]` | #233 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #126, #200, #209, #210, #224, #259, #280 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #148, #179, #274 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #260 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196, #275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #222 `Na <- (Al<=0, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1.2]` | #250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #297 `Na <- (Al<=0.5, ID<=12, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #294, #346 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #376 `Na <- (Al<=0.4, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.1]` | #295, #299, #354, #355, #356, #399 | condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #298, #300, #307, #341, #349, #374, #375, #380, #383, #384 | condizione ridondante × 10 |
| RHS=Na, soglia 1.1 | #302 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #305, #344, #379 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #364 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #335 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #381 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #340, #373, #377 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #368, #371, #403, #404, #405 | condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #406 `Na <- (Ca<=0, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #392 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #412, #415, #416, #420, #431, #437, #444, #446, #450, #451, #454 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #447 `Na <- (Al<=0.5, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #421, #430, #435 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1 | #427 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #424 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #492 `Na <- (Al<=0.1, Ca<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #460, #461, #462 | condizione ridondante × 3 |
| RHS=Na, soglia 0.9 | #463 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #464, #465, #466, #470, #489, #490 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #494, #496, #497 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #472 `Na <- (Al<=0.1, Ba<=0, K<=0, Si<=0.1, Type<=0) [RHS<=0.9]` | #515, #516 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #500 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #478, #484, #495, #498 | condizione ridondante × 4 |
| RHS=Na, soglia 0.8 | #551 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #520, #522 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #524 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #521, #534, #549 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #569 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #630 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #602, #603, #604, #605, #606, #607, #622, #623 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.2 | #739 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #752, #756, #759, #779, #788, #792, #793, #795, #798, #799 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.1 | #864 `Mg <- (Al<=0.3, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.1]` | #830, #832 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #846 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #861, #892 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #916 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #859, #860, #906 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #878 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.9, Type<=4) [RHS<=1.1]` | #879, #881 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1097, #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1030 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #927, #929, #945, #969, #974, #1073, #1101, #1102, #1115 | condizione ridondante × 9 |
| RHS=Mg, soglia 1 | #942 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #943 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1]` | #1063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014, #1096 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #977 `Mg <- (Al<=0.5, Ca<=0, K<=0.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #978, #981, #1010, #1011, #1025, #1026, #1027, #1045, #1046, #1048, #1060, #1078 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1064, #1067, #1111 | condizione ridondante × 6 |
| RHS=Mg, soglia 1 | #1000 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1015 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1353 `Mg <- (Al<=0.4, Ca<=0, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1121, #1145, #1146, #1148, #1163, #1248, #1250, #1252, #1254, #1255, #1260, #1262, #1266, #1355, #1356, #1357, #1366, #1371, #1373, #1425, #1427 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.9 | #1420 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1128 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1205 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1181 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1245 `Mg <- (K<=0, Na<=0, Type<=0) [RHS<=0.9]` | #1182, #1184, #1231, #1239, #1240 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #1203 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1204 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1207 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1311 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1398 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1217, #1319, #1423 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1396 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #1219, #1316 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1220, #1317, #1339 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1223 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1300, #1313, #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271, #1314, #1318, #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1334 `Mg <- (Ca<=1, ID<=12, K<=0, Na<=0.2, Si<=0.2, Type<=1) [RHS<=0.9]` | #1335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1348 `Mg <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #1384 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1590 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1444, #1467, #1507, #1518, #1566, #1570, #1575, #1596, #1623, #1655 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1492, #1512, #1595 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1489, #1656, #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1506 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1649, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #1599 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #1532 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1646 `Mg <- (Ba<=0, Ca<=0, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1535, #1536 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1632 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668, #1740, #1755, #1779 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1703 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1717, #1747, #1748, #1758, #1787, #1788 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1772 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #1710, #1782 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711, #1784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771, #1781, #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #1965 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #1894, #1895, #1941, #1949, #1951, #1966, #2015, #2060 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1896 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #1997, #2003, #2017 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1935, #1946, #2055 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #2044 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2107, #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2105, #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2154 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #2132, #2165, #2191, #2204 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2205 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #2157, #2158, #2183, #2196 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #2218 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2160, #2171, #2211, #2231 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #2202 `Mg <- (Al<=0.1, ID<=4, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2189, #2203 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2193 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #2197, #2215, #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2198 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2232, #2233, #2234 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #2287 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #2235, #2259, #2288, #2299 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2418 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #2410, #2414, #2443, #2460, #2463, #2511 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #2429 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2411, #2425, #2446, #2458, #2461, #2488, #2492, #2516 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2412 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.4, Type<=4) [RHS<=1.2]` | #2415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2419 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #2453 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2487 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2420, #2499, #2509 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2477, #2502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2422 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #2470, #2504 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2508, #2510, #2512 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2428, #2464, #2469, #2503, #2514 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #2515 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2427, #2471, #2473 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2430, #2462, #2490 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444, #2445, #2457, #2459, #2489 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2466, #2493, #2527 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2468 `Al <- (K<=1.2, Na<=0.1, Type<=0) [RHS<=1.2]` | #2437, #2480, #2533 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2448 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #2447, #2531 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2486, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2474 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2529 `Al <- (Ca<=3, ID<=10, Na<=0.1) [RHS<=1.2]` | #2476, #2478 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2536, #2582, #2621, #2647, #2648, #2682, #2695, #2698 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2594 `Al <- (Ca<=0, Mg<=1.2, Si<=0.4, Type<=1) [RHS<=1.1]` | #2537, #2547, #2600 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2538, #2544 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2575 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2541, #2542, #2545, #2549, #2551, #2569, #2583, #2593, #2595, #2603, #2615, #2622, #2623, #2660, #2675, #2701, #2702, #2713, #2718 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2543 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=1.1]` | #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2548, #2550, #2570, #2571, #2617, #2618, #2677, #2678, #2679 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2601 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2669 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=1) [RHS<=1.1]` | #2556, #2580, #2631, #2632, #2668, #2690, #2699 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2568, #2628, #2673, #2692, #2700, #2703, #2705, #2710 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2651 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #2561, #2726 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2657 `Al <- (Ca<=1, ID<=12, K<=0.4, Si<=0.6) [RHS<=1.1]` | #2562, #2579, #2588, #2607, #2653, #2655, #2670, #2671, #2719 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2627, #2663, #2666, #2694, #2696 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2565, #2616, #2630, #2645 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2709 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2646, #2683, #2728 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2634 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2659, #2661, #2737 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2612, #2640, #2681, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581, #2697, #2730 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2596, #2720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2684 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2608 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2611 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #2733, #2735 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2712 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2793 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2739, #2831, #2853, #2893, #2952, #2958, #2959, #2968, #2985, #3000 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2740, #2759, #2794, #2860, #2861, #2913, #2960, #2967, #2984, #3001 | condizione ridondante × 10 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2838, #2894, #2986 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2842, #2868, #2927, #2941, #3006 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2836, #2859, #2867, #2882, #2997 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745, #2797, #2938, #3005 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2747, #2805, #2845, #2852, #2857, #2858, #2866, #2914, #2922, #2947, #2949 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2998 `Al <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=1]` | #2748, #2752, #2803, #2809, #2810, #2830, #2978 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2824 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #2750, #2751, #2771, #2826, #2863, #2872, #2929, #2930, #2983, #2999 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2800, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755, #2885, #2937 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2916 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2757, #2917, #2936, #2970, #3022 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2779, #2784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2777, #2785, #2877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2906 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #2764, #2778, #2787, #2878, #2904, #2944, #2955, #3014, #3015 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821, #2888 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2774 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2873, #2990 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2788 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #2814, #2900 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2791 `Al <- (Ca<=1, ID<=12, K<=0, Si<=0.6) [RHS<=1]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2822 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #2795, #2796, #2844, #2855, #2897, #2919, #2950, #2972, #3002, #3003 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2799 `Al <- (Ca<=1, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #2807, #2851, #2865, #2948 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2829 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #2911 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2832 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #2839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3010 `Al <- (Ba<=1, ID<=7, Na<=0.6, Si<=0.4) [RHS<=1]` | #2833, #2840, #2963, #3009 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2961 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2965 `Al <- (ID<=7, K<=0.7, Na<=0.3, Si<=1) [RHS<=1]` | #2835, #2892, #2942, #2962 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2846, #2848, #2849, #2850, #2901, #2902, #2903, #2910, #2933, #2956, #2957, #2981, #3017 | condizione ridondante × 13 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2954, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2884, #2890 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3018 `Al <- (ID<=10, Na<=0.2, Si<=0.4) [RHS<=1]` | #2891 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2898 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #2896, #2920 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2925, #2926, #2939, #2940 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2935 `Al <- (K<=1.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #2994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3023 `Al <- (Ca<=2, ID<=4, Na<=0.3) [RHS<=1]` | #2945, #3004 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3396 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3028, #3064, #3166, #3172, #3188, #3253 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3029 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3066, #3171, #3272, #3379, #3403 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3031 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #3056, #3057, #3067, #3132, #3162, #3234, #3248, #3291, #3294, #3330, #3376, #3377, #3402, #3425 | condizione ridondante × 14 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3239, #3340 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3033, #3059 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3035 `Al <- (ID<=12, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3034, #3113, #3178, #3181, #3204, #3371 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3039, #3193, #3233, #3237, #3243, #3338 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3241, #3244, #3332 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3422 `Al <- (ID<=4, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3041, #3232, #3348, #3443 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3346 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #3042, #3053, #3428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3045, #3046, #3112, #3304 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3060, #3115, #3275 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3075, #3086, #3109, #3207, #3283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3080, #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3161 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #3051, #3085, #3342, #3370 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3054 `Al <- (ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #3417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3314 `Al <- (Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3058, #3312 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3061, #3175, #3270, #3315 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3316 `Al <- (Ca<=1, ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3062, #3372 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3250 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #3063, #3164 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3123, #3305 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3068 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3236, #3260, #3308, #3447 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069, #3159, #3378 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3078 `Al <- (Ca<=0, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3103, #3206, #3353, #3385, #3436, #3437 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3081, #3090, #3282, #3439 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3082 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3341 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3089 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #3119, #3209 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3091 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3093, #3134, #3219, #3324, #3381 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3092 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3135, #3382 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3094, #3099, #3136, #3137, #3138, #3229, #3386 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #3095 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.9]` | #3098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3096, #3139, #3140, #3288, #3319, #3387 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3097 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #3388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3102 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #3383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3252 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3111 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3125, #3216, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3120 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #3299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3121 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3122, #3197, #3276, #3278, #3306, #3307, #3380 | sbilanciata × 7 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3344, #3347, #3408, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3227, #3230, #3442 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202, #3203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3131, #3358, #3360, #3418 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3212, #3295 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3214 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3215 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #3156, #3280, #3297, #3309, #3352, #3406, #3412 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3157 `Al <- (Ca<=1, K<=0, Mg<=1.2, Si<=0.2) [RHS<=0.9]` | #3221, #3438 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3165 `Al <- (ID<=7, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3167 `Al <- (ID<=6, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3170 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3194, #3195, #3267, #3268 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3235 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #3179, #3183, #3185, #3191, #3263, #3265, #3337, #3339, #3446, #3448 | condizione ridondante × 10 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3180, #3184 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3189 `Al <- (Ba<=0, ID<=9, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3198, #3334 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3192, #3335, #3336 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3356 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3238 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3290 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3261 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3277 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #3264, #3317 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3345 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3357, #3359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451, #3588 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3453, #3558, #3589 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3459, #3462, #3463, #3469, #3473, #3657, #3713, #3714 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3460 `Al <- (ID<=12, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #3600, #3636, #3712, #3754 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3493, #3599, #3711, #3726 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3465 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3521, #3583 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3472 `Al <- (ID<=10, K<=1.2, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3604 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3617 `Al <- (ID<=10, K<=0.5, Na<=0) [RHS<=0.8]` | #3474, #3502, #3504, #3598, #3607, #3669, #3732, #3747 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3658 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #3476, #3478, #3524, #3536, #3563, #3618, #3659, #3684, #3687, #3699, #3700, #3701, #3710, #3720, #3721, #3722 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3512, #3528, #3696 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3511, #3527, #3590 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3488, #3509, #3510, #3525, #3526, #3591, #3592 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3490 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #3489, #3513, #3560, #3593 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3516, #3532, #3533, #3562, #3596, #3672, #3706, #3709 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3514, #3530, #3594, #3728 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3515, #3531, #3595 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3498 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3500 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3704, #3723, #3730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3501 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3694 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #3506, #3565 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3507 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #3517, #3520, #3566, #3746 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3508 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #3545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3538 `Al <- (ID<=1, K<=1.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #3665, #3735, #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3539 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3653, #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3556 `Al <- (Ca<=0, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3677 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3629 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3564, #3656, #3666, #3736 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3611 `Al <- (K<=0.2, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=0.8]` | #3641, #3651 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3627 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3664, #3734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3662, #3737 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3638 `Al <- (ID<=12, K<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.8]` | #3671 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3642 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3652 `Al <- (K<=0.4, Mg<=1.2, Na<=0.2, Si<=0, Type<=1) [RHS<=0.8]` | #3682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3707 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3811 `Al <- (Ba<=0, Ca<=1, ID<=12, Na<=0) [RHS<=0.7]` | #3763, #3822, #3841, #3852, #3872, #3915, #3920, #3928, #3930, #3979, #4000, #4022, #4030, #4083, #4084 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3771, #3813, #3881, #3882, #3895, #3907, #3908, #3941, #3957, #3964, #3988, #3992, #4034, #4037, #4060, #4071, #4075, #4077, #4099 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3776 `Al <- (ID<=7, K<=0.3, Mg<=1.2, Si<=0) [RHS<=0.7]` | #3877 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3986 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #3785, #3951 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3792, #3864, #3865 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3969 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3793, #3809, #3821, #3857, #3866, #3972 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4055 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3794, #3867 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3808 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #3795, #3807, #3820, #3859, #3860, #3861 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3946, #4007 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3950, #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3922 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3805, #3912, #3971, #4058 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #3806 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.7]` | #3855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4053 `Al <- (ID<=1, K<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3814 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3815, #3896, #3910, #4076 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3989, #4050 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3980, #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4089, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #4004, #4029, #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3833 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3827, #3995, #4040, #4044, #4048, #4088, #4091 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4038, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3842 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.6, Type<=1) [RHS<=0.7]` | #3844, #3883, #3884, #3938, #3952, #4003 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3953 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3843, #3880, #3897, #3939, #3955, #4032, #4033, #4035 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3845 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.7]` | #3998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3894 `Al <- (ID<=8, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3856, #3903, #3904, #3925, #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3891 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #3862 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3869 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #3870, #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3916, #3924 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3878 `Al <- (ID<=8, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4056 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3886, #3890, #3905, #3970, #3975 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3918, #3919 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4074 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #3893, #3923, #4078 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #4031 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3990 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3993 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3994, #4042 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4041 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #3996 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3997 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4015 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #4057 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #4052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4101, #4103, #4109 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4102 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #4106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4163 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4110 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4189 `Al <- (Ba<=0, ID<=12, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4117 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4125 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #4130, #4157 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129, #4159, #4258 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4257 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #4128, #4290, #4299 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4131 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #4162, #4191, #4273, #4292, #4320 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4169, #4190, #4317, #4322, #4399, #4427, #4469, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4138, #4139, #4198, #4199, #4202, #4213, #4244, #4289, #4291, #4306, #4381, #4405, #4406, #4426, #4429 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413, #4417, #4418 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408, #4436 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4167 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #4396, #4441, #4470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4307 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #4180, #4309, #4342 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4316 `Al <- (Ba<=0, ID<=10, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4181, #4234, #4240, #4310, #4315, #4339 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4304 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4183, #4335 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4184 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #4187, #4337, #4343 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4230 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.6]` | #4185, #4358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4186, #4237, #4266, #4344, #4366, #4367, #4440 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4194, #4296, #4446, #4447 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4222 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #4398, #4435, #4472 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4420 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4232, #4238, #4362, #4370, #4415 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4428 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4233, #4268 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4419 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #4235, #4312, #4313, #4336, #4365 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4247 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4239, #4267, #4363 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4458 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4297, #4439 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4352 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4303, #4460 | sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4305 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4355 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4636 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4515, #4578, #4581, #4639, #4659, #4681, #4717, #4735, #4757, #4764, #4765, #4788, #4789 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4516 `Al <- (Ba<=0, ID<=10, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #4529, #4558, #4618, #4679, #4687, #4706, #4737, #4766, #4770 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #4531 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4527, #4708, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.5 | #4651 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #4574, #4654, #4660, #4669, #4691, #4711 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4742 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #4610, #4693, #4733 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.5 | #4650 `Al <- (ID<=2, K<=1.2, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4665, #4680, #4684, #4786 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4741, #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4794 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #4791, #4869, #4876, #4879 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4906, #4930, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #4976 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.2 | #5057 `Al <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #5073, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125, #5258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5429 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.2]` | #5128, #5146, #5181, #5334, #5374, #5491, #5493 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5335, #5381 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5131 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.2]` | #5148, #5237, #5324, #5359, #5366, #5368, #5392, #5414, #5449, #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5304 `Si <- (ID<=12, K<=1.2, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5134, #5201 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5135, #5301, #5305, #5360, #5391, #5397, #5526 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5247, #5337 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5138 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5142, #5375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5311 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5139, #5428, #5431, #5494 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5167 `Si <- (Al<=0, K<=0.4, Na<=0.3, Type<=0) [RHS<=1.2]` | #5141, #5145, #5222, #5223, #5224, #5413 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #5147 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #5358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531, #5533 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5156 `Si <- (Ba<=0, Ca<=0, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #5179, #5328, #5378, #5456, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160, #5233, #5257, #5426 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5163, #5267 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5171, #5436, #5476 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5174 `Si <- (Al<=1.2, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5180 `Si <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5199 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5198, #5317, #5437, #5524 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5332 `Si <- (Ca<=0, Mg<=0.9, Na<=0.1) [RHS<=1.2]` | #5210, #5309, #5497, #5502 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5386 `Si <- (K<=0.1, Mg<=0, Na<=0.2, Type<=4) [RHS<=1.2]` | #5211, #5212, #5270 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5217, #5221, #5262, #5268, #5269 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5340 `Si <- (Al<=0.7, Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.2]` | #5220, #5342, #5470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5398 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5239, #5438, #5440 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5520 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5248, #5296, #5302, #5303, #5341, #5363 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5355 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5259, #5271 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5266 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5489 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #5286, #5447, #5464 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5488 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #5287, #5446, #5448, #5463 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5474 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307, #5349 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5421 `Si <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=1.2]` | #5316, #5487 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361, #5462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5362 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5385 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5336, #5411 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5343 `Si <- (Al<=0.1, Ca<=1, ID<=12, K<=0, Na<=0.6) [RHS<=1.2]` | #5518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5344 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5345, #5534 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5356 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5384 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445, #5461 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5377 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5467 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5407 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #5405, #5477 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5505 `Si <- (Al<=0.4, Ca<=0, Fe<=0, K<=0.4, Na<=0.2) [RHS<=1.2]` | #5452, #5453, #5506 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5468 `Si <- (Ca<=1, ID<=10, K<=0.1, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #5469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5512 `Si <- (Al<=0, Ca<=4, ID<=4, Mg<=0.5) [RHS<=1.2]` | #5513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5546, #5608, #5728, #5763, #5806 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5553, #5807 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725, #5761 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5755, #5843, #5844, #5850 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5565 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #5605, #5759 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5590, #5601, #5732 | sbilanciata × 4 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597, #5657, #5855 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5782 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #5587 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5595, #5743 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5733 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #5594, #5688, #5741, #5748, #5838 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5596 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5687 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5705 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #5609 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5731, #5830, #5853 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5621 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5775 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5854 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.4) [RHS<=1.1]` | #5624 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5626 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5742, #5764 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627, #5658 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5634 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #5696, #5703 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5641 `Si <- (Ca<=0, Mg<=0.7, Na<=0.1) [RHS<=1.1]` | #5636 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5638, #5682, #5749 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5640 `Si <- (Ca<=1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5706, #5846 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5708 `Si <- (K<=0, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.1]` | #5642, #5670, #5711, #5721, #5750, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5818 `Si <- (Ba<=0, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5643 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5692, #5758 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5698, #5719 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753, #5799, #5815 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5713 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5847 `Si <- (Al<=0.6, K<=0.3, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5715 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5717 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5802, #5803 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5723, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5745 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5777, #5796, #5797, #5826, #5836 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5842 `Si <- (Al<=0.1, Ca<=1, ID<=5, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #5795 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5819 `Si <- (Al<=0.1, Ca<=4, ID<=1, Mg<=0.3) [RHS<=1.1]` | #5808 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5817 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #5829 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6119, #6168, #6169 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #5867, #6130, #6135 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #6001 `Si <- (Ca<=0, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5862, #5869, #5925, #6071, #6078, #6142, #6173, #6193, #6226, #6231, #6234 | condizione ridondante × 11 |
| RHS=Si, soglia 1 | #6102 `Si <- (Al<=0.6, ID<=12, Mg<=0, Na<=0.2) [RHS<=1]` | #5870, #6141 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #6014, #6253 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5882 `Si <- (ID<=7, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6006, #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5884 `Si <- (ID<=4, K<=1.2, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5888 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #5885, #5920 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6096 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #5886, #6008, #6097, #6182 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5887, #5900, #5901, #5914, #6122, #6279 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #5889 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #6183 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5894 `Si <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.3) [RHS<=1]` | #6110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5895, #5906, #5913, #6112, #6120 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #5897 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5922, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5904 `Si <- (Al<=0.3, Ba<=1, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6238, #6246 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6010 `Si <- (Al<=0, K<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5928, #6128, #6131, #6133, #6138, #6139, #6160, #6219 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5945, #6052, #6267 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #5954, #6053 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #5947 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5953, #6080, #6090 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5950 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #5955, #6212 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5951 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0, Na<=0.6) [RHS<=1]` | #5983, #6217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6113 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5952 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #5995, #6038 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6077, #6082, #6137 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6007 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6064 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #6189 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6086 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6254 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6105 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.7) [RHS<=1]` | #6220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6115 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #6136, #6262 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6123 `Si <- (Al<=0.2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1]` | #6255 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6252 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #6236, #6237 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #6261 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #6278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6506 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #6294 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6325, #6385 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302, #6317, #6478, #6509 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6312, #6313, #6469, #6474, #6563 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6304 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6305 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6319, #6481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6306 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #6318, #6470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6308 `Si <- (ID<=12, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6309, #6393, #6414 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6311 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.1) [RHS<=0.9]` | #6459 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6416 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6337 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418, #6426 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6411 `Si <- (Al<=0.8, ID<=12, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6354 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6482 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=1.1) [RHS<=0.9]` | #6362, #6398, #6399, #6513, #6521, #6524, #6528, #6529 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #6373 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415, #6417, #6435 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6423 `Si <- (Al<=0.2, ID<=12, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6461, #6464 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6449 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6440 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6454 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #6489, #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6456 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6468, #6499, #6505 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6483 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #6471, #6561 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6536 `Si <- (Ca<=1, ID<=8, K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=0.9]` | #6545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6576, #6595, #6692, #6836 | condizione ridondante × 5 |
| RHS=Si, soglia 0.8 | #6589 `Si <- (ID<=5, K<=1.2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6590 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602, #6742, #6840 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6669, #6852 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6877 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #6623 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6748 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.9) [RHS<=0.8]` | #6624, #6631, #6632, #6635, #6724, #6725, #6811 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6625, #6633, #6691, #6723, #6729, #6835 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #6626 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6694, #6721, #6727, #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6627, #6628, #6770 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6629 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #6634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6708 `Si <- (Al<=0.1, ID<=4, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #6630, #6804 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6643 `Si <- (Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6744 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6667 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6668 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #6702, #6796, #6797, #6839 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6699 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6790 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6707, #6800, #6874 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788, #6789 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6734 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #6722, #6791, #6792, #6794, #6795, #6805, #6829 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6882 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6868 `Si <- (Al<=0.1, Ca<=1, ID<=8, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #6855, #6872 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6969 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6936, #6952 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6970 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #6938, #6946 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7044 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #7045, #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7102, #7108, #7143 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7096 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.2, Na<=0.3) [RHS<=0.5]` | #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7278, #7282, #7303, #7304 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #7251 `K <- (Al<=0.8, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7270, #7276, #7279 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7265, #7277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7262, #7263, #7264, #7275, #7290, #7293, #7296, #7297 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #7257 `K <- (Ba<=0, ID<=4, Si<=1.2) [RHS<=1.2]` | #7272 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7259 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #7260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7261 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7286 `K <- (Al<=0.8, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7273, #7299 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7274 `K <- (Al<=0.6, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #7288, #7289, #7300 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7367 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7407 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #7306, #7331, #7352, #7355, #7381, #7382, #7426, #7428 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7431 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #7308, #7315, #7317, #7318, #7319, #7327, #7337, #7338, #7354, #7419, #7424 | condizione ridondante × 11 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7310 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #7329, #7332, #7347, #7353, #7368, #7383, #7421, #7427 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #7311 `K <- (Al<=1.2, Ba<=0, Si<=0.1) [RHS<=1.1]` | #7360, #7380, #7386, #7387, #7411, #7416 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7314 `K <- (Ca<=2, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7340, #7396 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7321, #7345, #7390 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7322 `K <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=2) [RHS<=1.1]` | #7370, #7384, #7389 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7323 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1.2, Type<=1) [RHS<=1.1]` | #7325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7324 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7414 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #7326 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7365 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1) [RHS<=1.1]` | #7328, #7364, #7385 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7336 `K <- (Al<=0.5, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7404, #7425, #7429 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7343 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.3, Type<=5) [RHS<=1.1]` | #7392 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7344 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=1.1]` | #7377, #7379 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7348 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7349, #7350, #7398, #7399, #7400 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7393 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=5) [RHS<=1.1]` | #7351 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7363 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #7410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7366 `K <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=1.2, Si<=1) [RHS<=1.1]` | #7369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7378 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.6) [RHS<=1.1]` | #7391 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7420 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7433 `K <- (Ba<=0, ID<=12, Mg<=0.7, Si<=1.2) [RHS<=1]` | #7434, #7472, #7560, #7565, #7566, #7567, #7568, #7586, #7587 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #7532 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.2, Si<=1.2) [RHS<=1]` | #7435, #7454, #7546, #7569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #7436 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Type<=0) [RHS<=1]` | #7463, #7528 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7475 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7491 `K <- (Al<=1.1, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=1]` | #7441, #7527, #7536, #7556 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7443 `K <- (Ba<=1, Ca<=1, Na<=1.2, Type<=1) [RHS<=1]` | #7537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7445 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #7453, #7456, #7465, #7466, #7505 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7448 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.2) [RHS<=1]` | #7473, #7501 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7451 `K <- (Al<=1.2, Ca<=0, Si<=1.2) [RHS<=1]` | #7573, #7574, #7581 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7455 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #7531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7457, #7467, #7469, #7508, #7539, #7545 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7509 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7470 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7471 `K <- (Ba<=1, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #7585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7474 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=1.2) [RHS<=1]` | #7498, #7500, #7515, #7516, #7548, #7578 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7476 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #7499, #7514, #7517 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7524 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #7477, #7523, #7541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7570 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.2) [RHS<=1]` | #7481 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7563 `K <- (Ca<=1, Na<=0.9, Si<=1.2, Type<=2) [RHS<=1]` | #7482, #7494 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7483 `K <- (Al<=1.2, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7486 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=3) [RHS<=1]` | #7487, #7555, #7557 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7529 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.2, Type<=1) [RHS<=1]` | #7488, #7550, #7552, #7553 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | #7490, #7551, #7554 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7495 `K <- (Ba<=0, Na<=0.1, Si<=0.7, Type<=3) [RHS<=1]` | #7503, #7576 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7519 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7592 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7520 `K <- (Al<=1.2, Ba<=0, Mg<=0.6, Na<=1.2, Si<=1) [RHS<=1]` | #7530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7558 `K <- (Ca<=0, Na<=1.2, Type<=2) [RHS<=1]` | #7526, #7559 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7540 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=1]` | #7542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7582 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #7577, #7584 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7635 `K <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.1, Si<=1.2) [RHS<=0.9]` | #7596 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7671 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1, Si<=1) [RHS<=0.9]` | #7597 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7642 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #7598, #7694 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7599 `K <- (Ba<=0, ID<=12, Mg<=0.7, Si<=0.9) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7627, #7747, #7751 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7605, #7658, #7659, #7689, #7693, #7748, #7752 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7743 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #7602 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7686 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #7607, #7609 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7612, #7688, #7744 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7657 `K <- (Al<=1.2, Ca<=1, Mg<=1.2, Si<=0.5) [RHS<=0.9]` | #7613, #7712, #7727 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7614 `K <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=1.2) [RHS<=0.9]` | #7737, #7755 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7690 `K <- (Ca<=1, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7615, #7616, #7617 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7618 `K <- (Al<=0.5, Ca<=0, Si<=1.2) [RHS<=0.9]` | #7661, #7685, #7700, #7734, #7735 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7637 `K <- (Al<=1.2, Ba<=1, Ca<=1, Na<=1, Si<=1) [RHS<=0.9]` | #7624, #7636, #7736, #7756 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #7673 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #7628, #7698, #7699 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7630, #7668, #7696 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7652 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.1, Type<=4) [RHS<=0.9]` | #7634, #7653 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7717 `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]` | #7638, #7654, #7655, #7713, #7714, #7715 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7639 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #7679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7741 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7640 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7643 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=0.9]` | #7645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7646 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.9, Type<=4) [RHS<=0.9]` | #7648, #7680, #7682, #7702 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7647 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=0.9]` | #7681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7649 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=0.6, Type<=3) [RHS<=0.9]` | #7650, #7703, #7705 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7651 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #7725 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7656 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7663 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Type<=0) [RHS<=0.9]` | #7691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7670, #7729 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7697 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7672 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=1.2, Si<=1.2) [RHS<=0.9]` | #7726 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7675 `K <- (Ba<=0, Ca<=6, Mg<=0.1, Na<=0.8, Si<=0.7) [RHS<=0.9]` | #7711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7683 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.6) [RHS<=0.9]` | #7704 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7709 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=0.9]` | #7710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7745 `K <- (Ca<=1, Si<=0.5, Type<=0) [RHS<=0.9]` | #7718 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7722 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7732 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7749 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7758 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #7803, #7851 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7935 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #7760, #7761, #7762, #7787, #7800, #7829, #7888, #7893, #7957, #7958, #7969, #7971, #7972, #7996, #7997 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7782 `K <- (Al<=1.1, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.8]` | #7763, #7836, #7906, #7908, #7930, #7981, #8028, #8029, #8039, #8099 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #7982 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7764 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8103 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.8]` | #7765, #7872, #7980, #8078 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7869, #7870, #7871, #7874, #7890, #8004, #8026, #8027, #8033 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7769, #7786 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7790, #7830, #7889, #7900, #7931, #7998, #8074 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8066 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #7772, #7774, #7812, #7825, #7827, #7839, #7840, #7841, #7843, #7847, #7850, #7912, #7915, #7918, #7919, #7920, #7985, #8045, #8062, #8063, #8091, #8092, #8093, #8095, #8096, #8098, #8135 | condizione ridondante × 27 |
| RHS=K, soglia 0.8 | #7773 `K <- (Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7777, #7820, #7834, #7849, #7988, #8060, #8138 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7776, #7944 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7878 `K <- (Ca<=1, ID<=12, Si<=0.5) [RHS<=0.8]` | #7779, #8118 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7904 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7781, #7831, #7832, #7833, #8115, #8116 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #7867, #7936, #8041, #8082, #8086, #8087 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8100 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.2) [RHS<=0.8]` | #7785 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7791 `K <- (Al<=1.2, Ba<=2, Ca<=1, Na<=0.5, Type<=2) [RHS<=0.8]` | #7794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7821, #7823, #7848, #7883, #7991, #7995, #8061 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7880, #7894, #7934, #7966, #8000, #8003 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #8001, #8002 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7802 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.8]` | #8037, #8150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7973, #8090, #8146, #8147 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8024 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7807, #7810, #8025 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7811 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #7824, #7835, #7845, #7875, #8038, #8137 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7826, #7963 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7828 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.8]` | #7854, #7965, #7967, #7968, #7975, #8040 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #8119 `K <- (Ca<=1, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7837, #7865 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8158 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #7852, #8157 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7905 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7860 `K <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=4) [RHS<=0.8]` | #8035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7937 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.2) [RHS<=0.8]` | #7861, #7862, #7939 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7922, #7923, #8094, #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #7866, #7868, #7951 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7881, #7960, #7999, #8072 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7882 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=0.8]` | #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7885 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #7994, #8067 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7891 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #7970, #8005 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7892 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Type<=4) [RHS<=0.8]` | #7959, #7974, #8006 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7895 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #8007, #8009, #8014 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7896 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #8008, #8010 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7897 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #7899, #8068, #8071 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7898 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7993, #8069, #8070 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7909, #8081 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7913 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=1, Type<=0) [RHS<=0.8]` | #7914, #7986, #8046, #8051 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7925 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=1.1) [RHS<=0.8]` | #7952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8043 `K <- (Al<=0.4, Ca<=1, ID<=11, Type<=0) [RHS<=0.8]` | #7928, #8023, #8133 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7929 `K <- (Al<=0.5, Ca<=1, ID<=12, Na<=0.9) [RHS<=0.8]` | #8134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7946 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #8077 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7961 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #8083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7962 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.8]` | #7977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7978 `K <- (Ba<=0, Ca<=5, Mg<=0.4, Na<=0.8, Si<=1) [RHS<=0.8]` | #7984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7987 `K <- (Al<=0.9, Ba<=0, ID<=12, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #7989, #8044 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #8013 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #8011, #8073 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8016 `K <- (Al<=1.2, Ba<=0, Ca<=3, Mg<=0.3, Na<=1, Si<=1.2) [RHS<=0.8]` | #8017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #8079, #8110 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8107, #8108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8021 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #8022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8126 `K <- (Al<=0.1, Ba<=0, Ca<=2, ID<=12) [RHS<=0.8]` | #8048 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8049 `K <- (Al<=0.5, Ba<=0, Ca<=2, ID<=12, Na<=1) [RHS<=0.8]` | #8050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8055 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #8114 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #8131 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8080 `K <- (Ca<=1, Na<=0.5, Si<=1.2, Type<=4) [RHS<=0.8]` | #8109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #8102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8143 `K <- (Al<=1.2, Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #8104, #8105, #8106, #8144, #8145 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8136, #8139 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8160, #8161, #8162, #8263, #8294, #8389, #8406, #8439, #8703 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8169, #8702 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8574 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8166, #8442 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8405 `K <- (Al<=0.1, Na<=0.4, Si<=0.2, Type<=1) [RHS<=0.7]` | #8170, #8174, #8339, #8496, #8497, #8515, #8591, #8615 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8177, #8344, #8345, #8346, #8452, #8453, #8469, #8470, #8476, #8478, #8659, #8755 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8347, #8451, #8477, #8561 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8179, #8348, #8436 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8180 `K <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=1.2) [RHS<=0.7]` | #8370 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8393 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #8183, #8184, #8190, #8192, #8209, #8212, #8239, #8290, #8304, #8382, #8518, #8558, #8708 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8185 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8211, #8225, #8240, #8264, #8296, #8407, #8431, #8438, #8455, #8475, #8495, #8520, #8564, #8612, #8669, #8713, #8735 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8187, #8189, #8217, #8310, #8440, #8597 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8188, #8191, #8194, #8238, #8380, #8556, #8596, #8624, #8632 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8309 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.2) [RHS<=0.7]` | #8193, #8213, #8279, #8281, #8282, #8381, #8396, #8557, #8630 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8303, #8392, #8629 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8416, #8664, #8696 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8361, #8456, #8464, #8600, #8623 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8265 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8214, #8223, #8297, #8298, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8215, #8231, #8245, #8259, #8271, #8321, #8404, #8428, #8483, #8487, #8512, #8536, #8606, #8635, #8637, #8642, #8650, #8652, #8653, #8676, #8677, #8682, #8691, #8711, #8712, #8715, #8740, #8745, #8762, #8763, #8764 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.7 | #8221 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #8216, #8232, #8277, #8285, #8349, #8434, #8435, #8482, #8484, #8486, #8488, #8525, #8532, #8533, #8542, #8582, #8587, #8589, #8590, #8601, #8634, #8662, #8679, #8680, #8681, #8686, #8737, #8766 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8224, #8500, #8617 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8229, #8233, #8517, #8570, #8616 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8234, #8235, #8690 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8236, #8631 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8241 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=1.2, Type<=4) [RHS<=0.7]` | #8701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8242 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #8243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8646 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #8244, #8446 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8450 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.3) [RHS<=0.7]` | #8248, #8639, #8651 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8748 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8255, #8256, #8449, #8749 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8697, #8746 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8253, #8640, #8710 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8258 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.7]` | #8257, #8698 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8578 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8272 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.7]` | #8523, #8544 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8481 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #8273, #8485, #8524, #8531, #8541, #8546, #8551, #8552, #8553, #8554, #8673, #8769 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8408 `K <- (Al<=1.2, Ba<=0, ID<=1) [RHS<=0.7]` | #8291, #8383, #8585, #8599, #8625, #8626, #8636 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8292 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #8293, #8388, #8619 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8302, #8602, #8628, #8704 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8314 `K <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.6) [RHS<=0.7]` | #8368, #8374, #8644 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8315 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8324 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #8422, #8445, #8447, #8647 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8379, #8739 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8333 `K <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8409, #8410, #8426, #8427, #8429, #8430, #8674, #8675 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8694 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #8336, #8355, #8665, #8718 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8502 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=1.2) [RHS<=0.7]` | #8337, #8338, #8340, #8505 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8356, #8415, #8663 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8459 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #8360, #8362, #8658 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8369 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=1.2, Si<=0.5) [RHS<=0.7]` | #8372, #8547, #8633, #8765 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8444 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=0.7]` | #8371, #8423, #8425 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8373 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8375, #8376, #8540, #8548, #8670, #8672, #8685 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8377 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #8537, #8545, #8595, #8671 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8621 `K <- (Al<=1, Ca<=1, ID<=1) [RHS<=0.7]` | #8387, #8758 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8399 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Type<=0) [RHS<=0.7]` | #8463, #8466, #8562, #8604, #8618, #8657 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.7 | #8400 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=0.7]` | #8461, #8465, #8603, #8656 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8401 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.1, Type<=4) [RHS<=0.7]` | #8572, #8767 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8411, #8421, #8641, #8699, #8700 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8417 `K <- (Al<=1, Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8418, #8560 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8510 `K <- (Ca<=0, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8448 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8454 `K <- (Al<=0.8, ID<=6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8460 `K <- (Ba<=0, ID<=6, Mg<=0.7, Na<=1.1, Si<=0.8) [RHS<=0.7]` | #8563, #8567, #8667, #8668, #8733, #8734 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8468 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8526, #8607 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8514, #8584, #8614 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8539 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8598, #8768 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8550 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8543, #8573 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8689 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.7]` | #8555 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8586 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8720 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8809 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8770, #8877, #8879, #8881, #8978, #9102, #9104, #9121, #9179, #9180, #9265, #9338, #9415, #9422, #9423, #9436, #9539 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8771, #8952, #8982, #9105, #9106, #9275, #9317, #9318, #9319, #9320, #9321, #9322, #9323, #9324, #9336, #9529 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9460, #9705 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8773 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #9256, #9261, #9694, #9697 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9026, #9692 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872, #9487 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8864, #8865, #8880, #8906, #8911, #8912, #8915, #8923, #8937, #8960, #8961, #8964, #8970, #8976, #8977, #8980, #8981, #9033, #9039, #9043, #9103, #9136, #9173, #9184, #9186, #9195, #9267, #9276, #9277, #9280, #9282, #9287, #9290, #9339, #9405, #9406, #9413, #9417, #9418, #9419, #9420, #9421, #9426, #9443, #9448, #9488, #9489, #9490, #9491, #9492, #9496, #9497, #9498, #9499, #9501, #9502, #9513, #9558, #9567, #9569, #9571, #9572, #9573, #9574, #9598, #9618, #9623, #9655, #9656, #9662, #9663, #9670, #9671, #9672, #9676, #9677, #9682 | condizione ridondante × 66; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8920, #8969, #9035, #9037, #9081, #9087, #9128, #9187, #9189, #9262, #9334, #9395, #9504, #9657, #9659, #9669, #9696 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8781, #9660 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9041, #9046, #9175, #9430, #9673 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8784 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9509, #9661 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9113 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #8786, #8788, #9065, #9225, #9235, #9245 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8787, #8789, #8794, #8795, #8796, #8797, #8798, #8802, #8900, #8901, #8984, #9012, #9055, #9057, #9058, #9060, #9061, #9183, #9223, #9246, #9247, #9253, #9259, #9365, #9366, #9424, #9471, #9685 | condizione ridondante × 24; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8790, #8800, #8801, #8803, #8862, #8902, #8903, #9063, #9064, #9164, #9216, #9219, #9368 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8791, #8792, #8990, #9020, #9059, #9243, #9257, #9260 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056, #9088, #9364 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8799, #9369, #9518 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8804, #8805, #8927, #8928, #8933, #8935, #9544, #9545, #9546, #9547, #9548, #9639 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #9166 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #8808, #8838 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8812 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #9272, #9313 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8813 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8886, #9273 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #8814, #8815, #8817, #8819, #8820, #8821, #8824, #8826, #8835, #8866, #8938, #8939, #8940, #8994, #9019, #9137, #9138, #9233, #9435, #9559, #9563 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #9095, #9115, #9447, #9585 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #8825, #8827, #8828, #8829, #8830, #8831, #8834, #8836, #8857, #8858, #8859, #8860, #8955, #8956, #8957, #8973, #8992, #8998, #9000, #9117, #9118, #9202, #9204, #9205, #9206, #9211, #9212, #9215, #9296, #9371, #9372, #9373, #9374, #9375, #9376, #9377, #9379, #9382, #9383, #9384, #9398, #9399, #9400, #9437, #9438, #9465, #9466, #9467, #9468, #9469, #9482, #9483, #9484, #9515, #9516, #9523, #9524, #9525, #9527, #9600 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8832 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8833, #8883, #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9023 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #8845, #9577, #9605 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8846 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #8847, #8849, #9084 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9578 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8850, #9080, #9161, #9566 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9089 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #8853, #8854, #9085, #9252, #9263, #9700 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8987 `K <- (Al<=0.5, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #8856, #8989, #9091, #9220, #9221, #9228, #9250, #9255 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #8876, #9068, #9640 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8888 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #8926, #8931, #8932, #9193, #9196, #9556, #9630, #9638 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918, #9414 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8919 `K <- (Ca<=2, Mg<=1.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9038, #9074, #9177, #9503, #9650, #9666 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8921, #9281, #9664 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9147, #9176, #9328, #9506, #9551, #9554, #9555, #9645, #9646 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8971, #9145, #9146, #9170, #9283, #9331, #9550, #9557, #9642 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #8934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8930 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #8962, #8965, #9133, #9144, #9148, #9149, #9150, #9326, #9329, #9330, #9335, #9531, #9532, #9533, #9534, #9540, #9644, #9647, #9648, #9651, #9652, #9674 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9254, #9693, #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9110, #9200, #9433, #9522, #9621 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #9097, #9203, #9434, #9560 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #9707 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9002 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #9380, #9562 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9154 `K <- (Al<=0.5, Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #9009, #9010, #9011 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9016 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9017 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.1, Si<=1) [RHS<=0.6]` | #9302, #9439 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9441 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=0.6]` | #9018, #9303 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #9069 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9036, #9073, #9101, #9168, #9174, #9428, #9590, #9649, #9680 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9040 `K <- (Al<=0.6, Ca<=3, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9333, #9683 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9045 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9108, #9429, #9665 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9050, #9075, #9359, #9625, #9627 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9361, #9626 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9052 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9360, #9362 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066, #9067, #9071 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9070 `K <- (Al<=0.7, Mg<=0.2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #9072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9542, #9581 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9086, #9096, #9217, #9367, #9517 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9107, #9416, #9510, #9538 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9114 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #9699 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9119 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.1, Type<=0) [RHS<=0.6]` | #9120, #9122, #9481, #9485 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9124 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=1.1, Type<=4) [RHS<=0.6]` | #9393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9129 `K <- (Al<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #9251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9140, #9141, #9142, #9172, #9178, #9325, #9528, #9643 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9143, #9169, #9327, #9332, #9505, #9530, #9549, #9553, #9641 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9629 `K <- (Al<=1, Ca<=1, ID<=8, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #9152, #9285, #9286, #9355 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #9155, #9162, #9163, #9356, #9357, #9358 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9156, #9157, #9561, #9580 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9158, #9159, #9160 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9637 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9207 `K <- (Ba<=0, ID<=4, Mg<=0.4, Na<=0.9, Si<=1.2) [RHS<=0.6]` | #9222, #9458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9209 `K <- (Ba<=0, ID<=5, Mg<=0.4, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #9210, #9381, #9520 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9266 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9299, #9340, #9444 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #9305, #9307, #9316, #9394 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9301 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9309 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9310 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9370 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9687 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #9389, #9454 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9391 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #9473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9453 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #9411, #9593 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9478 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #9601, #9607 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #9552 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9617 `K <- (Ba<=1, Mg<=0.5, Si<=0, Type<=3) [RHS<=0.6]` | #9619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9632 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9635 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=0.6]` | #9633, #9634 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9678 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9757, #9969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9943 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9717, #9770, #9802, #9803, #9820, #9889, #9944, #9964 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #9711 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #9712, #9718, #9793, #9815, #9838, #9909, #9963 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9858 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9719, #9721, #9843, #9924, #9935, #9959, #9960 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9761 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #9720, #9737, #9833, #9847, #9855, #9859, #9932, #9952, #9961 | condizione ridondante × 9 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9834, #9840, #9844, #9905, #9912, #9913, #9925, #9936, #9955, #9962 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9724, #9782, #9886 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9733 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9751, #9758, #9801, #9808, #9832, #9848, #9849, #9927, #9954 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9734 `K <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9738, #9754, #9755, #9856 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9763 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #9777, #9879 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9780 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9920, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9878 `K <- (Al<=0.1, Ba<=0, ID<=1) [RHS<=0.5]` | #9786, #9800 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9818 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #9842, #9956 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #9976 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #9985, #9986, #9987, #9990, #10034, #10066, #10079, #10100, #10116, #10142 | condizione ridondante × 10 |
| RHS=K, soglia 0.4 | #9979 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #10002, #10037, #10057, #10070, #10130, #10131, #10133, #10147, #10175 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #9981 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #10085, #10088, #10118 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10164 `K <- (Al<=0.1, Ba<=0, ID<=1, Si<=0.7, Type<=0) [RHS<=0.4]` | #10035 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10059 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #10069, #10094, #10120, #10165, #10167, #10168, #10171 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10201, #10215, #10241 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10183 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #10311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10189 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #10226 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10190, #10193, #10209, #10210, #10211, #10251, #10298, #10299, #10300, #10306, #10310, #10318, #10319 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10192 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10222, #10314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10329 `K <- (Al<=0.8, ID<=1, Na<=0) [RHS<=0.2]` | #10330, #10345, #10349, #10350, #10360, #10362, #10363, #10382, #10389, #10393, #10395, #10401, #10404, #10418, #10430, #10435, #10444, #10457, #10463, #10472, #10477, #10480, #10488, #10519, #10526, #10527, #10540, #10554, #10568 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10336 `K <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #10338, #10383, #10516, #10532 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10339, #10340, #10379, #10384, #10517, #10518, #10525, #10537, #10550 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10344 `K <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #10346, #10381, #10398, #10405, #10408 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10403 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #10361 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10394, #10434 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10510 `K <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.2]` | #10534 | condizione ridondante × 1 |
| RHS=K, soglia 0.1 | #10595 `K <- (Ca<=1, ID<=4, Mg<=0, Na<=0) [RHS<=0.1]` | #10575, #10596, #10597, #10612, #10624, #10628, #10629, #10664, #10669, #10679, #10685, #10687 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #10594 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10627, #10684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #10686 `K <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #10692 `K <- (Al<=0.8, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #10723, #10727 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #10742 `K <- (Al<=0.2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0]` | #10703 | condizione ridondante × 1 |
| RHS=K, soglia 0 | #10716 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #10740, #10741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #10752 `Ca <- (Type<=12) [RHS<=11]` | #10748, #10749, #10750, #10751 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #10755 `Ca <- (Si<=1.2) [RHS<=10]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10771 `Ca <- (Al<=0.4) [RHS<=8]` | #10792 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10773 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10774, #10787 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10776 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10778 `Ca <- (K<=1.2, Na<=1.2) [RHS<=8]` | #10788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10782 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10785 `Ca <- (Al<=1.2, Ba<=0, Na<=1.2) [RHS<=8]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10830 `Ca <- (Al<=0.9, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10795, #10796, #10800, #10824, #10844, #10852, #10863 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10798 `Ca <- (Mg<=1.2, Na<=0.6) [RHS<=7]` | #10828, #10829, #10864 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10825, #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10801, #10820, #10822 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10803, #10806, #10842 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10804, #10823, #10845 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10837 `Ca <- (ID<=12, K<=0.4, Na<=0.8) [RHS<=7]` | #10840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10855 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #10861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11004 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #10867, #10956 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975, #11006 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910, #10962 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10906, #10968, #10991 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10873 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #10959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10874 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #10875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10986 `Ca <- (Al<=1.2, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10883, #10884, #10887, #10889, #10935, #10936, #10943, #10964 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10960 `Ca <- (Al<=0.5, K<=1.2, Na<=0) [RHS<=6]` | #10885, #10903 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10888, #10890, #10973 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10891, #10952, #10953 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10892 `Ca <- (Al<=0.8, K<=0.5, Na<=1.2, Si<=1.2) [RHS<=6]` | #10966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10899 `Ca <- (ID<=4, Na<=1.2) [RHS<=6]` | #10909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10900, #10923, #10940, #10984, #11000 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #10921 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #10901, #10933, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10908 `Ca <- (ID<=3, K<=0.5) [RHS<=6]` | #10988 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10915 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=6]` | #10963, #10976 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10916, #10934, #10938, #10941, #10950, #10981 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10920 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #10946 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10965 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10944 `Ca <- (Al<=1.2, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #10945, #10980 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10947 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.2) [RHS<=6]` | #10948, #10979 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951, #10954, #10955 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10997 `Ca <- (Al<=0.4, K<=0.4, Si<=1.1, Type<=4) [RHS<=6]` | #10969, #10970, #10998 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11087 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #11011, #11155 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11012, #11260 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11013 `Ca <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=5]` | #11158, #11283 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11014, #11086 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11017 `Ca <- (Al<=0.5, ID<=12, Na<=0) [RHS<=5]` | #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11021, #11028, #11029, #11056, #11130, #11195 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11042, #11043, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11025 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11027 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11177 `Ca <- (Al<=0.1, Mg<=1.2, Type<=4) [RHS<=5]` | #11032, #11239 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11175 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #11033, #11034, #11285, #11286, #11287 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11036, #11045, #11051, #11052, #11094, #11095, #11144, #11145, #11147, #11152, #11171, #11178, #11222, #11240, #11267 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11040, #11054, #11079, #11104 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11046 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #11143, #11151, #11179, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11211 `Ca <- (Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=5]` | #11047, #11067, #11069, #11224 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11048, #11275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11050, #11137 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183, #11193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11057 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #11181, #11191 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11058 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #11065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11059, #11068, #11073, #11074, #11230 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180, #11190 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11182, #11192 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11077 `Ca <- (Al<=0.5, K<=0.3, Na<=0.9, Si<=1.2) [RHS<=5]` | #11063, #11071, #11072 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186, #11197 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11066 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #11187, #11198 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11070 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11236 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #11075 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11242 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #11078, #11097, #11203 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11081 `Ca <- (K<=0.5, Na<=1.2, Si<=0, Type<=0) [RHS<=5]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11122 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11274 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11091 `Ca <- (Al<=0.5, K<=0.1, Na<=1.1, Type<=0) [RHS<=5]` | #11092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11093 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11100 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #11204 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139, #11255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11259 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11268, #11284 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11120, #11271 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11165, #11253, #11273, #11276 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11188, #11189 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11225 `Ca <- (K<=1.2, Na<=0.1, Si<=0.7) [RHS<=5]` | #11132, #11291 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11133 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #11184 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11134, #11292 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11138 `Ca <- (ID<=10, K<=1.2, Mg<=0.7) [RHS<=5]` | #11136, #11140, #11168, #11217, #11218, #11265, #11270 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11219 `Ca <- (Mg<=1.2, Na<=0.9, Si<=1.2, Type<=2) [RHS<=5]` | #11146, #11150, #11202, #11220, #11223, #11263, #11266 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #11164 `Ca <- (K<=1.1, Mg<=0.9, Type<=0) [RHS<=5]` | #11162, #11163, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11199, #11200 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11212 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=5]` | #11221 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11227 `Ca <- (K<=1.2, Na<=0.8, Si<=0.1) [RHS<=5]` | #11289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11233 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #11235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11246, #11247, #11248 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11249 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11256 `Ca <- (Al<=0, ID<=12) [RHS<=5]` | #11269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | #11293, #11308, #11310, #11324, #11352, #11380, #11383, #11386, #11413, #11444, #11446, #11447, #11474, #11482, #11484, #11510, #11512, #11514, #11544, #11594, #11595, #11597 | condizione ridondante × 13; sbilanciata × 9 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11307 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0) [RHS<=4]` | #11296, #11321, #11363, #11518 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11298 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #11407, #11523 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11409, #11506, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11301 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #11489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11520 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11410, #11605 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11303 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #11454, #11491, #11516 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586, #11589 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11338, #11381, #11451, #11469, #11485, #11528, #11552, #11596 | condizione ridondante × 9 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11330, #11337, #11379, #11382, #11450, #11555 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11411 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #11317, #11339, #11445, #11508, #11517, #11529, #11553, #11554 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11334 `Ca <- (Al<=1, Ba<=0, Mg<=0.7, Si<=1.2) [RHS<=4]` | #11323, #11332, #11385, #11414 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11326 `Ca <- (Al<=1, Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #11400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11336 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #11328 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11593 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11329, #11590 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11331 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #11333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11335 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #11384, #11387 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11499 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.2, Type<=1) [RHS<=4]` | #11346, #11369, #11416 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11367 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=3) [RHS<=4]` | #11350, #11599 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11426, #11427, #11428, #11429 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11354 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #11359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11362 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11376 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #11364, #11365, #11464, #11575 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11502 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #11366, #11415, #11423 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11477, #11551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11371 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11372 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #11388, #11412 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11434 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | #11373, #11433, #11435, #11443, #11481, #11492, #11496 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11408 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #11375, #11486 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11509, #11602 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11448 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=4]` | #11399, #11584 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11588 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=4]` | #11401 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11449 `Ca <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=4]` | #11402, #11468, #11473, #11557 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11405 `Ca <- (Al<=0, ID<=10, Si<=1.2) [RHS<=4]` | #11538 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11430 `Ca <- (Al<=0.4, K<=0.3, Na<=1.1, Si<=0.6, Type<=0) [RHS<=4]` | #11431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11436 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=4]` | #11532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11558, #11560, #11567 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455, #11600 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11475, #11476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11465 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #11535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11493, #11550, #11556, #11565, #11566 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11530 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #11591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11531 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #11545, #11583, #11585 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11536 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.2) [RHS<=4]` | #11578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11537 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #11541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11561 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11549 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11608 `Ca <- (Na<=1, Si<=0, Type<=0) [RHS<=4]` | #11573 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11610 `Ca <- (Al<=0, ID<=12, Na<=0.3) [RHS<=3]` | #11611, #11639, #11668, #11673, #11926, #11994, #12302, #12314, #12477 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11612 `Ca <- (Al<=0, ID<=10, Na<=0.9) [RHS<=3]` | #11628, #11664, #11674, #11796, #11799, #12013, #12160, #12212 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11613, #11840, #11909, #12107, #12246, #12256, #12340 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11681, #11905, #11967, #11982, #12199, #12352, #12359, #12382, #12433, #12487 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #11616 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=3]` | #11622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12074 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #11618, #11676, #12073 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11619, #11624, #11908, #12253 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11620 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12207 `Ca <- (K<=1.2, Mg<=1.2, Na<=0) [RHS<=3]` | #11621, #12134 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12307 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #11623, #11729 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12276 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11625, #11989, #12018, #12227 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11626 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629, #12161, #12408 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12115, #12168, #12238 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11635, #11686, #11845, #11881, #12387, #12392, #12393 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11758, #11761, #11916, #11923, #11944, #11955, #12027, #12126, #12381 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12176 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=1) [RHS<=3]` | #11641, #12496, #12497 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11646 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #12228 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12180 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #11647, #11649 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12185 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #11648 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12470 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #11650 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651, #12184 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11653 `Ca <- (ID<=12, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #11712, #12008, #12309 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11655 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #11802, #12006 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11656 `Ca <- (ID<=12, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #12317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11657 `Ca <- (ID<=12, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #12324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12070 `Ca <- (ID<=3, K<=1.2, Si<=0.3) [RHS<=3]` | #11658, #11954, #12323 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12128 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #11663, #11667, #11728, #11753 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #11718, #11743, #11744 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11671, #11786, #11792, #11793, #11964, #12049, #12054, #12055, #12057, #12058, #12235, #12237, #12304, #12479 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #11670 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Si<=0.9) [RHS<=3]` | #12480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11937 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=3]` | #11675, #11936, #12488 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11949 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=3]` | #11680, #12075, #12080, #12455 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #11682, #12116 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12473 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764, #11860, #11861 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11688, #11763, #11772, #11777, #11847, #11849, #11850, #11852, #11854, #11855, #11879, #12033, #12194, #12267, #12268, #12330, #12337, #12338, #12339, #12427 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11834 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11692 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.2, Si<=1.2, Type<=1) [RHS<=3]` | #11691, #11890, #11892 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12284 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #11693, #11771, #11813, #11835, #11848, #11856, #11865, #12272, #12273, #12290, #12331 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12190, #12432 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11876 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #11695, #11696, #11766, #11810, #11812, #11818, #11822, #11823, #11826, #11827, #11836, #11841, #11851, #11872, #11886, #11887, #12153, #12154, #12195, #12327, #12328, #12329 | condizione ridondante × 22 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11698, #11830, #11867 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12021 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=3]` | #11699, #11705, #11773 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11941 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=3]` | #11700, #11702 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11885 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=3]` | #11701, #11704, #11871, #11943, #11945, #12291 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11706, #11829, #11862, #11863, #12342 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11707 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=3]` | #12005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11708, #11709, #11874, #12313 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12423 `Ca <- (Al<=0.6, ID<=9, K<=1.2, Si<=0.3) [RHS<=3]` | #11710, #11803, #12003, #12421 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11711, #12004, #12312 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12321 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #11713, #11875, #12165 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #11746, #12171 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11717 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12135 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #11722, #11755 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12142 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #11723, #11737 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11725 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11726, #11727, #11742 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #11732, #12216, #12280, #12491 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12147 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #12137 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11745 `Ca <- (Al<=0.2, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12148 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12146 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11917, #11932 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11756 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #12389, #12452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11948, #12039, #12385 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11767 `Ca <- (Ba<=1, K<=1.2, Mg<=0, Na<=1.2, Si<=1.1) [RHS<=3]` | #12086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12279 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #11768, #11778, #11911, #11915, #12258 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12431 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #11769, #11770, #11853, #12091, #12095 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11774, #11832, #11868, #12345, #12349 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11775 `Ca <- (Ba<=0, K<=1.2, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=3]` | #12100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #12025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12127 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12063 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #11780, #12052, #12229 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11783 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12056 `Ca <- (ID<=2, K<=1.2, Mg<=1, Na<=1.2) [RHS<=3]` | #11784, #12109, #12236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #11787, #12111 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790, #12404 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11927 `Ca <- (Al<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=3]` | #11795 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11797 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #12405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11800 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #12415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11801 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #12416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11805 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #12424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11807 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #12042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12355 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #11809, #11901, #12093, #12197, #12384, #12439 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11935 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11811, #11946 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11814 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=1, Si<=1.1) [RHS<=3]` | #11821, #12193, #12332, #12437 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11815, #11894, #11966, #11968, #12242, #12335, #12434 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11816, #11897, #12245, #12336, #12373, #12436 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12271 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | #11817, #11866, #11878, #12219, #12225, #12243, #12251, #12252, #12295, #12485 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12466 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=3]` | #11819, #11844, #11977, #12364, #12365 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12285 `Ca <- (K<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=3]` | #11820, #11843, #11864, #12094, #12192, #12344, #12484, #12492, #12493 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #11824 `Ca <- (Al<=0.4, K<=1.2, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #12201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #11842, #12283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11877 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #11828, #12043, #12196, #12200, #12341, #12430 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11831 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #11869, #12494 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #11858, #11870, #12017, #12099, #12346 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12105 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11839 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #12106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11846, #11988, #12101, #12294, #12354, #12394, #12460, #12461 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11859, #12045, #12343, #12348 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12007 `Ca <- (Al<=0.6, ID<=12, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11873, #12002 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11880 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #12486 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11884 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #12490 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12351 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #11888, #12189, #12239, #12240, #12353, #12379, #12482 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12249 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11893, #11910, #11912, #12257, #12261 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12254 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #11895, #11896, #12333, #12334 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12263 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.9, Na<=1.2, Type<=1) [RHS<=3]` | #11898, #11899, #11903, #12255 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12090, #12438 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11992 `Ca <- (Al<=0.3, K<=1, Mg<=0.6, Na<=1) [RHS<=3]` | #11902, #11906, #11978, #12247, #12262, #12440 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11904 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=3]` | #12445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11907 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1, Type<=3) [RHS<=3]` | #12446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #11913, #12218, #12260, #12435 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12217 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #11914, #11984, #12022, #12096, #12102, #12222, #12248 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12450 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #11919, #12173 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11920 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #11942, #11956, #12129, #12383, #12386, #12395, #12400, #12451, #12462, #12463 | a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 3 | #11928 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #11921, #12140 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12175 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11929 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11931 `Ca <- (Al<=0, Na<=1, Si<=1, Type<=0) [RHS<=3]` | #11934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #12489 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #12077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11947 `Ca <- (Al<=0.9, K<=1.2, Mg<=0.2, Si<=0.1) [RHS<=3]` | #12269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #12062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11973, #12441, #12442 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11979 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #12221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11980 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=0.6) [RHS<=3]` | #12241 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11985 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.2, Na<=0.6) [RHS<=3]` | #12226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #12092, #12264, #12448 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11997 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #11999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12012 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #12009, #12322 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12024 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #12015, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12016 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #12078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #12087 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #12026, #12360, #12399, #12459 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #12396 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12044 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Si<=0.7, Type<=2) [RHS<=3]` | #12495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #12300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12060 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #12061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12064 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #12214, #12325 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12419, #12422 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #12418 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #12316 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079, #12082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12277 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #12083, #12085, #12215 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12088 `Ca <- (Al<=0.4, Ba<=2, Mg<=0, Na<=1, Si<=1.1) [RHS<=3]` | #12084, #12089 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12281 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #12097, #12103 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12361 `Ca <- (Al<=1.1, Mg<=1.2, Na<=0, Type<=4) [RHS<=3]` | #12098, #12362, #12366, #12457 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12114 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.2, Na<=1.1) [RHS<=3]` | #12112, #12167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12151 `Ca <- (Al<=1, Ba<=1, K<=0.4, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #12156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | #12152, #12155 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12308 `Ca <- (ID<=12, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #12157, #12163, #12320 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12159 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #12311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12164 `Ca <- (Al<=0.9, ID<=3, K<=0.2, Na<=1.2) [RHS<=3]` | #12166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12428 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #12198, #12204 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12202 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.2, Si<=1, Type<=3) [RHS<=3]` | #12447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12380 `Ca <- (Al<=0.5, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #12203, #12388 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #12410 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #12250 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12244 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=3]` | #12372 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391, #12397 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12378 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #12464 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12413 `Ca <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.6) [RHS<=3]` | #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12449 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=3]` | #12458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12501 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #12502, #12509, #12512, #12513, #12579, #12580, #12594, #12596, #12643, #12847, #12852, #13262, #13351, #13567, #13602, #13607, #13610, #13929, #14015, #14016, #14021, #14023, #14024, #14056 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12504 `Ca <- (Al<=0.1, ID<=2, Na<=1.2) [RHS<=2]` | #13725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13639 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #13102 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12506, #12510, #12642, #14017 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #12630, #12834, #13649 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13972 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #12508, #12840, #13973 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13970 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #12511 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12793 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #12515, #12792 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12516, #13681 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12818, #12831, #13296, #13888, #13983, #14065 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12519 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=1.2, Si<=1.2) [RHS<=2]` | #12590, #12591, #12592, #12593, #12824 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #13431, #13560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #13303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12835, #13304, #13942, #13982, #14062, #14063 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12529 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #12528, #13389 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12532, #13518 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13416 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #12533, #13317, #13764, #13898, #13905 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #12726, #12898, #13213, #13277, #13379, #13638 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #13201, #13925, #14003 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12536 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13211, #14004 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13421 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #12538, #12567, #12627, #12777, #13261, #13520, #13880, #13962 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #13643, #13946, #13978 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12542, #13910 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12547 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #13981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13682 `Ca <- (Al<=1.2, ID<=12, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #12553, #12555, #13691, #13692, #13741, #13747 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13436 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #12554, #13437, #13448, #13687, #13744 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12556, #12814, #13301, #13536, #13625, #13684, #13739, #13815 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13699 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12557, #13807 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12558 `Ca <- (ID<=12, K<=0.4, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=2]` | #13694, #13750 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13445 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #12560 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #12561, #13688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #13713 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12563 `Ca <- (ID<=12, K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12564 `Ca <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #13701, #13703, #13704, #13753 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13546 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12565, #12566, #13555 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13224 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #12568, #12569, #12613, #12615, #12623, #12692, #12750, #12763, #12868, #12950, #12951, #13227, #13231, #13233, #13266, #13268, #13578, #13596, #13805, #13806, #14014 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #12760 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #12570, #12863 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12571, #12829 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12780 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.6, Type<=2) [RHS<=2]` | #12572, #12611 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12574 `Ca <- (Ba<=1, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #13236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13254 `Ca <- (Fe<=0, ID<=9, K<=1.2, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14054 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #12578 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12582 `Ca <- (Ba<=1, ID<=1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13364, #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #13561, #13619 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13930 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #12584, #13562 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12825 `Ca <- (Al<=1.2, ID<=12, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #12585, #12587, #12589, #12827, #12828, #13889 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13281 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.2, Si<=1.2) [RHS<=2]` | #12586, #12826, #13280, #13288 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12588 `Ca <- (ID<=12, K<=0.3, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12823, #13890, #13891 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12595 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #12745, #12904, #13320, #13737 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #12597, #12641, #12769, #12796, #13265, #13311, #13524, #13608, #14019, #14022 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12599 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #12600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12601, #12766, #12767, #12782, #13306, #13566, #13623 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13420 `Ca <- (Al<=0, Mg<=1.2, Na<=0.1) [RHS<=2]` | #12602, #12817 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12603 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #13375, #13797, #14034, #14035, #14041 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12604 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #13284 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12608 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #12822, #13642, #13976 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12610 `Ca <- (ID<=10, K<=1.2, Mg<=0, Si<=0.2) [RHS<=2]` | #12844 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12612 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12867, #13591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13247 `Ca <- (Al<=0, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12614, #12617, #12621, #12622, #12917, #12957, #13250, #13517, #13528, #13666, #13933, #14040, #14090 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #14070 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13957 `Ca <- (Ba<=0, K<=0.4, Mg<=0, Si<=0.1) [RHS<=2]` | #12625, #13423, #13424 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13605 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.1) [RHS<=2]` | #12628, #12629, #12638, #12646, #12841, #13108, #13110, #13686, #13690 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12633 `Ca <- (Al<=0.7, ID<=9, K<=1.2, Na<=0.5, Si<=0.2) [RHS<=2]` | #12631, #13342 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12632, #13339, #13875 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12634 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13103 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #12635, #12637, #13260 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12636 `Ca <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #12645, #14020 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12644 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #13657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12648 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #12650, #13107 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13615 `Ca <- (Al<=0.4, ID<=8, K<=0, Na<=1.2) [RHS<=2]` | #12652, #13109 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13051 `Ca <- (Al<=0.6, Ba<=1, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12656 `Ca <- (Al<=1.1, Ba<=1, K<=0.2, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=2) [RHS<=2]` | #12664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13034 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12657, #12658 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13825 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.2, Si<=0.5, Type<=4) [RHS<=2]` | #12659 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12677 `Ca <- (Ba<=1, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12660, #13823, #13824, #13826, #13827, #13828, #13829, #13830 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #13062 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #12661, #12662, #12663, #12665, #12675 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13043 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12666, #12674, #13819 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13845 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12668, #12670, #12671, #13136, #13141, #13848 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12869 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12669, #12893, #12894, #12918, #13022, #13138, #13139, #13140, #13837 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12672, #13046, #13049 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12676 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12954, #13077 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12678 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13849, #13855, #13862, #13867 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12679 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #12724, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12680 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #12712, #12887, #13679, #14074 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13196 `Ca <- (K<=1.2, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12693, #12971, #12972, #13932, #13987, #14082 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13630 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #12682, #13205, #13207, #13831, #13916, #13996 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12716, #12717, #13019, #13020, #13833 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12684 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #13834 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12700 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #12685, #12989 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #12856, #13479 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12688 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #12718, #12874 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #12689, #13221 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12690, #13219, #13392 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12691, #12751, #12942, #13394, #13859, #13860 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13931, #13985 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #12695, #12710, #12746, #12930, #13206, #13401, #13418, #13903, #13904, #14038, #14043 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13487, #13507 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12703 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #12708, #12725, #12755, #13402 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13491 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.3, Si<=1) [RHS<=2]` | #12705, #12734, #12735, #12753, #12757, #13035, #13036, #13492, #13493 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12706 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.2, Si<=1.2, Type<=3) [RHS<=2]` | #12754, #13858 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12977 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.2, Si<=1.2, Type<=0) [RHS<=2]` | #12707, #12978 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13054, #13064, #13913, #13991 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12715 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.2) [RHS<=2]` | #13018, #13398 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12926 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12719, #12723, #12877, #12921, #12933, #13169, #13395, #13475 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #12720, #13137, #13164, #13166, #13846, #13852 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14047 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #12995, #14039 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12727, #13006, #13212, #13222, #13325, #13326, #13397, #13637, #13785, #13792, #13900, #13907 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #12728 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #12747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #13377, #13484 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12730 `Ca <- (Ba<=0, K<=1.2, Mg<=0, Na<=1.2, Si<=0.9) [RHS<=2]` | #13513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12732 `Ca <- (Ba<=0, K<=0.5, Mg<=1.2, Na<=1, Si<=0.6) [RHS<=2]` | #12731, #12733, #13031 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12736 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #12908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12743, #12749, #13050, #13055, #13056, #13456, #13488, #13490, #13495, #13500, #13501, #13503, #13504, #13508, #13817, #13853, #13856, #13857 | sbilanciata × 11; condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #13499, #13502 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12994 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=1.1, Type<=3) [RHS<=2]` | #12752, #12992, #12993, #13391 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12758 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #13620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12864 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #12761, #12866, #14071, #14077 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13388 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Si<=1.2) [RHS<=2]` | #12762, #13004, #13511, #14046 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13242 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.2, Si<=0) [RHS<=2]` | #12764, #12768, #12891, #12929, #12931, #12932, #12963, #12967, #12968, #12969, #13005, #13079, #13143, #13180, #13181, #13385, #13427, #13506, #13579, #13661, #13667, #13668, #13669, #13670, #13671, #13672, #13795, #13936, #13940, #13956, #13986, #14042, #14066, #14088, #14089 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13569 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #12772, #13570 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12773 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0.6, Type<=0) [RHS<=2]` | #12778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13571 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #12775 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12779 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #12781, #12784 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13315 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12783 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13572 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #12785 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #13086, #13094, #13770, #13781, #14080 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13587 `Ca <- (K<=0, Na<=1.2, Si<=0.5, Type<=0) [RHS<=2]` | #12789, #12865, #14079 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #12791, #13439, #13603 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #13429, #13535, #13683, #13738 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13685 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #13696, #13945 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #12801, #13700, #13710, #13808, #13811 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13702, #13706, #13812 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13707, #13809 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #13708, #13810 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12807 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #13709 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13715, #13716, #13814 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13872 `Ca <- (ID<=6, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #12819 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12854 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #12820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13641 `Ca <- (ID<=1, K<=0.3, Si<=1.1, Type<=0) [RHS<=2]` | #12821, #12848, #12849, #12850, #13282, #13294, #13430, #13955, #13980, #14092, #14093, #14094 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12830 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12832, #14095 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12836 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12837 `Ca <- (Al<=0.8, ID<=9, K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #14064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12838 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12839, #13287, #13950 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13971 `Ca <- (Al<=0.8, ID<=12, K<=0, Si<=0.3) [RHS<=2]` | #12842, #12843 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12845, #13949 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13967 `Ca <- (Al<=0.1, ID<=12, K<=0, Si<=1.2) [RHS<=2]` | #12846 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12851 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #13361, #13960 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12857, #13452 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13007, #13009 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008, #13027, #13844 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12861, #13786 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13329 `Ca <- (Al<=1.1, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12862, #13316 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12916 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.1, Si<=0.3) [RHS<=2]` | #12870, #12872, #12915, #13023, #13129, #13131, #13186 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12873, #13142, #13144, #13496, #13665 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13457 `Ca <- (Al<=1.2, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #12878, #12888, #12889, #13135, #13476 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #13478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12881 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=2]` | #13477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #12882, #12937, #13480, #13482 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12883 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13147 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13481, #13847 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12885 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #12886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12890, #13760, #13761 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #12892, #13014, #13015, #13188 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12896, #13016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12897 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #13012, #13146, #14067 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12899 `Ca <- (Al<=1.2, K<=1, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13134, #13393, #13843 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12902 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #12900, #12903, #13121, #13157 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12901 `Ca <- (Al<=0.3, K<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=2]` | #13030 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12906 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.3, Si<=1.2) [RHS<=2]` | #12905, #12907, #13189, #13863 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12909 `Ca <- (Al<=0.9, K<=0.4, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=2]` | #13013, #13124 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12910 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #12935, #13125, #13126, #13128, #13133, #13159 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12984 `Ca <- (Al<=0.1, Mg<=0.7, Na<=0.6, Si<=1.2, Type<=3) [RHS<=2]` | #12911, #12960, #13156, #13822 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12912 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12913, #13127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #13044, #13167 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13522 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12923 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=2]` | #12940, #12941, #12943, #13057, #13170, #13176, #13187 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #14072 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #12924, #12925, #13042, #13182, #13183, #13184, #13185, #13663, #13835, #13838 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12936, #14091 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12938 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #13120, #13865 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12946, #14031 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13893 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12953 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12955 `Ca <- (Al<=0.5, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #12959, #13119 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12956, #12983 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13934 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=2]` | #12958, #12966, #13029, #13248 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13381 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.1, Si<=0.6) [RHS<=2]` | #12961 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13902 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #12964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13937 `Ca <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13426, #13939, #13988, #14086 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13076 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12975, #12991, #13073, #13075, #13098, #13114, #13116, #13117, #13118, #13152, #13191, #13192, #13390, #13400 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12979 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12987 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12988 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12990 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #13097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13372 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080, #13794, #13798, #14027 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13990 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #13010, #13011, #13592, #13599, #13912, #14001 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13017 `Ca <- (Al<=1.1, Ba<=0, K<=0.3, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=2]` | #13059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13048 `Ca <- (Al<=0.2, Ba<=1, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #13024, #13840, #13866 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #13028, #13058, #13404, #13462, #13510, #13820, #13839, #13861 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13033 `Ca <- (Al<=0.8, Ba<=1, K<=0.5, Mg<=0.9, Na<=1.2, Si<=0.4) [RHS<=2]` | #13122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13053 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=2]` | #13037, #13052 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13040 `Ca <- (Al<=0.6, Ba<=1, K<=1, Mg<=1.2, Na<=0.9, Si<=0.4) [RHS<=2]` | #13173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13204 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.6, Type<=2) [RHS<=2]` | #13047, #13454 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13854 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Na<=1.2, Si<=0.6, Type<=4) [RHS<=2]` | #13060, #13168 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14009 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #13063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13065 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #13071, #13255, #13256, #13406, #14051 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253, #13874, #13959 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13069, #13533 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13074 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #13115 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13081 `Ca <- (K<=0.5, Mg<=1.2, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #13082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13084 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #13087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13088 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #13085, #13154, #13160, #13161, #13162 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13089 `Ca <- (K<=0.4, Mg<=1.2, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #13092, #13093, #13163, #13178, #13179 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #13099, #13790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13882 `Ca <- (ID<=12, K<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #13100 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13340 `Ca <- (Al<=0.7, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13101, #13344, #13348 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13577 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #13106, #13347 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13174 `Ca <- (Al<=1.1, K<=1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #13123, #13171, #13172, #13175 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13132 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #13148, #13214, #13783 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13151 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #13149, #13158, #13177 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #13425, #14076, #14081, #14083 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13727 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #13197 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #13202, #13927, #13997, #14002 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13464 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=0.3, Si<=1.2) [RHS<=2]` | #13203, #13465, #13466 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13208, #13920 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13216 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #13471, #14011 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13217, #13459, #13901, #14012, #14032 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13218 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13220, #13771, #13921 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13225 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #13226, #13539, #13582, #13622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #13371, #13422, #13505, #13527, #13594 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13234 `Ca <- (Al<=0, Na<=0.1, Si<=0.4, Type<=1) [RHS<=2]` | #13894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13243 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #13244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14018 `Ca <- (Al<=0.1, ID<=12, K<=0.2, Na<=0.3, Type<=1) [RHS<=2]` | #13264 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #14013 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13999 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13278 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=0.8, Si<=1.2) [RHS<=2]` | #13290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13432 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #13279 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13289, #13438 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13295 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #13740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #13298, #13300 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13557 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.6, Na<=0.3) [RHS<=2]` | #13299, #13545, #13749 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #14078 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13646 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #13313 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #13926, #14008 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13757, #13758, #13762 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13759 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #13629, #13767, #14006 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13768, #13992, #13993 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13330 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13334 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13772 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13341 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #13343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13355, #13356, #13721 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13363 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13887, #14057 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #14060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13726 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #13367, #13974, #13979 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #13531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #13463, #13473, #13512, #13521 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13509 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13399, #13403, #13514 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13653 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #13410, #13652 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13428 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13442, #13444 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13446 `Ca <- (ID<=7, K<=0.4, Mg<=1.2, Na<=1) [RHS<=2]` | #13698 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13892 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #13451 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13453 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13468, #14087 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13470 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #13483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14026 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #13472 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13486 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #13851 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14028 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13498 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13519 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13832 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13537 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13540 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13543, #13742 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13547 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #13552, #13556 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13549 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=2]` | #13550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13551 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13564 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #13574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13662 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #13588 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13590 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #13597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13593 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #13598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13601, #13673, #13680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #13873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13918, #13995, #14007 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13917, #13919, #13922 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13633 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=2]` | #13765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13635 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #13756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13648 `Ca <- (Ba<=1, ID<=12, K<=0, Na<=0.6, Si<=1) [RHS<=2]` | #13743, #13754, #13909 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13650 `Ca <- (Ba<=0, ID<=12, K<=0, Na<=1.2, Si<=0.8) [RHS<=2]` | #13654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13675 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #13676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13689 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13693 `Ca <- (Al<=0.7, ID<=10, K<=0.4, Mg<=1.2, Na<=1) [RHS<=2]` | #13705, #13711 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13695 `Ca <- (Al<=0.2, ID<=12, K<=0.4, Mg<=0.9, Na<=1) [RHS<=2]` | #13697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13714 `Ca <- (Al<=0.7, ID<=8, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13780 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13733 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #13778 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13776, #13788 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13755, #13774 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13779 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.7, Na<=1, Type<=0) [RHS<=2]` | #13763, #13782 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13773 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13775 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13818 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #13842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13876 `Ca <- (ID<=4, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #13961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13911 `Ca <- (Al<=1.2, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=2]` | #13914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14000 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #13915 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13923 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.3, Na<=1, Type<=2) [RHS<=2]` | #13924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14097 `Ca <- (Al<=0, ID<=12, Na<=0) [RHS<=1]` | #14107, #14148, #14152, #14156, #14178, #14206, #14236, #14237, #14268, #14288, #14306, #14307, #14331, #14387, #14390, #14395, #14402, #14457, #14462, #14494, #14529, #14604, #14727, #14784, #14880, #15016, #15029, #15090, #15140, #15184, #15251, #15275, #15282, #15290, #15296, #15303, #15311, #15313, #15383, #15492, #15572, #15596, #15668, #15671, #15696, #15776, #15784, #15835, #15851, #15854 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15766 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #14099, #14375 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14100, #14378, #14671, #14709, #15550, #15602, #15615 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14710 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14103 `Ca <- (Al<=0.3, ID<=11, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14104, #14708 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15781 `Ca <- (Al<=0.2, ID<=2, K<=1.2, Si<=0.2) [RHS<=1]` | #14105, #14397 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14130 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14108, #14141, #14308, #14643, #15232, #15234, #15554 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14144, #14309 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14119, #14205, #14310, #14314, #14503, #14644 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15242 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14111, #14502 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14112, #14125, #15301 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14113 `Ca <- (Al<=0.2, ID<=4, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1]` | #14404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14114, #14365, #14500, #15239, #15299 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14115, #14311, #14501 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14117, #14645, #15246 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14118 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14139, #14287, #14313, #14521, #14585, #14616 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #14143, #15190, #15191, #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14145 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14121, #14122, #14260 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14524 `Ca <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=1]` | #14123, #14126, #14215, #14332, #14345, #14361, #14557, #14569, #14667, #14668, #14776, #14786, #15062, #15354, #15425, #15487, #15488, #15527, #15544, #15546, #15866, #15868 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14315, #14625 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14128 `Ca <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #14624 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14129 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #14137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14132 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=1]` | #14578, #14595, #14623, #15549, #15682 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14531 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14133, #15187, #15343 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14530 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #14134, #14328, #14330, #14532, #14692, #14697, #15236, #15351, #15563, #15600, #15697 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #15240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14136 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14579, #14586, #14592, #14627, #15273, #15678, #15693 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #15241, #15245 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14140 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14147, #14149, #14150, #15271 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15300 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14146 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15377, #15706, #15816 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14154 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=0) [RHS<=1]` | #14320, #14364, #14820, #14822, #14943, #15021, #15083, #15092, #15096, #15098, #15285, #15287, #15417, #15580, #15588, #15802 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15814 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #14373, #14389 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14166 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14189, #14259 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14168, #14243, #14247 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14171 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #14169, #14170, #14174 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14188 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1, Si<=0.1) [RHS<=1]` | #14172, #14173, #14217, #14245 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #15507, #15508 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #15757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15521 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #14183, #14271, #15270, #15755 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14241, #14244, #15265 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14240, #14242, #14249 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14252, #14254 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14190 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=0.9, Si<=1.1) [RHS<=1]` | #15754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14191 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #14202, #14203, #14281, #14555, #15545, #15551 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14192 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14193 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #14298 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14194 `Ca <- (ID<=12, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #14292, #14300, #14639, #14641, #15547 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #15347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #15182, #15341, #15342 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14198 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #15172, #15227 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14199 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #14297 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #14534, #15345, #15350, #15601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15167 `Ca <- (Fe<=0, ID<=1, K<=1.2, Na<=0.7, Si<=0.9) [RHS<=1]` | #14204, #15166, #15171, #15321, #15848 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14208, #14210, #14211, #14213, #14214, #14216 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14212 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.2) [RHS<=1]` | #14253, #14255 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14224 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #14218, #14248, #14498 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15256 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14222, #15431, #15432 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15257 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=1]` | #14223, #14238, #14257 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15258 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14232, #14235, #15261 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15433 `Ca <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14229, #15435, #15436, #15437, #15577 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14230 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14231, #14239 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14250 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15263 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14258, #15266 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14262, #14476, #14490 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14263 `Ca <- (Al<=0.3, Ba<=0, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #14415 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15520 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #14269, #15274 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15595 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #14272, #14527, #15338, #15666 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14273 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14533, #15309, #15438, #15669, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14276 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #14372, #15254, #15304, #15434, #15670, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14280 `Ca <- (ID<=6, K<=0.7, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14277, #14279, #15325 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14285 `Ca <- (ID<=12, K<=0.4, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14282, #14283, #14284, #14293 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14286 `Ca <- (ID<=12, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14289 `Ca <- (ID<=9, K<=1.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14291 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14299 `Ca <- (ID<=5, K<=0.8, Mg<=0.9, Na<=1.2, Si<=1.1, Type<=0) [RHS<=1]` | #14295, #15163, #15330 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14316 `Ca <- (Al<=0.8, ID<=8, Mg<=1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #14317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14318 `Ca <- (Al<=0.8, ID<=9, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14323 `Ca <- (ID<=8, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #15216 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14327 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1]` | #14538, #14551, #14670, #14688, #15503, #15661, #15763 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14329 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #14703, #15349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14334 `Ca <- (Al<=0, Ba<=1, K<=0.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14356, #14358, #14895, #14919, #14980, #14985, #15367, #15372, #15379, #15382, #15475, #15635, #15653 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #14337 `Ca <- (Al<=1, Ba<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=1]` | #14335, #14802, #14886 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15156 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Si<=0) [RHS<=1]` | #14336, #14355, #14746, #14748, #14767, #15160, #15466, #15467, #15859, #15876 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15317 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #14338, #14466, #14963, #15406, #15407, #15485, #15792 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14412, #14735, #14743, #14892, #14893, #15465 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14349 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #14340, #15462, #15794 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15130 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #14341, #14350, #14359, #14455, #14765, #14773, #14785, #14797, #14833, #14837, #14841, #14846, #14861, #14862, #14863, #14865, #14869, #14872, #15007, #15009, #15010, #15131, #15161, #15362, #15375, #15533, #15708, #15709, #15710, #15833, #15834, #15874, #15887, #15888, #15893, #15898, #15901 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14343, #14344, #14346, #14363, #14852, #14857, #15043, #15047, #15051, #15132, #15419, #15471, #15472, #15473, #15530, #15531, #15578, #15625, #15628, #15694, #15800, #15871, #15878 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14351 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14443, #14794 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14758 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14763, #14906, #15038 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14907, #15040 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14366, #15762 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #14367, #15231 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14651 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #14368, #14642, #14656 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14369 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=1.2, Si<=0.7) [RHS<=1]` | #15229 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14371 `Ca <- (Al<=0.2, ID<=12, K<=0, Na<=0.3, Si<=1.2) [RHS<=1]` | #14385, #14386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14407 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=1]` | #14374, #14377 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14380 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14379, #14392, #14558, #15230 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15295 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #14384, #15314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15315 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14391 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15758 `Ca <- (Al<=0.1, ID<=3, K<=1.2, Si<=0.9) [RHS<=1]` | #14398, #15557 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15298 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #14399, #14693, #15771, #15780 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14403 `Ca <- (Al<=0.2, ID<=2, K<=0.3, Na<=0.2, Si<=0.9) [RHS<=1]` | #14405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15773 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #14406 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15505 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14408, #14411, #14539, #14706, #15222, #15663, #15772, #15782, #15913 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15787 `Ca <- (Al<=0.5, ID<=1, K<=1.2, Si<=0.9) [RHS<=1]` | #14409, #14410, #15788 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14939 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14924 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14972 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14970 `Ca <- (Al<=1.1, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.8, Si<=0.4) [RHS<=1]` | #14417, #14441, #14925 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14418, #14912, #14942 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14932 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #14419, #15479 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14977 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #14422 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14958 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #14423, #14435 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14945 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #14424, #14425, #14949, #14968 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14427, #14429, #14956, #14960 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15702 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1]` | #14436, #14440 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15622 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.5, Si<=1.2, Type<=4) [RHS<=1]` | #14437 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14990 `Ca <- (Al<=0.1, Ba<=1, K<=0.9, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14438, #14439, #14447, #14988 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14847 `Ca <- (Al<=0.2, K<=1, Mg<=0.7, Na<=1, Si<=0.2) [RHS<=1]` | #14444, #14788, #14848, #14991, #15032, #15114, #15123, #15125 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14982 `Ca <- (Al<=0.2, Ba<=1, K<=1, Mg<=0.7, Na<=1.2, Si<=0.3) [RHS<=1]` | #14445, #14446 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15828 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #14448, #14877, #15089, #15097, #15193, #15844 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14854, #14856, #14878 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15538, #15633, #15648, #15649 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #15024 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #14459, #14829, #15320 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14460 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=1]` | #14974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14461 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #14923, #15797 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14463 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14464, #15412 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14465 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14957, #14978 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #14471, #14474, #14512, #14594, #14676, #14742, #14879, #15015, #15085, #15144, #15198, #15268, #15283, #15337, #15449, #15458, #15497, #15681, #15704, #15818 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #14522 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #14473, #15164, #15440, #15451, #15496, #15707 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14479 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #14477, #14488 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14478 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #14482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14480, #14649, #14917 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15444 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.1) [RHS<=1]` | #14483 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15447 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #14487 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15323 `Ca <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=1]` | #14493, #14496, #14584, #14605, #14734, #14821, #14916, #15084, #15135, #15136, #15147, #15209, #15272, #15448, #15513, #15695, #15801, #15838 | condizione ridondante × 18 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14497 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.4, Type<=0) [RHS<=1]` | #14587, #14636 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14507 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15748 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14508 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15749 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14509 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15750 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14511 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1, Type<=0) [RHS<=1]` | #14516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15752 `Ca <- (Ba<=0, ID<=12, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #14513 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15509 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14519, #15512 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14535, #15335, #15564, #15565 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #14537, #14669, #14722, #14723, #14724, #15348, #15562, #15576, #15910, #15911, #15912 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14698 `Ca <- (Al<=0.5, ID<=2, K<=1.2, Mg<=0.2, Si<=0.4) [RHS<=1]` | #14540, #14699, #14725, #14726, #15915 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14716, #14717, #14719, #14720, #15907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14544 `Ca <- (ID<=10, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14677 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14545, #14614 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14546 `Ca <- (ID<=5, K<=1.2, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #14685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14549 `Ca <- (ID<=5, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14686, #14695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14694 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.2, Si<=0.3) [RHS<=1]` | #14550, #15214 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14552 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15548 `Ca <- (Al<=0.6, ID<=11, K<=0, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14553 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15552 `Ca <- (Al<=1.2, ID<=8, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14554, #14647, #14654, #14672, #15614 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14655 `Ca <- (Al<=0.7, ID<=10, K<=0, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14556, #14652 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15543 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14561 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14562, #14682 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14563 `Ca <- (Al<=0.2, ID<=7, K<=1.2, Mg<=0.9, Na<=0.8, Si<=1.2) [RHS<=1]` | #14631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14565 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.6, Na<=0.8, Si<=1.2) [RHS<=1]` | #14564, #14566, #14567, #14648 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14665 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=1, Si<=0.1) [RHS<=1]` | #14568, #14663, #14664 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14570 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15328 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #15721 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14572 `Ca <- (Al<=0.6, ID<=10, K<=0.3, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=1]` | #15326 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14574 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #14575, #14617 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14580 `Ca <- (Al<=0.3, ID<=12, K<=0.3, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15192 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14583, #14593, #14598, #15204 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15200 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #14588 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14589, #14597, #15205 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14590, #15194 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15248 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=1]` | #14596 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15206 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #14600 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14606 `Ca <- (Al<=0.5, ID<=3, K<=1.2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14689 `Ca <- (Al<=0.5, ID<=10, K<=1.2, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14608, #14612 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14609, #14613, #14702 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14610 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14684 `Ca <- (Al<=0.7, ID<=4, K<=1.2, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14611, #15212 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14618 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14620 `Ca <- (Al<=1.2, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #15719, #15720 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14621, #15217 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14622 `Ca <- (Al<=0.5, ID<=9, K<=1.2, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15327 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14628, #14635 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14630 `Ca <- (Al<=0.3, ID<=7, K<=1.2, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15556 `Ca <- (Al<=0.5, ID<=4, K<=0.5, Mg<=0, Na<=1) [RHS<=1]` | #14638 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14681 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14646, #14674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14661 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=0.9, Si<=1) [RHS<=1]` | #14657, #14659, #14660 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14662 `Ca <- (Al<=0.1, ID<=10, K<=0.5, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14721, #15605, #15610 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14666 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #14696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14679 `Ca <- (Al<=1.2, ID<=12, K<=0.4, Mg<=0, Si<=0.1) [RHS<=1]` | #14687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15228, #15608 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14704 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0, Si<=0.4) [RHS<=1]` | #14705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14715 `Ca <- (Al<=0.1, ID<=12, K<=1.2, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14713, #14714, #15607 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14718 `Ca <- (Al<=1, ID<=12, K<=0.5, Mg<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #15908, #15914 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14843 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #14729, #14840, #15421 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #15865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14733 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14737, #14745, #14828, #15159, #15862 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14887 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14739 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #14890 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14740 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15699, #15701 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14741 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14976 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #15075, #15896 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14753, #15861 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14754 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #14756, #15039 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15900 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #14761, #14815, #15905 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14834 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=1, Si<=0.1) [RHS<=1]` | #14764, #14798 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15148 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #14766, #14774, #14775, #14777, #14791, #14839, #14979, #15033, #15060, #15061, #15821 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14769 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #15803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14770 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.6, Si<=0.1) [RHS<=1]` | #14771, #14790, #14832, #15116, #15118, #15119, #15381, #15387, #15388, #15402, #15644 | sbilanciata × 6; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14772 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #15117, #15895 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15137 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #14778, #14827, #14871, #15592, #15831, #15832, #15837 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #14817, #15063 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14780 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14782, #15064, #15066, #15067 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14781 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #15031, #15065 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15839 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14787, #15403, #15643 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14903 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14806 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14801, #15405 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15149 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14803, #14807, #14812, #14814, #14831, #15151, #15370, #15860 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #15404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14811 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14987 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14813 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #15408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15414, #15418 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14842 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14844 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #15894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15655, #15657 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14851 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #14866, #15397, #15639 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14858 `Ca <- (Al<=0.8, Mg<=1.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #15277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14867 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.5, Type<=3) [RHS<=1]` | #14884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #14868, #14885, #15824 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15827 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14873, #15124, #15656, #15867 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14888 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14889 `Ca <- (Al<=0.9, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #14901, #15464, #15491 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14896 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=1]` | #14975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14897, #14918, #14935, #15476, #15477, #15482 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14898 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #14921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14902 `Ca <- (Al<=1.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=1]` | #14930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14905 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14908 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15486 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Si<=0.9, Type<=2) [RHS<=1]` | #14910, #14967, #15481 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14911 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.4) [RHS<=1]` | #14929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14913 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #14920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15807 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14933, #14955, #14964 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #15484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14952 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14954 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15489 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #14984, #15470 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14986 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #14992, #15170, #15244, #15422, #15742, #15747, #15751, #15849 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14993 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #15030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14994, #15423 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15570 `Ca <- (K<=0, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15027, #15122, #15126, #15571, #15579 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14996 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #14997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15001 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15121 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15023 `Ca <- (K<=0.2, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15003, #15013, #15109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15005 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #15102, #15106 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15057, #15086, #15886 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15012 `Ca <- (K<=0.3, Mg<=1, Na<=0.8, Si<=0.3, Type<=0) [RHS<=1]` | #15088, #15112, #15897 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15014 `Ca <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15025, #15099, #15103 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15100, #15101, #15105 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15036 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15903 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15037 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15585 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15041, #15042, #15044, #15869, #15890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15587 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15045, #15049 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15879 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #15046, #15048, #15877, #15883, #15889 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15858 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15058, #15082, #15872 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15875 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #15059, #15087 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15068 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15069, #15621, #15651 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15870 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #15073, #15880, #15884 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15904 `Ca <- (Al<=0.7, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15077, #15104, #15111 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15078 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15902 `Ca <- (Al<=0.3, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15095 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15115 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #15654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15128 `Ca <- (K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15127, #15873, #15899 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15623, #15624, #15626 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15145 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #15459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15168 `Ca <- (Fe<=0, ID<=1, K<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #15322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #15176, #15220 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #15177, #15197 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15203 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #15179, #15201 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15180 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15183 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #15219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15186 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15185, #15226 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #15188, #15189 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15202 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #15215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #15218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15211 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.4) [RHS<=1]` | #15224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15312 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #15249 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15253 `Ca <- (Ba<=0, ID<=1, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=1]` | #15428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15269 `Ca <- (Ba<=1, ID<=6, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15293 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #15452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #15389, #15528, #15541 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #15384, #15416, #15618 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15825 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15368 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15836 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #15371, #15392, #15415, #15620 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #15376, #15378, #15380, #15645 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15386 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15390 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #15636 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #15454, #15617 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15469 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #15478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15504 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #15768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #15779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #15510, #15511 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15539, #15634, #15646 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15529 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #15534, #15536, #15540, #15627, #15629 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15560 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=1) [RHS<=1]` | #15561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15574 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15604, #15613, #15616, #15687, #15738, #15739 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15581 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #15810, #15906 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15603 `Ca <- (Al<=0.7, Ba<=1, ID<=12, K<=0, Mg<=1.2, Si<=0.4) [RHS<=1]` | #15713, #15716 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15611 `Ca <- (Al<=0.5, Ba<=1, ID<=12, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #15609, #15612 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15630 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.7, Type<=0) [RHS<=1]` | #15631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15638 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15664 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15676 `Ca <- (Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=0.3, Si<=0.6) [RHS<=1]` | #15677, #15680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15688 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15692 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15725, #15726, #15728, #15729 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15714 `Ca <- (Al<=0.9, Ba<=0, ID<=12, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.5) [RHS<=1]` | #15741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15718 `Ca <- (Al<=1.2, Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #15730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15724 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15722, #15723 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15732 `Ca <- (Al<=0.3, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.2, Si<=0.6) [RHS<=1]` | #15733, #15734, #15740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15769 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #15786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #15817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15881 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #15882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16126 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #15920, #15969, #16043, #16051, #16058, #16063, #16064, #16076, #16078, #16095, #16105 | condizione ridondante × 11 |
| RHS=Ca, soglia 0 | #15921 `Ca <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0]` | #16044, #16192 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15923 `Ca <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #16142, #16174, #16175, #16194 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #15926 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #16233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15930 `Ca <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #16139, #16407, #16413, #16454 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16131 `Ca <- (Al<=0, ID<=12, Mg<=0.7, Na<=0) [RHS<=0]` | #15940, #15948, #15949, #15958, #15961, #15964, #16028, #16166, #16179, #16180, #16181, #16206, #16253, #16256, #16264, #16265, #16267, #16302, #16303, #16315, #16317 | condizione ridondante × 21 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16030, #16189, #16259 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16000 `Ca <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.1) [RHS<=0]` | #15956, #16015, #16029, #16061, #16077, #16090, #16092, #16093, #16169, #16193, #16466 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15997 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #15957, #16023, #16034, #16073, #16079, #16082, #16100, #16133, #16138, #16224, #16286, #16289, #16411 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #15978 `Ca <- (Al<=0.1, Ba<=0, ID<=5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #15986 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15996 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #16052, #16080, #16081, #16103, #16141, #16152, #16156, #16164, #16218, #16287, #16430 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15998 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16001, #16012, #16050, #16062, #16124, #16125 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16188 `Ca <- (Al<=0.3, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16002, #16191 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16032 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #16099, #16137, #16149, #16150, #16151, #16155, #16170, #16172, #16173, #16215, #16223, #16225, #16234, #16235, #16237, #16288, #16404, #16405, #16435, #16436, #16438, #16439, #16477 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16042 `Ca <- (Al<=0.3, ID<=2, K<=0, Mg<=0.1, Na<=1.2) [RHS<=0]` | #16039, #16217, #16229, #16231, #16238, #16247, #16248 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Ca, soglia 0 | #16443 `Ca <- (Al<=0.2, ID<=1, K<=0, Si<=1.1) [RHS<=0]` | #16041, #16048, #16049, #16083, #16084, #16085, #16094, #16216, #16226, #16448 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16486 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #16086, #16098, #16102, #16414, #16431, #16432 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #16246, #16402, #16450 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16220 `Ca <- (Al<=0.2, ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #16140, #16145, #16167, #16185, #16187, #16199, #16201, #16208, #16211, #16409, #16421 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16143 `Ca <- (Al<=0.1, ID<=12, K<=0, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0]` | #16177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16228 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #16148 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16153, #16154, #16160 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16161, #16162, #16163, #16412, #16428, #16429 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16168 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #16300, #16314 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16171 `Ca <- (Al<=0.2, ID<=6, K<=0.5, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #16190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16297 `Ca <- (Al<=0.1, K<=0, Mg<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0]` | #16307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16299 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #16320, #16326, #16327 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16490 `Ca <- (Al<=0.1, K<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0]` | #16321 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16331 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #16332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16352 `Ca <- (Ba<=0, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #16355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16383 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16495 `Ba <- (Mg<=1.2) [RHS<=3]` | #16497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16504 `Ba <- (Type<=12) [RHS<=3]` | #16496, #16498, #16500, #16501, #16502 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16779 `Ba <- (Mg<=1.2, Si<=0) [RHS<=2]` | #16507, #16670 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16508 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #16528, #16801 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16529 `Ba <- (Al<=0, Na<=1.2, Type<=4) [RHS<=2]` | #16509, #16533, #16547, #16599, #16638, #16657, #16679, #16774, #16793, #16826, #16829 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669, #16834 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16519, #16520, #16521, #16523, #16593, #16598, #16636, #16644, #16645, #16659, #16662, #16678, #16684, #16719, #16720, #16746, #16756, #16764, #16767, #16768, #16769, #16790, #16791, #16792, #16798, #16809, #16810, #16830, #16851 | condizione ridondante × 21; sbilanciata × 9 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16522, #16571, #16573, #16717, #16738, #16747 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16524, #16748 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16525, #16583, #16612, #16643 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16602, #16603, #16666, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16535, #16538, #16541, #16550, #16575, #16627, #16642, #16646, #16647, #16710, #16749, #16754, #16782, #16807, #16808, #16811 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16633, #16635, #16637, #16651, #16705, #16712, #16752, #16753, #16784, #16786, #16787, #16814 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16587, #16611, #16630, #16639, #16665, #16701, #16713 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16543, #16544, #16614, #16618, #16680, #16715, #16751, #16840, #16841 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16619 `Ba <- (K<=0.9, Na<=0.9, Si<=0) [RHS<=2]` | #16545, #16815 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16548, #16566, #16625, #16628, #16697 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16560, #16561, #16582, #16620, #16706, #16721, #16724, #16755, #16781 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16554, #16563, #16576, #16607, #16623, #16655, #16750, #16785 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16553, #16565, #16653, #16664, #16707, #16709, #16813 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16825 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=2]` | #16555, #16581, #16621, #16722, #16805, #16831 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16686 `Ba <- (Al<=0.3, K<=1.2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16559, #16584, #16610, #16629 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16817 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16564, #16578, #16624, #16708, #16732, #16842 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16569, #16579, #16600, #16605, #16631, #16672, #16700, #16714, #16728, #16733, #16818 | condizione ridondante × 11 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16570, #16660, #16661, #16698, #16702, #16772, #16776 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16580 `Ba <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=2]` | #16572, #16675, #16716 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16795, #16796, #16802, #16847 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16577, #16594, #16601, #16606, #16617, #16730, #16731, #16819, #16839 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16586 `Ba <- (Al<=0.2, Ca<=2, Na<=1, Si<=0.2) [RHS<=2]` | #16687, #16690 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16696 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #16589, #16693, #16695, #16823 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592, #16650, #16771 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16837 `Ba <- (ID<=12, Na<=1.2, Si<=1.2) [RHS<=2]` | #16597, #16663, #16681, #16741 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16608, #16656, #16788, #16852 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16770 `Ba <- (Al<=0.2, Ca<=2, K<=0.1) [RHS<=2]` | #16632, #16654, #16658, #16685, #16689, #16757, #16762, #16763, #16778, #16794 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16676 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #16677, #16683, #16691, #16692, #16761, #16799 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760, #16797, #16800 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16758 `Ba <- (ID<=12, K<=0.1, Na<=1.2) [RHS<=2]` | #16745, #16783, #16821 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17409, #17427, #17486 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16883, #16899, #16940, #16974, #17045, #17085, #17265, #17330, #17412, #17416, #17417, #17492, #17580 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16860, #16898, #16939, #16948, #17046, #17047, #17212, #17328, #17453, #17464, #17499, #17500, #17502, #17504, #17506 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17065 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #17232, #17235, #17240, #17305 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17247 `Ba <- (Al<=0.4, ID<=11, Na<=0.5, Si<=0.9) [RHS<=1]` | #16864, #16866, #16935, #16981 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #16934, #16963, #16968, #17060, #17073, #17250, #17252, #17281, #17341, #17395 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16869, #17151, #17263, #17480 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17273 `Ba <- (Al<=0.2, ID<=12, K<=0.1, Type<=0) [RHS<=1]` | #16868, #16888, #16988, #16998, #17531 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #16875, #17091, #17092, #17109, #17111, #17144, #17334, #17422 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17156, #17332, #17423, #17569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17285 `Ba <- (Ca<=2, ID<=11, K<=0.7, Na<=0.2) [RHS<=1]` | #16880, #16956, #17059, #17072, #17455 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16881 `Ba <- (Ca<=1, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16882, #17284, #17338, #17396 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083, #17108, #17347, #17419, #17493 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16984, #16985, #16986, #17191, #17192, #17388 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16903, #16919, #17314, #17320, #17552, #17557 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16905 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=1]` | #17110, #17205 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16915, #16944, #16973, #17004, #17145, #17213, #17215, #17317, #17318, #17589 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16907, #16972, #17027, #17034, #17037, #17127, #17161, #17164, #17166, #17169, #17173, #17175, #17177, #17194, #17199, #17201, #17202, #17267, #17268, #17355, #17359, #17361, #17363, #17366, #17371, #17373, #17375, #17377, #17466, #17472, #17474, #17520 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #16908, #17010, #17017, #17019, #17316 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #16909, #16914, #17112, #17113, #17209, #17357, #17490 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16912, #16913, #16937, #16975, #17079, #17080, #17082, #17084, #17087, #17090, #17098, #17100, #17101, #17102, #17114, #17218, #17331, #17507, #17581, #17582, #17583, #17584, #17586, #17587, #17588, #17591 | condizione ridondante × 27 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #16920, #17022, #17135, #17136, #17140, #17185, #17271, #17381, #17471 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16922 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #16921, #16942, #16945, #17003, #17008, #17197, #17269, #17308, #17311, #17321, #17481, #17553, #17554 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16923, #16926, #17143, #17216, #17217, #17310, #17434, #17435, #17572 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16941, #16943, #17007, #17104, #17270, #17315, #17469 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17095 `Ba <- (Ca<=0, ID<=12, Si<=0.5) [RHS<=1]` | #16927, #16992, #17025, #17029, #17030, #17032, #17033, #17035, #17039, #17043, #17056, #17057, #17074, #17075, #17076, #17096, #17116, #17118, #17119, #17120, #17121, #17122, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17259, #17260, #17261, #17325, #17345, #17445, #17446, #17447, #17452, #17477, #17516, #17561, #17562, #17579 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17340, #17384, #17392, #17394 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #16930, #17055, #17538 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #16976, #16982, #16993, #17054, #17150, #17152, #17306, #17539, #17540, #17542 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17221 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #16936, #17187, #17211, #17282, #17342, #17429, #17476, #17530, #17532 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17064, #17231, #17253, #17401, #17511, #17521 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #17053, #17543 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16952, #17058, #17544, #17546 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16953 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #17068, #17224, #17225, #17226 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17069 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.2) [RHS<=1]` | #16954, #16955, #17052, #17229, #17234, #17303, #17454, #17487, #17545 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #16957, #17243, #17337 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #17245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16962, #17246, #17339 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16965, #17298, #17484 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16967 `Ba <- (Al<=0.5, ID<=11, Mg<=1.2, Na<=0.2) [RHS<=1]` | #17230 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #16969, #17348, #17398 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17279 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.2) [RHS<=1]` | #16970, #17519 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16987 `Ba <- (Al<=1.2, ID<=12, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #17389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16990, #17228, #17578 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16997 `Ba <- (Al<=0.6, ID<=12, Si<=0.3, Type<=0) [RHS<=1]` | #16991, #16995, #16996, #17067, #17254, #17262, #17479 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17275, #17536, #17537 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #16999, #17219, #17408, #17527, #17528, #17533, #17551 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17001 `Ba <- (Al<=1.1, K<=0, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17006 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #17011, #17103 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17432, #17509, #17555, #17567 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17020 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #17044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17462 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #17021, #17183, #17184 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17023 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1]` | #17441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #17024, #17028, #17031, #17117, #17123, #17124, #17125, #17160, #17163, #17165, #17168, #17170, #17174, #17176, #17182, #17195, #17196, #17356, #17360, #17362, #17365, #17369, #17372, #17374, #17376, #17380, #17415, #17467, #17518 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17049 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17050 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17248 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.5) [RHS<=1]` | #17061, #17549 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17513 `Ba <- (Ca<=1, ID<=7, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17062, #17264 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17514 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #17239, #17242 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115, #17568 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17141 `Ba <- (Al<=0.4, K<=0.4, Mg<=1.2, Si<=0) [RHS<=1]` | #17333, #17565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17147, #17214, #17319, #17440, #17494, #17508 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17153 `Ba <- (K<=1.2, Na<=0.4, Si<=0) [RHS<=1]` | #17154, #17313, #17510 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17155 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #17386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17186 `Ba <- (Ca<=2, ID<=12, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17390, #17393 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #17189, #17489 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17206 `Ba <- (Al<=0, Ca<=2, Mg<=1.2, Si<=0.5) [RHS<=1]` | #17564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17207, #17353, #17442, #17460, #17496, #17517 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17383 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #17220, #17478, #17534 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #17237, #17296, #17485 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #17249, #17525 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17255 `Ba <- (Al<=0.4, Ca<=3, ID<=6, Si<=1.2) [RHS<=1]` | #17522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #17256, #17524 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17576, #17577 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17286 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #17391, #17526, #17547, #17548 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17535 `Ba <- (Al<=0.7, ID<=10, K<=1.2, Si<=0.8) [RHS<=1]` | #17351, #17488, #17541 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17410 `Ba <- (ID<=8, K<=0.1, Mg<=1.2) [RHS<=1]` | #17475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17596 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #17597, #17612, #17690, #17693, #17696, #17788, #17805 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17598 `Ba <- (Al<=0.3, ID<=5, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17667, #17672, #17689, #17692, #17695, #17732, #17734, #17787 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17599 `Ba <- (Al<=0.2, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #17670, #17731, #17735, #17856 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17602 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #17653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17618, #17621, #17715, #17723, #17729, #17762, #17766, #17779, #17818, #17837, #17838, #17840 | condizione ridondante × 12 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17610, #17634, #17635, #17664, #17671, #17682, #17697, #17806, #17809, #17843 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17744, #17746, #17747, #17755, #17759 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17645, #17879 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17617 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #17620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17684, #17685, #17714, #17757, #17774, #17886 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17706 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.5) [RHS<=0]` | #17631 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17848 `Ba <- (Al<=0, ID<=12, K<=0.3) [RHS<=0]` | #17661, #17662, #17675, #17698, #17739, #17791, #17792, #17794, #17801, #17813, #17814, #17815, #17845, #17880, #17885 | condizione ridondante × 15 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17665, #17666, #17694, #17730, #17786, #17855 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #17668 `Ba <- (Al<=0.3, ID<=9, K<=1.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17711 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #17718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17713 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #17756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17750, #17810, #17866, #17868, #17873, #17883 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 0 | #17776 `Ba <- (Al<=0, K<=0.3, Mg<=1.2, Si<=0.5) [RHS<=0]` | #17775, #17888 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17881 `Ba <- (Al<=0.1, Ca<=1, ID<=12, Si<=0.1) [RHS<=0]` | #17795 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17869 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #17870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17900 `Fe <- (Type<=12) [RHS<=1]` | #17892, #17894, #17896, #17897, #17898 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #17902 `Fe <- (Al<=0.2, ID<=12, Na<=1.2) [RHS<=0]` | #17991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18165 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #17903, #18028, #18091 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17906 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #18168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17910 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #18130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17999 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17927 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #17914, #17940, #17945, #18043 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17996 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #18152 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18113 `Fe <- (Mg<=0.1, Si<=1.2) [RHS<=0]` | #17917, #18090 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17967, #17980, #18004, #18036 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17947 `Fe <- (Al<=0.7, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17919, #17930, #17942 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18132 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #17920, #17929 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #17922, #18112, #18172 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17925, #18041, #18054 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17946 `Fe <- (Al<=0.4, Mg<=1.2, Si<=0.2) [RHS<=0]` | #17928, #17941 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18085 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #17931, #18086 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17932 `Fe <- (Ca<=0, Mg<=0.7, Na<=1.2, Si<=0.4) [RHS<=0]` | #17933, #17955, #17963, #17977, #18006, #18105, #18111 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17934 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #17986 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18038 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #17937, #18001, #18110, #18154 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17943 `Fe <- (Al<=0.2, Mg<=1.2, Si<=1.2) [RHS<=0]` | #18005, #18021, #18104 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18136 `Fe <- (K<=0.3, Mg<=1.2, Si<=0.4) [RHS<=0]` | #17944, #17962, #17978, #18107, #18147, #18148, #18149 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17948, #17988, #18059, #18069, #18138 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #17949, #17993, #18014 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17950, #18047, #18093, #18095 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #17958, #18057, #18127 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17952, #18017 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17953, #18018 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17957 `Fe <- (Ca<=2, ID<=9, K<=0.7, Si<=0.6) [RHS<=0]` | #17956, #18144 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17959 `Fe <- (Ca<=2, ID<=12, K<=0.7, Si<=0.4) [RHS<=0]` | #18142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18126 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #17960, #18122, #18123, #18128 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17965 `Fe <- (Al<=1.2, Ca<=0, Na<=0.7, Si<=0.4) [RHS<=0]` | #17985 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17969 `Fe <- (Ca<=1, ID<=9, Na<=0.8, Si<=1.2) [RHS<=0]` | #17968 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17970 `Fe <- (Ca<=2, ID<=9, Na<=1.1, Si<=0.5) [RHS<=0]` | #18045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17972, #18023, #18046 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17974 `Fe <- (Al<=0.2, Mg<=1.2, Type<=1) [RHS<=0]` | #18019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18075 `Fe <- (Al<=0.5, ID<=12, Si<=0.1) [RHS<=0]` | #17975, #18083 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17987 `Fe <- (Al<=0.7, K<=0.7, Mg<=1.2, Si<=0.4) [RHS<=0]` | #17976, #18022 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18108 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.2) [RHS<=0]` | #17989, #18013, #18097, #18106 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18026 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18096 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18011, #18080 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18016 `Fe <- (Al<=0.2, ID<=12, K<=0.6) [RHS<=0]` | #18015, #18139 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18024 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #18025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18163 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #18027 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18101 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18082 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #18032, #18099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18051, #18124, #18143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18067 `Fe <- (K<=0, Mg<=1.2, Na<=1.2) [RHS<=0]` | #18135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18141 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18118, #18120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18081 `Fe <- (ID<=7, K<=0.7, Mg<=1.2) [RHS<=0]` | #18084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18089 `Fe <- (Al<=0, Mg<=1.2) [RHS<=0]` | #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18173 `Fe <- (ID<=9, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=0]` | #18103 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #18133, #18134 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18155 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #18116 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18119 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #18121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18129 `Fe <- (Al<=0.4, K<=0, Na<=1.2) [RHS<=0]` | #18157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18177 `Type <- (Al<=1.2) [RHS<=6]` | #18180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18179 `Type <- (Ca<=12) [RHS<=6]` | #18181, #18182, #18183, #18184 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196, #18199 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #18197 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18186, #18188, #18200 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #18201 `Type <- (Mg<=0.5, Na<=0.1, Si<=0.1) [RHS<=5]` | #18189, #18194 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18216 | condizione ridondante × 3 |
| RHS=Type, soglia 4 | #18209 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #18214, #18217, #18220 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 3 | #18226 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #18222 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18231 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #18228, #18229, #18237, #18242, #18246, #18247, #18256, #18265, #18267, #18268, #18270, #18271, #18272, #18278, #18282, #18292, #18295, #18300, #18301, #18302, #18304 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18297 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #18235, #18238, #18244, #18248, #18251, #18262, #18263, #18264, #18280, #18286, #18287, #18288, #18290, #18291, #18298 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18348, #18350 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18327 `Type <- (ID<=3, K<=0.3, Na<=1.2) [RHS<=1]` | #18308, #18335, #18352, #18357 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18434 `Type <- (Ca<=2, ID<=3, Na<=0.8) [RHS<=1]` | #18309, #18314, #18332, #18409, #18454 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #18329 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #18310, #18344, #18431, #18455 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18330 `Type <- (ID<=8, K<=1.2, Na<=0.3) [RHS<=1]` | #18311, #18345, #18432, #18446 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336, #18433 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18313, #18328, #18340, #18425, #18430 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18414, #18417, #18440, #18442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18319, #18441 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18324, #18346 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18358, #18370, #18435 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18339, #18371, #18444 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18355, #18375, #18378, #18391, #18393, #18396 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18341 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #18364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18404 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #18343 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18361 `Type <- (Ca<=1, ID<=9, Na<=0.5, Si<=1.2) [RHS<=1]` | #18349, #18443 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18428 `Type <- (Al<=0.2, Ca<=2, ID<=12, Si<=0.6) [RHS<=1]` | #18351, #18381, #18418 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18412 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #18353, #18411 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18359 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18360, #18429, #18437, #18445 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424, #18456 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18373 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #18392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18395 `Type <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.6) [RHS<=1]` | #18376, #18398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18408 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #18377, #18388, #18390 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18385 `Type <- (ID<=1, K<=1.2) [RHS<=1]` | #18406, #18420 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18402 `Type <- (Al<=0.4, ID<=12, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #18399, #18403 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18449 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #18410, #18426, #18439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18648 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #18460, #18496, #18579, #18610, #18626, #18629, #18634, #18638, #18656, #18694, #18704, #18712, #18723, #18738 | sbilanciata × 7; condizione ridondante × 7 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18630, #18714, #18740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18464 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #18631, #18715, #18741 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18613, #18633, #18639, #18717, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18468 `Type <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #18607 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471, #18484, #18501 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18500, #18599 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18485 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #18477, #18491, #18502, #18582, #18693 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18478 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18486, #18504, #18600 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18583 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #18492, #18503, #18612, #18732 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18493 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #18526, #18622, #18691 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18494 `Type <- (ID<=7, K<=0, Mg<=0, Na<=1.2) [RHS<=0]` | #18495, #18510, #18542, #18544, #18547, #18548, #18549, #18550, #18561, #18577, #18677, #18679, #18721, #18722 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18499, #18580, #18581, #18726, #18727, #18728 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 0 | #18498 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18514, #18555 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18729 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #18508, #18625 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18525 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #18689, #18690 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18724 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #18554, #18556 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18593 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18595 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #18733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18647, #18710, #18731 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18628 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #18739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 17895 | `Fe <- (Si<=1.2) [RHS<=1]` | 1512 |
| 17898 | `Fe <- (Ba<=12) [RHS<=1]` | 2000 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 76.56%; il minimo è 76.56%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 10706 regole riduce il termine quadratico di circa **3.1 volte** ((18747/10706)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6823 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_3/soglia_12/rfd_potate_glass_64_3_soglia_12.csv`
