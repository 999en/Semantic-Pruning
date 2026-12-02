# Potatura semantica delle RFD — bridges_14_3, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_14_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1785 |
| RFD rimosse | 45 |
| Riduzione | 2.5% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1785 |
| Cluster con più di una RFD | 16 |
| Cluster da una sola RFD | 1769 |
| RFD con donor set vuoto (non fuse) | 1755 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.05x |

## Lettura del risultato

La riduzione è 2.5% (45 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 16 cluster fusi la copertura reciproca minima è 1.0000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=0. Cluster di 7 regole; rappresentante scelta: #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1108 | `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | 3 | 2 | 0.0000 | 0.0000 | **rappresentante** |
| 1124 | `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | 3 | 2 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1200 | `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, RIVER<=3, SPAN<=3) [RHS<=0]` | 5 | 2 | 0.0000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |

La regola #1200 ha 5 attributi LHS contro 3 di #1108, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LANES, soglia 0 | #652 `LANES <- (ID<=1, LENGTH<=0, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #656 `LANES <- (CLEAR-G<=3, ERECTED<=3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #690 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #837 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #793 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #829, #839, #893 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #1081 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1092 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1084 `MATERIAL <- (ERECTED<=3, ID<=1, LOCATION<=1, PURPOSE<=3) [RHS<=3]` | #1086, #1089, #1090, #1091 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #1085 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, SPAN<=3) [RHS<=3]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1162 `MATERIAL <- (ERECTED<=0, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #1105, #1106, #1113, #1120, #1127, #1139, #1143, #1145, #1152, #1153, #1160, #1196, #1197, #1206, #1217 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1124, #1125, #1147, #1154, #1200, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1151 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1129, #1214 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1404 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1348, #1401 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1417, #1453 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 18 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 22 |

Copertura: Cov(A→B) = 72.22%, Cov(B→A) = 59.09%; il minimo è 59.09%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1785 regole riduce il termine quadratico di circa **1.1 volte** ((1830/1785)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1755 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_3/soglia_3/rfd_potate_bridges_14_3_soglia_3.csv`
