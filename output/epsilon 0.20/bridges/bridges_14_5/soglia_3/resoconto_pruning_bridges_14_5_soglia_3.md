# Potatura semantica delle RFD — bridges_14_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_14_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1776 |
| RFD rimosse | 54 |
| Riduzione | 3.0% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1776 |
| Cluster con più di una RFD | 18 |
| Cluster da una sola RFD | 1758 |
| RFD con donor set vuoto (non fuse) | 1735 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.06x |

## Lettura del risultato

La riduzione è 3.0% (54 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 18 cluster fusi la copertura reciproca minima è 1.0000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 2 regole; rappresentante scelta: #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 810 | `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | 5 | 2 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 872 | `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | 4 | 2 | 0.0000 | 0.0000 | **rappresentante** |

La regola #810 ha 5 attributi LHS contro 4 di #872, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #259 `LOCATION <- (LENGTH<=0, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=3]` | #261, #267, #279 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #758 `CLEAR-G <- (LOCATION<=0, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #823, #873, #881, #882, #884 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #794 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, TYPE<=3) [RHS<=0]` | #802, #822, #840, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #810 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1077 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3) [RHS<=3]` | #1075, #1093 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1216 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #1151, #1180, #1227 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1201 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1185, #1208, #1214 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1191 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=20, RIVER<=3, SPAN<=3) [RHS<=0]` | #1199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1381 `REL-L <- (ERECTED<=3, LOCATION<=1) [RHS<=2]` | #1348, #1404 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1380 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1349, #1397 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1369 `REL-L <- (ERECTED<=3, LOCATION<=3, T-OR-D<=3) [RHS<=2]` | #1401 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1475 `REL-L <- (ERECTED<=3, LOCATION<=1, TYPE<=3) [RHS<=1]` | #1438, #1462 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611, #1612 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #1773 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #1651, #1652, #1664, #1671, #1674, #1688, #1710, #1725, #1726, #1740, #1746, #1756, #1766, #1767, #1799, #1802, #1825 | condizione ridondante × 17 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 33 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 37 |

Copertura: Cov(A→B) = 69.70%, Cov(B→A) = 62.16%; il minimo è 62.16%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1776 regole riduce il termine quadratico di circa **1.1 volte** ((1830/1776)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1735 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_5/soglia_3/rfd_potate_bridges_14_5_soglia_3.csv`
