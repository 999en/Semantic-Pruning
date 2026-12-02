# Potatura semantica delle RFD — restaurant_2074_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_restaurant.csv`
- Dataset: `restaurant_2074_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 25 |
| RFD dopo il pruning | 23 |
| RFD rimosse | 2 |
| Riduzione | 8.0% |
| Gruppi (RHS, soglia RHS) | 8 |
| Cluster totali | 23 |
| Cluster con più di una RFD | 1 |
| Cluster da una sola RFD | 22 |
| RFD con donor set vuoto (non fuse) | 18 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.18x |

## Lettura del risultato

La riduzione è 8.0% (2 regole su 25). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Nessun cluster con una regola a LHS più lungo: non c'è un esempio del Criterio 1.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 3 regole; rappresentante scelta: #21 `class <- (name<=3, phone<=2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 21 | `class <- (name<=3, phone<=2) [RHS<=0]` | 2 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 22 | `class <- (name<=2, phone<=3) [RHS<=0]` | 2 | 5 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 23 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 27 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #21 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: #23; il più sbilanciato è #23 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=class, soglia 0 | #21 `class <- (name<=3, phone<=2) [RHS<=0]` | #22, #23 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=class, soglia RHS=0) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 21 | `class <- (name<=3, phone<=2) [RHS<=0]` | 5 |
| 24 | `class <- (city<=3, name<=0) [RHS<=0]` | 4 |

Copertura: Cov(A→B) = 33.33%, Cov(B→A) = 100.00%; il minimo è 33.33%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 25 a 23 regole riduce il termine quadratico di circa **1.2 volte** ((25/23)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 18 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_4/soglia_3/rfd_potate_restaurant_2074_4_soglia_3.csv`
