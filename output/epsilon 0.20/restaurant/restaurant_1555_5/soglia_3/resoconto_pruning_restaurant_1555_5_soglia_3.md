# Potatura semantica delle RFD — restaurant_1555_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_restaurant.csv`
- Dataset: `restaurant_1555_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 25 |
| RFD dopo il pruning | 22 |
| RFD rimosse | 3 |
| Riduzione | 12.0% |
| Gruppi (RHS, soglia RHS) | 8 |
| Cluster totali | 22 |
| Cluster con più di una RFD | 2 |
| Cluster da una sola RFD | 20 |
| RFD con donor set vuoto (non fuse) | 15 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.29x |

## Lettura del risultato

La riduzione è 12.0% (3 regole su 25). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2 cluster fusi la copertura reciproca minima è 1.0000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Nessun cluster con una regola a LHS più lungo: non c'è un esempio del Criterio 1.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=class, soglia 1 | #18 `class <- (addr<=2, phone<=1, type<=3) [RHS<=1]` | #19 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #21 `class <- (name<=3, phone<=2) [RHS<=0]` | #22, #24 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=class, soglia RHS=0) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 21 | `class <- (name<=3, phone<=2) [RHS<=0]` | 12 |
| 23 | `class <- (addr<=3, name<=3) [RHS<=0]` | 27 |

Copertura: Cov(A→B) = 75.00%, Cov(B→A) = 100.00%; il minimo è 75.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 25 a 22 regole riduce il termine quadratico di circa **1.3 volte** ((25/22)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 15 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1555_5/soglia_3/rfd_potate_restaurant_1555_5_soglia_3.csv`
