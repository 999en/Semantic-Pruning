# Potatura semantica delle RFD — glass_43_1, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_43_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3994 |
| RFD rimosse | 1769 |
| Riduzione | 30.7% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3994 |
| Cluster con più di una RFD | 613 |
| Cluster da una sola RFD | 3381 |
| RFD con donor set vuoto (non fuse) | 2833 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.08x |

## Lettura del risultato

La riduzione è 30.7% (1769 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 613 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4866 | `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4, Type<=2) [RHS<=1]` | 4 | 125 | 0.2103 | 0.0640 | sbilanciata (somma distanze 0.2103 contro 0.1510) |
| 4867 | `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | 4 | 117 | 0.1510 | 0.0000 | **rappresentante** |
| 4899 | `Ba <- (Ca<=1, K<=0.6, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | 5 | 115 | 0.1520 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4899 ha 5 attributi LHS contro 4 di #4867, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 9 regole; rappresentante scelta: #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3934 | `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | 4 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 3937 | `Ca <- (Al<=0.6, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | 4 | 5 | 1.6000 | 0.2000 | sbilanciata (somma distanze 1.6000 contro 0.2000) |
| 3938 | `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | 4 | 4 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3934 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3937 (1.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #28 `Na <- (Al<=0.1, ID<=4, K<=0, Si<=0.1) [RHS<=0.6]` | #14, #15, #21, #22 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #191 `Mg <- (ID<=1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #118 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #126 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #129, #135 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #181 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #131, #134 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #185 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #159, #175, #196 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #235 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #322 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #260, #319 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #263 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #267, #293 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #298 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #269 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #317 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #276, #291 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #652 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #474, #527, #530, #559, #562, #568 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #531 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #475, #478, #542, #627, #656, #657, #658, #667, #715 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #588 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #476, #480, #481, #487, #488, #496, #499, #510, #515, #516, #517, #529, #543, #551, #552, #554, #557, #565, #570, #578, #580, #581, #582, #593, #596, #600, #604, #609, #611, #619, #638, #640, #643, #645, #649, #650, #651, #661, #717 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #477 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #526 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #479 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #494, #501, #506, #522, #524, #590, #612, #653, #673 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #495 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #500, #523 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #533 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #502, #545, #546, #592, #607, #663 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #503 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #532, #606, #669, #712, #714 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #505 `Al <- (Ba<=0, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.6]` | #646 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #520 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #507, #608, #654, #674 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #519 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0) [RHS<=0.6]` | #508, #572, #577, #583, #599, #614, #634, #648, #655, #675, #689, #696, #697 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #610 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #509, #676 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #660, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #541 `Al <- (Ba<=0, ID<=6, K<=0, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #556, #575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #544 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.6]` | #547, #623, #687 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #548 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #549, #555, #576, #579, #693 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #699 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #550 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #560 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #625, #677, #694 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #564 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #668, #713 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #566 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #642 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #569 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.2, Si<=0.3, Type<=0) [RHS<=0.6]` | #641 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #574 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #622, #690 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #613, #688 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #615 `Al <- (ID<=5, K<=0.6, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #602, #685, #700 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #794 `Al <- (Ba<=0, Mg<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.5]` | #718, #721, #806 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #795 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1, Si<=0, Type<=0) [RHS<=0.5]` | #720 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #819 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #724, #727, #731, #732, #738, #741, #742, #747, #751, #752, #758, #764, #769, #771, #775, #779, #781, #784, #787, #788, #791, #793, #796, #810, #814, #815, #816, #820, #825, #829, #835, #841, #863, #866, #868, #874, #878, #886, #889, #891, #906, #908, #909 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #745, #756, #759, #774, #812, #862, #867, #877, #885 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #880 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #748 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Si<=0.1) [RHS<=0.5]` | #851, #913 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #757 `Al <- (Ca<=2, ID<=6, Mg<=0.2, Na<=0, Si<=0.5) [RHS<=0.5]` | #813, #817, #864, #881, #890 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #778 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #786, #821, #839, #840, #849, #850, #897, #914 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #834 `Al <- (ID<=1, K<=0, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #783, #790, #818, #846, #855, #870, #912 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #903 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #789, #830, #884, #895 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #808 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #857 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #823 `Al <- (Ba<=0, Ca<=2, ID<=6, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #853 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0, Si<=0.6) [RHS<=0.5]` | #898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #876 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=0.5]` | #854, #911 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #882 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #915 `Al <- (ID<=1, K<=0, Mg<=0.1, Si<=0.2, Type<=0) [RHS<=0.4]` | #973, #986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #921 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #964, #965, #996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #966 `Al <- (Ba<=0, ID<=2, Mg<=0, Na<=0.2) [RHS<=0.4]` | #922, #967, #1000, #1015, #1023, #1024, #1027, #1028, #1029 | condizione ridondante × 9 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #945, #962, #974, #975, #1003, #1004, #1006, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #959 `Al <- (Ba<=0, ID<=5, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.4]` | #1009, #1025, #1030 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #1038 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #1062, #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #1044 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1065, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #1051 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.3]` | #1074, #1089, #1092 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #1056 `Al <- (Ba<=0, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.3]` | #1052, #1058, #1072, #1085, #1087, #1091 | condizione ridondante × 6 |
| RHS=Al, soglia 0.2 | #1120 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0.2]` | #1140, #1141, #1144, #1151 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1167 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #1168, #1172, #1174, #1180, #1189, #1190, #1193, #1202, #1203, #1204 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1175 `Si <- (Ca<=1, ID<=1, K<=0.1, Na<=0.1) [RHS<=0.6]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1205 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1219, #1220, #1221, #1228, #1230, #1233, #1235, #1239, #1240, #1241, #1242, #1246, #1249, #1250, #1251, #1252, #1253, #1254, #1255, #1268, #1269, #1277, #1279 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.5 | #1247 `Si <- (Al<=0.3, ID<=1, K<=0.1, Mg<=0.6, Na<=0.1) [RHS<=0.5]` | #1237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1366 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1584, #1618, #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1405 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #1371, #1525 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1372 `K <- (Al<=0.5, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1373, #1528, #1621, #1697, #1745, #1770 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1654 `K <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1374, #1891 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1375 `K <- (Al<=0.6, ID<=6, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1378, #1615, #1694, #1695 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1543 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1376, #1530, #1642, #1771 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1379 `K <- (Al<=0.6, ID<=6, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1619, #1699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426, #1814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1382, #1429, #1431, #1518, #1629, #1692, #1701, #1708, #1768, #1784, #1846 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #1383 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #1819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1384, #1401, #1419, #1420, #1421, #1663, #1678, #1717, #1736, #1791, #1820 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1805 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #1386, #1807, #1812 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1778, #1789, #1811, #1836 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1897 `K <- (Ca<=1, ID<=2, Na<=0.6) [RHS<=0.6]` | #1390, #1463, #1610, #1740 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1515, #1851 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1397 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #1512 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1661 `K <- (Ca<=0, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1406, #1417, #1455, #1459, #1461, #1480, #1505, #1561, #1605, #1664, #1712, #1716, #1718, #1737, #1743, #1749, #1790, #1800, #1809, #1810, #1827, #1834 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1410 `K <- (Ca<=1, ID<=3, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1408, #1546, #1828 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1411 `K <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1490 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #1412, #1493, #1666 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1440 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #1414, #1444, #1473, #1477, #1483, #1486, #1521, #1522, #1572, #1602, #1634, #1637, #1638, #1659, #1686, #1715, #1756, #1760, #1762, #1765, #1766, #1767, #1799, #1803, #1804, #1842, #1843, #1844, #1852 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1418, #1754 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422, #1425 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1424 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1707 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1430 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1432 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #1504, #1641 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1436 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #1682, #1776 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1441 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1624, #1874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1580, #1581, #1582, #1781, #1782, #1792, #1865 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1445, #1511, #1569, #1591, #1758, #1787 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1630 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1448, #1669 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1631, #1675, #1863 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1850 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #1451, #1601 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1457 `K <- (Al<=0.6, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #1731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1462 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #1494, #1830, #1892 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1560, #1727 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1600 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1469, #1485, #1534, #1571, #1759, #1797 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1470 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.6]` | #1793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1472, #1484, #1532 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1474 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.6]` | #1564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1475, #1677, #1786, #1866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1476 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #1796, #1798 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1636 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1479, #1583, #1589, #1603, #1673, #1761, #1783, #1794, #1861 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588, #1726 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1491 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.6) [RHS<=0.6]` | #1825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1495 `K <- (Al<=0.1, ID<=4, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1496, #1529, #1645 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1497 `K <- (Al<=0.6, ID<=3, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1498 `K <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #1613, #1739 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1499 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #1887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1503 `K <- (Al<=0.6, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1508 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1549, #1551, #1721, #1724, #1868 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1553, #1900 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1539 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1531, #1537, #1698, #1769 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1533 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #1853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1841 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1535 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1536 `K <- (Al<=0.2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1648, #1890 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1544 `K <- (Ca<=1, ID<=5, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1620, #1687, #1690, #1772 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1593 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #1554, #1576, #1578, #1579, #1590, #1592 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1657 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=0.6) [RHS<=0.6]` | #1556 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1562, #1706 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1817 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1565, #1667, #1705 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1567 `K <- (Al<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #1568, #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1575, #1595, #1779, #1795 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1670 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1577, #1780, #1859 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1607, #1855 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1650 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1617, #1643 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1671, #1856 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1848 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1640, #1676, #1901 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1652 `K <- (Al<=0.6, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1653 `K <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1741 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1656 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1747 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #1658, #1824, #1829 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1668 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1873 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1674, #1862 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1691 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1688, #1746 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1689 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1693 `K <- (Ca<=2, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1719 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #1729 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1788 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1723, #1725 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1831 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #1802 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1822 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #1877, #1878, #1880, #1883 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1872 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1854 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1876 `K <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1864 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1939 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1904 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #2008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1968 `K <- (Al<=0.1, ID<=4, Mg<=0.6, Na<=0.3) [RHS<=0.5]` | #1908, #1909, #1927, #1978, #1989, #2021, #2049 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1967 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #1910, #1953, #1957, #1971, #2000, #2013 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1918 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.1) [RHS<=0.5]` | #1970, #1973, #1975, #2047 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1926, #1972 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1931 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1941 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #1981, #2039 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1961 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #1950, #2012, #2019, #2034, #2035 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1991 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #2044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1992 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #2020, #2043 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1996 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #2032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #2031 `K <- (Ba<=1, ID<=3, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #2048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2056 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #2057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2065 `K <- (Al<=0.1, ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #2068, #2099, #2118, #2139, #2146, #2156 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2196 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2066, #2134, #2190 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #2192 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #2090, #2131, #2145, #2189 | condizione ridondante × 4 |
| RHS=K, soglia 0.3 | #2282 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #2201, #2202, #2228 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #2205 `K <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2221, #2283, #2294 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #2220 `K <- (Ca<=2, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2266, #2284, #2297 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #2244 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #2293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2263 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2290, #2299 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #2454 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #2311, #2331, #2442, #2445 | condizione ridondante × 4 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2449, #2459 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #2633 `Ca <- (ID<=4, Si<=0.4) [RHS<=6]` | #2659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2699 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2638 `Ca <- (Al<=0.2, K<=0.6, Si<=0.6) [RHS<=6]` | #2657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2653 `Ca <- (Al<=0.5, Na<=0, Type<=4) [RHS<=6]` | #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2668 `Ca <- (Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2676 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672, #2675 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2683 `Ca <- (Al<=0.6, Ba<=1, K<=0.3, Si<=0.6) [RHS<=6]` | #2692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2684 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.6) [RHS<=6]` | #2696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2685 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.6) [RHS<=6]` | #2695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2686 `Ca <- (K<=0.6, Na<=0.6, Si<=0.6) [RHS<=6]` | #2700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2771 `Ca <- (Al<=0, Mg<=0.6) [RHS<=5]` | #2701, #2709, #2741, #2809, #2813 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2702 `Ca <- (Al<=0.6, ID<=4, Na<=0.4) [RHS<=5]` | #2774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2804 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #2704, #2777 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2737 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #2705, #2775 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2710 `Ca <- (Al<=0.1, Na<=0.3, Si<=0.6) [RHS<=5]` | #2815 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2823 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2722 `Ca <- (Al<=0.3, K<=0, Si<=0.6) [RHS<=5]` | #2773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2796 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2723, #2724 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2726, #2781 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2750 `Ca <- (ID<=6, K<=0.1) [RHS<=5]` | #2727 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2819 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #2733 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2808 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #2738, #2793 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2740 `Ca <- (Al<=0.4, Na<=0, Type<=4) [RHS<=5]` | #2792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2776 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2760, #2825 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2799, #2827 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2788 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2802 `Ca <- (K<=0.6, Na<=0.4, Si<=0.4) [RHS<=5]` | #2828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2820 `Ca <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2929 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #2835 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2837 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.2) [RHS<=4]` | #2906 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2873 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #2844, #2853, #2917 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2845 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=4]` | #2913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2846 `Ca <- (Al<=0.1, K<=0.2, Na<=0.6, Si<=0.4) [RHS<=4]` | #2847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848, #2852, #2920 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2855 `Ca <- (Al<=0.1, Ba<=0, Na<=0.6, Si<=0.5, Type<=2) [RHS<=4]` | #2883, #2884, #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #2867 `Ca <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2925 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2924 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #2870, #2936, #2937 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2874 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #2918, #2944 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2903 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.4, Type<=1) [RHS<=4]` | #2877 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2901 `Ca <- (Al<=0.3, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2880 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2886 `Ca <- (ID<=6, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2887 `Ca <- (ID<=6, K<=0.1, Na<=0.6) [RHS<=4]` | #2889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2916, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2897 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=4) [RHS<=4]` | #2926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2907 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=4]` | #2905, #2931 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2912 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=4]` | #2928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2948 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.6, Na<=0.3) [RHS<=3]` | #2952, #3115 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2949 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2950, #3159, #3160, #3161 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #2953 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #3116, #3182 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2954 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #2963 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #2962, #3197 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2957 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3176 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #2967, #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #2966 `Ca <- (ID<=3, K<=0.6, Si<=0.3) [RHS<=3]` | #2964, #3153 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3101, #3103 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3020 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #2972, #3023, #3024, #3025, #3060, #3062, #3125, #3186 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #2973 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.2, Type<=2) [RHS<=3]` | #3077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2975 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=3]` | #2978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3109 `Ca <- (K<=0, Mg<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #2976 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2979 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #2982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3122 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #2980, #3126, #3129, #3144 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3145 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #2984, #2985, #2986, #3015, #3069 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #2987 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #3019, #3190 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3031 `Ca <- (Al<=0.1, Ba<=0, Na<=0.5, Si<=0.5, Type<=1) [RHS<=3]` | #2990 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2999 `Ca <- (K<=0.3, Na<=0.4, Si<=0.6, Type<=0) [RHS<=3]` | #3002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3003 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #3074 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3004 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3005 `Ca <- (Al<=0.6, ID<=6, K<=0.1, Na<=0.6) [RHS<=3]` | #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3010 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #3006, #3008, #3054, #3056, #3086, #3093, #3163, #3193 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #3011 `Ca <- (ID<=6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=3]` | #3102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3194 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #3012, #3013, #3105 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3014 `Ca <- (ID<=3, Na<=0.6, Si<=0.3, Type<=0) [RHS<=3]` | #3104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3042 `Ca <- (K<=0.6, Mg<=0.6, Na<=0) [RHS<=3]` | #3099, #3100, #3209, #3211 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #3043 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.1) [RHS<=3]` | #3096, #3151 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3044 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #3205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #3045 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3046, #3047 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3048 `Ca <- (Ba<=2, Mg<=0.6, Na<=0.6, Si<=0.1, Type<=4) [RHS<=3]` | #3050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3073, #3142 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3191 `Ca <- (Al<=0.2, K<=0.1, Si<=0.4, Type<=0) [RHS<=3]` | #3066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3076 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=3]` | #3078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3185 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.6) [RHS<=3]` | #3082, #3112, #3114, #3117, #3180 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3084 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #3198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3087 `Ca <- (ID<=6, Mg<=0.2, Na<=0.2) [RHS<=3]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3092 `Ca <- (Al<=0.6, ID<=6, Si<=0.3, Type<=0) [RHS<=3]` | #3162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3094 `Ca <- (Al<=0.2, ID<=6, Si<=0.5, Type<=0) [RHS<=3]` | #3164, #3165 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #3095 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #3166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3107 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3168, #3169, #3171 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3184 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=3]` | #3113 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3127 `Ca <- (Al<=0.6, Na<=0.2, Si<=0.4, Type<=0) [RHS<=3]` | #3130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3136 `Ca <- (Mg<=0.6, Na<=0.1, Si<=0.1) [RHS<=3]` | #3201, #3202 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3139 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3150 `Ca <- (Mg<=0.6, Na<=0.4, Si<=0.6, Type<=0) [RHS<=3]` | #3203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3156 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #3158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3218, #3220, #3240, #3271, #3302, #3307, #3401, #3402, #3403, #3480, #3481, #3521, #3536, #3539, #3550, #3585, #3593, #3597 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #3221 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #3532 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3222 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3223, #3225, #3263, #3326, #3327, #3332, #3361, #3362, #3363, #3364, #3414, #3426, #3446, #3492, #3494, #3495, #3496, #3497 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #3232 `Ca <- (Ba<=1, ID<=6, Mg<=0, Si<=0.3) [RHS<=2]` | #3590 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3233 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.6) [RHS<=2]` | #3301, #3368, #3589 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3241 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.3) [RHS<=2]` | #3295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3406, #3450 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3251 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #3244, #3258, #3340, #3344, #3345, #3350, #3417, #3423, #3444, #3509, #3561, #3576, #3608 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3253 `Ca <- (ID<=6, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #3298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3255 `Ca <- (ID<=6, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #3559 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3348 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #3257 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3261 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=3) [RHS<=2]` | #3273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3373 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3262, #3470 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3600 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3265, #3325, #3427 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3266, #3535 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3407 `Ca <- (Al<=0.6, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #3270, #3391, #3392 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3297 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2) [RHS<=2]` | #3272, #3393, #3476 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3275 `Ca <- (Ba<=0, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #3441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3280 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #3288, #3290, #3293, #3472 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3386 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #3283, #3285, #3286, #3289, #3389, #3460 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3456 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #3284, #3457 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3304 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #3594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3562 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3309, #3437 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3310 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3558 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3311, #3314, #3315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3375 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3312, #3564 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3543 `Ca <- (ID<=6, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #3323, #3544, #3545 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3328 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3330 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3560 `Ca <- (Al<=0.6, Mg<=0, Na<=0.6, Type<=0) [RHS<=2]` | #3333, #3431 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3334, #3384 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3335, #3533 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3346 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3433, #3435, #3442, #3443, #3553 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3369 `Ca <- (Ba<=1, ID<=6, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=2]` | #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3623 `Ca <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #3372 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3376 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=2]` | #3378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3377 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3531 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3383, #3570, #3571 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3455 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #3387, #3459, #3474 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3520 `Ca <- (Al<=0.6, ID<=1, Si<=0.4) [RHS<=2]` | #3405, #3522, #3583, #3586 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3408 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #3436, #3554 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3410 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.4) [RHS<=2]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3434 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=2]` | #3556 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3473 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #3552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3541 `Ca <- (ID<=6, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3501, #3503, #3549 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #3502 `Ca <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3504 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #3628 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3507 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3555, #3625 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3578 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=2]` | #3508, #3607, #3612 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3523 `Ca <- (K<=0.6, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #3526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3524 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=2]` | #3527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3530 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3548 `Ca <- (ID<=6, K<=0.6, Na<=0.2, Si<=0.3) [RHS<=2]` | #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3575 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3626 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3629 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3584 `Ca <- (Al<=0.2, ID<=6, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3635 `Ca <- (Al<=0.4, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3637, #3640, #3647, #3648, #3703, #3704, #3707, #3965 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3695 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3636, #3736, #3737, #3738, #3748, #3827, #4011 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3803 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #3638, #3649, #3808, #4136, #4137 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #4159 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #3639, #3644, #3698, #3714, #3735, #3740, #3742, #3747, #3796, #3830, #3832, #4000, #4010, #4117, #4164, #4196, #4198, #4209, #4211, #4212 | condizione ridondante × 20 |
| RHS=Ca, soglia 1 | #3642 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3643, #3645, #3706, #3815, #3825, #3826, #4015 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3646 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=1]` | #3846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3719, #3878, #3921, #3925, #3927, #3928, #3935, #4046, #4150, #4179, #4234, #4241, #4247, #4249, #4268, #4270 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #3651 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #3759, #3760, #3764, #3886, #3887, #3888, #3889, #3890, #3892, #3894, #3920, #3922, #4042, #4052, #4053, #4054, #4062, #4063, #4104, #4105, #4130, #4132, #4171, #4174, #4183, #4185, #4218, #4221, #4223, #4224, #4230 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3655 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #3790, #3967, #3972, #4192 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3711 `Ca <- (ID<=6, K<=0.6, Mg<=0, Si<=0.2) [RHS<=1]` | #3672, #3673, #3715, #3805, #4181 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3674, #4029, #4031 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3675 `Ca <- (ID<=5, K<=0.6, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #3981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3987 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #3686, #4103, #4106 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3696 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3949 `Ca <- (ID<=6, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3806, #3954 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3970 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #3705, #3792 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3716 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=0.6) [RHS<=1]` | #3960, #4118, #4167 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4220 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3720, #4233, #4235 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3721 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3722, #3724, #3725, #3839, #3851, #3854, #3856, #3861, #4266 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3723, #3771, #3837, #3848, #3858, #4267 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #3799 `Ca <- (Al<=0.6, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3749, #3831, #3833, #4008, #4023, #4166, #4202, #4213, #4214, #4265 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3755 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3770 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #3784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3772 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #3783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4095 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #3773, #3774 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3968 `Ca <- (Ba<=1, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3791 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3961 `Ca <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=1]` | #3793, #3963, #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #4028, #4139 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3802 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #4138, #4142, #4162 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3807 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3822 `Ca <- (Al<=0.5, ID<=6, K<=0.6, Mg<=0.1, Si<=0.3) [RHS<=1]` | #3810, #3812 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3824 `Ca <- (Al<=0.5, ID<=5, K<=0.2, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3811, #3814, #3817, #3819, #3821, #3823 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3818 `Ca <- (Al<=0.3, ID<=6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4019 `Ca <- (ID<=6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3820, #3829 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3835 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3863, #3864, #3913, #3915, #4278 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3874 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3836, #3869, #3880, #4069, #4070, #4176, #4178, #4274 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891, #4226, #4237 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3884 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3842 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #3843, #3872, #3882, #4044, #4271 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3845 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #4153, #4222, #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3847 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #4154, #4219 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #3866, #3876, #4057, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3855, #3868, #3937, #3938, #3942, #4049, #4066, #4272 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4172 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3862 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #3912 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3865 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.4, Si<=0.5) [RHS<=1]` | #3914 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3867 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #3916, #4182, #4184, #4217 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4244 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3875, #4048 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4275 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3893, #3895, #4276 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3908, #4147, #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3948 `Ca <- (ID<=6, K<=0.6, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=1]` | #3957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3950 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3951 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4030 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3952 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3953 `Ca <- (ID<=6, K<=0.3, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3955 `Ca <- (ID<=6, K<=0.3, Mg<=0.6, Na<=0.6, Si<=0.1) [RHS<=1]` | #3969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4021 `Ca <- (ID<=2, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=1]` | #4022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4250 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.1, Si<=0.3) [RHS<=1]` | #4050 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4119 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #4163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4152 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1]` | #4225, #4227 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4269 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Si<=0.1, Type<=1) [RHS<=1]` | #4177 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4205 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #4210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4239 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #4258 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4242 `Ca <- (Al<=0.1, Mg<=0.6, Na<=0.5, Si<=0.2) [RHS<=1]` | #4245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4332 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #4283, #4286, #4309, #4333, #4357, #4364, #4370, #4373, #4376, #4379, #4380, #4382, #4384, #4385, #4389, #4392, #4394, #4395, #4396, #4405, #4406, #4412, #4414, #4429, #4433, #4439, #4446, #4450, #4456, #4466, #4467, #4468, #4475, #4476, #4477, #4482, #4483, #4491, #4492, #4527, #4528, #4530, #4608, #4615, #4627 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 0 | #4374 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4447, #4448, #4449, #4603, #4617, #4618 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4465 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4440, #4445, #4473, #4602, #4606, #4610, #4620, #4623, #4624 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4646 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #4509, #4511, #4513, #4553, #4647 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4537 `Ca <- (Al<=0.1, K<=0, Mg<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0]` | #4546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4539 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #4558, #4565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4621 `Ca <- (ID<=3, K<=0.5, Mg<=0.2, Na<=0.2, Si<=0.2) [RHS<=0]` | #4625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4680 `Ba <- (Type<=6) [RHS<=3]` | #4674, #4676, #4677, #4678 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4682 `Ba <- (Ca<=0, Si<=0.6) [RHS<=2]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4684 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4737, #4754, #4783, #4793, #4811 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4716 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #4687, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4745 `Ba <- (Mg<=0.6, Na<=0.1, Type<=4) [RHS<=2]` | #4690, #4702 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4691, #4694, #4743 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692, #4782 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4695 `Ba <- (Al<=0.2, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4697 `Ba <- (K<=0, Mg<=0.6) [RHS<=2]` | #4741, #4763 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4717, #4736, #4758 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #4703 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4718, #4733 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735, #4805 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4705, #4734, #4781, #4809 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4707, #4732, #4759, #4761, #4764, #4766, #4772, #4774, #4799 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4710 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4788 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4711, #4806, #4807 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4779 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4713 `Ba <- (Al<=0.6, Si<=0.4, Type<=0) [RHS<=2]` | #4822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4714 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #4727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4728, #4751 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4722 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #4756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4726 `Ba <- (Al<=0.6, ID<=6, Si<=0.6) [RHS<=2]` | #4765, #4790 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4738 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.6) [RHS<=2]` | #4773 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4740 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #4744, #4777, #4778 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4792 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4742, #4755, #4780 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4757 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4785, #4786 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4795 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #4798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4994, #5043 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4852, #4860, #4871, #4896, #4915, #4924, #4944, #4950, #4951, #4962, #4964, #4966, #5028, #5035, #5036, #5037, #5039, #5040, #5041, #5060, #5061 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4886, #4900 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4833 `Ba <- (Ca<=1, ID<=6, K<=0.6, Na<=0.4) [RHS<=1]` | #4842, #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4837, #5029, #5047 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4839 `Ba <- (Al<=0.6, Na<=0.1, Si<=0.4) [RHS<=1]` | #5051 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4845 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #4848, #4935, #5014, #5025, #5044, #5071 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4846 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #5015, #5021, #5045 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4888, #4903, #5019, #5046, #5087 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879, #4923, #4997 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4861 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #4853, #4862, #4917, #4945, #4952, #5059 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #4980 `Ba <- (Al<=0.1, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=1]` | #4854, #4855 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4894, #4948, #4983, #5055 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4892 `Ba <- (Ca<=2, K<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4857, #4947, #4974 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4863 `Ba <- (K<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4864, #4919, #4920 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865, #4969, #4996, #4998 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4866, #4899, #4906 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #4990, #5073, #5088 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4887, #4957 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4925 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #4889, #5023, #5024, #5070, #5072, #5089 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4958, #4963, #5056 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4897 `Ba <- (Ca<=1, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=1]` | #4960, #4972, #4973, #5034 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4977, #4978, #4979, #4981, #5018, #5080 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5017, #5031 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4905 `Ba <- (ID<=6, K<=0.1, Mg<=0.6) [RHS<=1]` | #4926, #5065 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5082 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #4918 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5074 `Ba <- (Al<=0.6, Ca<=3, ID<=4, Na<=0.5) [RHS<=1]` | #4921, #5075, #5076 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #4927 `Ba <- (Ca<=4, ID<=6, K<=0) [RHS<=1]` | #5064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4928 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #5038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #4942, #5077, #5085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4940 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5083, #5084 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4941 `Ba <- (Al<=0.1, ID<=4, Na<=0.6, Type<=0) [RHS<=1]` | #5078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #4946, #5008, #5009 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4971 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #4959, #5032, #5033 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967, #4999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4968 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4975 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #5005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #5012, #5069 | sbilanciata × 2 |
| RHS=Ba, soglia 0 | #5092 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #5172, #5177, #5256, #5262 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #5094 `Ba <- (Al<=0.3, ID<=6, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5135, #5146, #5169, #5248 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #5097 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #5099, #5139, #5222, #5230 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #5105 `Ba <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #5215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5106 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #5158 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5116 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #5197 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5243 `Ba <- (Al<=0.1, ID<=6, K<=0) [RHS<=0]` | #5123, #5142, #5152 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5124 `Ba <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.1) [RHS<=0]` | #5213 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5218 `Ba <- (Al<=0.3, ID<=2, K<=0.6, Si<=0.1) [RHS<=0]` | #5137, #5144, #5145, #5147, #5167, #5168, #5207, #5208, #5209, #5258, #5259, #5271 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5138 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #5212 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5141 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5156, #5157, #5182, #5183, #5272 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #5154 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5261 `Ba <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5284 `Fe <- (Type<=6) [RHS<=1]` | #5278, #5280, #5281, #5282 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5320 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #5286, #5289, #5352, #5409, #5421, #5432 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5287, #5353, #5422 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5288 `Fe <- (Al<=0.6, ID<=5, Na<=0.3) [RHS<=0]` | #5359, #5431 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #5291 `Fe <- (Al<=0.6, Na<=0.4, Si<=0.4) [RHS<=0]` | #5386, #5433 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5293 `Fe <- (Al<=0.4, Na<=0.6, Si<=0.4) [RHS<=0]` | #5292, #5337, #5364, #5368, #5385, #5391, #5425 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #5294, #5331 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5307 `Fe <- (Al<=0.2, Ca<=1, Na<=0.6) [RHS<=0]` | #5296, #5312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5298 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #5308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #5299, #5330 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5372 `Fe <- (Mg<=0.1, Si<=0.6) [RHS<=0]` | #5300, #5351, #5406 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5367, #5387, #5435 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5302 `Fe <- (Mg<=0.6, Si<=0.1, Type<=2) [RHS<=0]` | #5395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5396 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #5303, #5316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5304 `Fe <- (ID<=6, K<=0.3, Si<=0.6) [RHS<=0]` | #5333, #5354, #5365, #5376, #5393, #5394, #5407 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305, #5398 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5410 `Fe <- (Al<=0.6, ID<=1) [RHS<=0]` | #5306, #5309 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5415 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #5311 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5313 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #5329, #5336, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5325 `Fe <- (Na<=0.4, Si<=0.1) [RHS<=0]` | #5317, #5332, #5338 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5321, #5358, #5374, #5378, #5430 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5423 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #5322, #5405 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5323, #5343, #5382, #5390, #5404 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #5327 `Fe <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5345, #5356 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5346 `Fe <- (ID<=6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5334, #5380 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5348 `Fe <- (Ca<=1, ID<=6, Mg<=0.5) [RHS<=0]` | #5341, #5347, #5360, #5383, #5392 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5424 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #5344, #5362, #5366, #5370, #5388 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #5349 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #5381, #5420 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5350 `Fe <- (Al<=0, Mg<=0.6) [RHS<=0]` | #5437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #5355 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5369 `Fe <- (Ca<=2, Na<=0.6, Si<=0.4, Type<=1) [RHS<=0]` | #5371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5375 `Fe <- (Ca<=2, ID<=4, K<=0.6) [RHS<=0]` | #5379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5426 `Fe <- (ID<=6, Na<=0.4, Si<=0.6) [RHS<=0]` | #5377 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5428 `Fe <- (K<=0, Si<=0.6) [RHS<=0]` | #5389 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5411 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #5412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5429 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #5434 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #5446 `Type <- (Fe<=6) [RHS<=6]` | #5442, #5445, #5447 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #5449 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5451, #5457 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #5459 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5473, #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #5508 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #5534 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5558 `Type <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5553, #5565, #5591 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5559 `Type <- (ID<=6, K<=0.6, Na<=0.5) [RHS<=1]` | #5555, #5566, #5592 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #5556 `Type <- (Al<=0.6, Ca<=1, ID<=3) [RHS<=1]` | #5571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5562 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #5579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5568 `Type <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5585, #5595 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5577 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #5581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5590 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #5580 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5586 `Type <- (Al<=0.6, ID<=6, Si<=0.4) [RHS<=1]` | #5594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5603 `Type <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=0]` | #5599, #5616, #5633, #5747 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #5602 `Type <- (ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0]` | #5621, #5634, #5751 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5606 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #5619, #5630, #5638, #5678, #5749, #5755 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5672 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #5607, #5620, #5670, #5679, #5750 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #5624 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #5610, #5675, #5691, #5692, #5708, #5722, #5723, #5725, #5738 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5611, #5612, #5702 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5745 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #5614 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5617 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #5748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5618 `Type <- (ID<=2, K<=0, Na<=0.6) [RHS<=0]` | #5643, #5648 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5681 `Type <- (ID<=1, Na<=0.6, Si<=0.6) [RHS<=0]` | #5623, #5703 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5627 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5636, #5650, #5657, #5662, #5715, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5629, #5637, #5642, #5655, #5677, #5690, #5761 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5639 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #5664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5697, #5721, #5732 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5651 `Type <- (ID<=6, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0]` | #5652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5653 `Type <- (ID<=4, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5724 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #5659 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5665 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5728 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #5674 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5726 `Type <- (Al<=0.6, ID<=2, K<=0) [RHS<=0]` | #5739 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5733 `Type <- (Al<=0.6, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #5734, #5735, #5740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #5736 `Type <- (Al<=0.6, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #5741, #5742 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #5752 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5753 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5444 | `Type <- (K<=0.6) [RHS<=6]` | 1053 |
| 5446 | `Type <- (Fe<=6) [RHS<=6]` | 1407 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 73.89%; il minimo è 73.89%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3994 regole riduce il termine quadratico di circa **2.1 volte** ((5763/3994)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 2833 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_1/soglia_6/rfd_potate_glass_43_1_soglia_6.csv`
