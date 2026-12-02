# Potatura semantica delle RFD — bridges_28_3, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_28_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1632 |
| RFD rimosse | 198 |
| Riduzione | 10.8% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1632 |
| Cluster con più di una RFD | 56 |
| Cluster da una sola RFD | 1576 |
| RFD con donor set vuoto (non fuse) | 1543 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.26x |

## Lettura del risultato

La riduzione è 10.8% (198 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 56 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 3 regole; rappresentante scelta: #886 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 858 | `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=3, SPAN<=3, T-OR-D<=3) [RHS<=0]` | 5 | 6 | 0.1667 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 886 | `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]` | 4 | 6 | 0.1667 | 0.0000 | **rappresentante** |

La regola #858 ha 5 attributi LHS contro 4 di #886, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 3 regole; rappresentante scelta: #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 753 | `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | 4 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 841 | `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | 4 | 5 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #753 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #841 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #400 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2) [RHS<=0]` | #376, #403, #510 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #387 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=0.3, MATERIAL<=3) [RHS<=0]` | #506 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #413 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #436 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #903 `CLEAR-G <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #752, #766, #779, #784, #798, #809, #811, #829, #831, #839, #864, #901 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #755, #841 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #754 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=2, RIVER<=3, SPAN<=3) [RHS<=0]` | #783 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #771 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #756, #760, #761, #763, #768, #773, #777, #781, #785, #790, #792, #795, #797, #801, #804, #805, #814, #827, #833, #848, #852, #854, #856, #859, #863, #866, #867, #868, #869, #877, #890, #895, #900 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #758 `CLEAR-G <- (LOCATION<=0, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #806 `CLEAR-G <- (LENGTH<=20, PURPOSE<=3, REL-L<=0, RIVER<=3) [RHS<=0]` | #759, #819, #824, #825, #832, #857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #840 `CLEAR-G <- (ID<=1, LANES<=0.3, LOCATION<=1, REL-L<=0) [RHS<=0]` | #764, #786, #821, #883 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #772 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, REL-L<=1) [RHS<=0]` | #765, #782, #789, #808, #813, #835, #845, #862, #878, #885 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #769 `CLEAR-G <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #770 `CLEAR-G <- (LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=0]` | #787, #810, #879 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #776 `CLEAR-G <- (LENGTH<=30, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #774, #780, #791, #816, #820, #849, #865, #880, #894 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #793 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #803, #853 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #860 `CLEAR-G <- (LENGTH<=30, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #812, #834, #836, #837, #844, #846, #871, #888 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #818 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #815 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #817 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=3) [RHS<=0]` | #874 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #823 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #881, #882 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #843 `CLEAR-G <- (ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=3, T-OR-D<=3) [RHS<=0]` | #897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #847 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, RIVER<=3, SPAN<=3) [RHS<=0]` | #855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #886 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]` | #858, #875 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #884 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #904 `T-OR-D <- (CLEAR-G<=3, ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #907 `T-OR-D <- (CLEAR-G<=3, ID<=1, LENGTH<=10) [RHS<=0]` | #975, #986, #1016 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #917, #1002 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #916 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #982 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1008 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=3) [RHS<=0]` | #924, #950, #961, #999, #1010, #1011, #1013, #1038 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #931 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #927, #951, #952, #962, #1003, #1032, #1036, #1037, #1063 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #967 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #928, #937, #942, #943, #978, #993, #994, #995, #1019, #1028 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #933 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #1034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #974 `T-OR-D <- (ERECTED<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #935, #955, #1031 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #953 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #946 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #958 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #1029, #1041 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #960 `T-OR-D <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #1035 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #970 `T-OR-D <- (ERECTED<=3, REL-L<=0, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #1018 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1039 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #972, #996 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #977 `T-OR-D <- (ERECTED<=1, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1030 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #997 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #1040 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1059 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #998 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1046 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.3, REL-L<=0, TYPE<=3) [RHS<=0]` | #1007 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1015 `T-OR-D <- (LENGTH<=0, TYPE<=3) [RHS<=0]` | #1047 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1364 `REL-L <- (LANES<=0.3, LOCATION<=0, MATERIAL<=3) [RHS<=2]` | #1344, #1383 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1347 `REL-L <- (CLEAR-G<=3, LENGTH<=10, RIVER<=3) [RHS<=2]` | #1360, #1361, #1378 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1348 `REL-L <- (ERECTED<=3, ID<=1, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1349, #1396, #1400 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1351 `REL-L <- (ERECTED<=3, MATERIAL<=3, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | #1401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1368, #1375, #1385 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #1403 `REL-L <- (ERECTED<=3, LOCATION<=3, SPAN<=3) [RHS<=2]` | #1355, #1380 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1369 `REL-L <- (ERECTED<=3, LOCATION<=3, T-OR-D<=3) [RHS<=2]` | #1397, #1407 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1412 `REL-L <- (ERECTED<=3, SPAN<=3, TYPE<=3) [RHS<=2]` | #1392, #1408 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1404 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1438 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=1]` | #1422, #1424, #1444, #1447, #1455, #1458, #1459, #1461, #1466, #1467, #1470, #1483, #1486, #1500 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611, #1612 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #1823 `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, REL-L<=1, RIVER<=3) [RHS<=0]` | #1672, #1673, #1749 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 22 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 20 |

Copertura: Cov(A→B) = 66.67%, Cov(B→A) = 52.63%; il minimo è 52.63%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1632 regole riduce il termine quadratico di circa **1.3 volte** ((1830/1632)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1543 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_3/soglia_3/rfd_potate_bridges_28_3_soglia_3.csv`
