# Potatura semantica delle RFD — restaurant_2074_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_restaurant.csv`
- Dataset: `restaurant_2074_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 25 |
| RFD dopo il pruning | 16 |
| RFD rimosse | 9 |
| Riduzione | 36.0% |
| Gruppi (RHS, soglia RHS) | 8 |
| Cluster totali | 16 |
| Cluster con più di una RFD | 4 |
| Cluster da una sola RFD | 12 |
| RFD con donor set vuoto (non fuse) | 8 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.44x |

## Lettura del risultato

La riduzione è 36.0% (9 regole su 25). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 4 cluster fusi la copertura reciproca minima è 1.0000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=1. Cluster di 5 regole; rappresentante scelta: #9 `phone <- (city<=3, name<=0, type<=3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 9 | `phone <- (city<=3, name<=0, type<=3) [RHS<=1]` | 3 | 1 | 0.0000 | 0.0000 | **rappresentante** |
| 11 | `phone <- (city<=3, class<=0, type<=3) [RHS<=1]` | 3 | 1 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 13 | `phone <- (city<=3, class<=3, name<=3, type<=1) [RHS<=1]` | 4 | 1 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #13 ha 4 attributi LHS contro 3 di #9, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=phone, soglia 2 | #3 `phone <- (class<=0, type<=3) [RHS<=2]` | #5, #6, #7 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #9 `phone <- (city<=3, name<=0, type<=3) [RHS<=1]` | #8, #11, #13, #14 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #10 `phone <- (addr<=0, city<=3, name<=0) [RHS<=1]` | #12 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #21 `class <- (name<=3, phone<=2) [RHS<=0]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=class, soglia RHS=0) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 21 | `class <- (name<=3, phone<=2) [RHS<=0]` | 7 |
| 23 | `class <- (addr<=3, name<=3) [RHS<=0]` | 28 |

Copertura: Cov(A→B) = 14.29%, Cov(B→A) = 100.00%; il minimo è 14.29%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 25 a 16 regole riduce il termine quadratico di circa **2.4 volte** ((25/16)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 8 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_5/soglia_3/rfd_potate_restaurant_2074_5_soglia_3.csv`
