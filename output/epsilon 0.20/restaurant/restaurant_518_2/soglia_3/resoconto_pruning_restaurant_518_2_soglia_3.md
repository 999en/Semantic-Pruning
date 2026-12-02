# Potatura semantica delle RFD — restaurant_518_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_restaurant.csv`
- Dataset: `restaurant_518_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 25 |
| RFD dopo il pruning | 18 |
| RFD rimosse | 7 |
| Riduzione | 28.0% |
| Gruppi (RHS, soglia RHS) | 8 |
| Cluster totali | 18 |
| Cluster con più di una RFD | 4 |
| Cluster da una sola RFD | 14 |
| RFD con donor set vuoto (non fuse) | 11 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.93x |

## Lettura del risultato

La riduzione è 28.0% (7 regole su 25). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 4 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=1. Cluster di 3 regole; rappresentante scelta: #9 `phone <- (city<=3, name<=0, type<=3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 9 | `phone <- (city<=3, name<=0, type<=3) [RHS<=1]` | 3 | 1 | 0.0000 | 0.0000 | **rappresentante** |
| 10 | `phone <- (addr<=0, city<=3, name<=0) [RHS<=1]` | 3 | 3 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 14 | `phone <- (addr<=3, city<=3, name<=3, type<=3) [RHS<=1]` | 4 | 1 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #14 ha 4 attributi LHS contro 3 di #9, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #21 `class <- (name<=3, phone<=2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 21 | `class <- (name<=3, phone<=2) [RHS<=0]` | 2 | 10 | 0.2429 | 0.0000 | **rappresentante** |
| 22 | `class <- (name<=2, phone<=3) [RHS<=0]` | 2 | 10 | 0.2429 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 23 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 13 | 0.4000 | 0.1000 | sbilanciata (somma distanze 0.4000 contro 0.2429) |
| 24 | `class <- (city<=3, name<=0) [RHS<=0]` | 2 | 8 | 0.4857 | 0.1429 | sbilanciata (somma distanze 0.4857 contro 0.2429) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #21 ha la somma di distanze minima (0.2429). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #24 (0.4857). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=phone, soglia 2 | #3 `phone <- (class<=0, type<=3) [RHS<=2]` | #5 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #9 `phone <- (city<=3, name<=0, type<=3) [RHS<=1]` | #10, #14 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 1 | #18 `class <- (addr<=2, phone<=1, type<=3) [RHS<=1]` | #19 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #21 `class <- (name<=3, phone<=2) [RHS<=0]` | #22, #23, #24 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=class, soglia RHS=0) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 20 | `class <- (name<=3, phone<=3, type<=3) [RHS<=0]` | 2 |
| 21 | `class <- (name<=3, phone<=2) [RHS<=0]` | 10 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 25.00%; il minimo è 25.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 25 a 18 regole riduce il termine quadratico di circa **1.9 volte** ((25/18)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 11 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_2/soglia_3/rfd_potate_restaurant_518_2_soglia_3.csv`
