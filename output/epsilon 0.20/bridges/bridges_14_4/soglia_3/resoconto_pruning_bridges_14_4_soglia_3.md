# Potatura semantica delle RFD — bridges_14_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_14_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1757 |
| RFD rimosse | 73 |
| Riduzione | 4.0% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1757 |
| Cluster con più di una RFD | 23 |
| Cluster da una sola RFD | 1734 |
| RFD con donor set vuoto (non fuse) | 1716 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.08x |

## Lettura del risultato

La riduzione è 4.0% (73 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 23 cluster fusi la copertura reciproca minima è 0.8333, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 2 regole; rappresentante scelta: #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 403 | `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | 5 | 2 | 0.0000 | 0.0000 | **rappresentante** |
| 510 | `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=3, REL-L<=3, SPAN<=3) [RHS<=0]` | 6 | 2 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #510 ha 6 attributi LHS contro 5 di #403, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #394 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #368, #376, #379, #400, #401, #440, #454, #483, #487, #503 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #510 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #752 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #789, #813, #817, #878 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #903 `CLEAR-G <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #753, #768, #772, #781, #784, #785, #790, #792, #795, #798, #805, #808, #816, #820, #836, #846, #848, #856, #862, #867, #868, #869, #871, #880, #894, #895 | condizione ridondante × 26 |
| RHS=CLEAR-G, soglia 0 | #761 `CLEAR-G <- (ID<=1, LENGTH<=30, RIVER<=3, SPAN<=3) [RHS<=0]` | #854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #794 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, TYPE<=3) [RHS<=0]` | #764, #802, #840, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #787 `CLEAR-G <- (LENGTH<=30, LOCATION<=1, MATERIAL<=3) [RHS<=0]` | #788, #803, #852, #879 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #847 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, RIVER<=3, SPAN<=3) [RHS<=0]` | #875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #855 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #882 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1070 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30) [RHS<=3]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1097 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=3]` | #1074 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1076 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=1) [RHS<=3]` | #1075, #1093 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1111 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=3) [RHS<=0]` | #1227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1131 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=20, PURPOSE<=3) [RHS<=0]` | #1178 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1151 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1208 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1201 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1184, #1185, #1214 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1191 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=20, RIVER<=3, SPAN<=3) [RHS<=0]` | #1199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383, #1384 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611, #1612 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 17 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 20 |

Copertura: Cov(A→B) = 70.59%, Cov(B→A) = 60.00%; il minimo è 60.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1757 regole riduce il termine quadratico di circa **1.1 volte** ((1830/1757)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1716 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_4/soglia_3/rfd_potate_bridges_14_4_soglia_3.csv`
