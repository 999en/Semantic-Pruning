# Potatura semantica delle RFD — bridges_28_1, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_28_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1732 |
| RFD rimosse | 98 |
| Riduzione | 5.4% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1732 |
| Cluster con più di una RFD | 29 |
| Cluster da una sola RFD | 1703 |
| RFD con donor set vuoto (non fuse) | 1681 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.12x |

## Lettura del risultato

La riduzione è 5.4% (98 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 29 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #443 `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 418 | `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1, RIVER<=3) [RHS<=0]` | 5 | 5 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 443 | `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1) [RHS<=0]` | 4 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 498 | `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | 4 | 5 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #418 ha 5 attributi LHS contro 4 di #443, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #443 `PURPOSE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=1) [RHS<=0]` | #367, #393, #418, #494, #498 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #502 `PURPOSE <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #369, #372, #377, #380, #389, #404, #405, #406, #454, #458, #462, #476, #478, #479, #480, #499, #510 | condizione ridondante × 17 |
| RHS=PURPOSE, soglia 0 | #391 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, SPAN<=3) [RHS<=0]` | #374, #433, #435, #453, #457 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #396 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #375, #386, #415, #420, #459, #470 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #450 `PURPOSE <- (LANES<=0.3, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #382, #431, #448, #452, #460, #461, #466, #471, #473, #486, #497, #507 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390, #442, #456, #484 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #388 `PURPOSE <- (LANES<=0.3, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #463, #474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #472 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #395, #403, #449, #492 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #410 `PURPOSE <- (LANES<=0.3, LENGTH<=10, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #426, #477 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #495 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #412, #432 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #413 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #414 `PURPOSE <- (CLEAR-G<=3, ERECTED<=1, LANES<=0.3, LOCATION<=3, REL-L<=0) [RHS<=0]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #417 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #419, #423, #444, #467, #490, #496 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #703 `LANES <- (CLEAR-G<=3, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #665 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #755, #818, #841, #842 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #817 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=3) [RHS<=0]` | #858, #886 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #823 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #881, #882 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1077 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3) [RHS<=3]` | #1069 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1087 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, SPAN<=3) [RHS<=3]` | #1085, #1101 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #1089 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=3]` | #1086 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1135, #1162, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1111 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=3) [RHS<=0]` | #1122, #1158, #1180, #1227 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1120 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, SPAN<=3) [RHS<=0]` | #1200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1230 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #1131, #1132, #1174, #1229 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #1201 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1214 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1345 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 18 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 19 |

Copertura: Cov(A→B) = 70.59%, Cov(B→A) = 63.16%; il minimo è 63.16%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1732 regole riduce il termine quadratico di circa **1.1 volte** ((1830/1732)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1681 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_1/soglia_3/rfd_potate_bridges_28_1_soglia_3.csv`
