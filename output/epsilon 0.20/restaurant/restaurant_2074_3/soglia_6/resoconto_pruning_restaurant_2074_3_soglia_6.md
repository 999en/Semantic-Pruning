# Potatura semantica delle RFD — restaurant_2074_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_2074_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 124 |
| RFD dopo il pruning | 84 |
| RFD rimosse | 40 |
| Riduzione | 32.3% |
| Gruppi (RHS, soglia RHS) | 15 |
| Cluster totali | 84 |
| Cluster con più di una RFD | 16 |
| Cluster da una sola RFD | 68 |
| RFD con donor set vuoto (non fuse) | 47 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.18x |

## Lettura del risultato

La riduzione è 32.3% (40 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 16 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=6. Cluster di 2 regole; rappresentante scelta: #29 `phone <- (addr<=2, name<=4) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 29 | `phone <- (addr<=2, name<=4) [RHS<=6]` | 2 | 22 | 0.0000 | 0.0000 | **rappresentante** |
| 32 | `phone <- (addr<=2, class<=6, name<=6) [RHS<=6]` | 3 | 9 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #32 ha 3 attributi LHS contro 2 di #29, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=4. Cluster di 4 regole; rappresentante scelta: #53 `phone <- (city<=4, class<=0) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 53 | `phone <- (city<=4, class<=0) [RHS<=4]` | 2 | 1 | 0.0000 | 0.0000 | **rappresentante** |
| 54 | `phone <- (addr<=3, name<=3) [RHS<=4]` | 2 | 20 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |
| 58 | `phone <- (addr<=6, class<=0) [RHS<=4]` | 2 | 10 | 0.4000 | 0.0000 | sbilanciata (somma distanze 0.4000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #53 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #58 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #7 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #19 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #10 `city <- (class<=6, name<=2, type<=5) [RHS<=5]` | #11, #12 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #14 `city <- (addr<=6, class<=1, type<=5) [RHS<=5]` | #15 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #31 `phone <- (addr<=1, class<=4) [RHS<=6]` | #25 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #29 `phone <- (addr<=2, name<=4) [RHS<=6]` | #32 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #51 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | #35, #37, #38, #40, #41 | condizione ridondante × 5 |
| RHS=phone, soglia 5 | #49 `phone <- (addr<=2, class<=6, name<=5) [RHS<=5]` | #39, #50 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #43, #46 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #53 `phone <- (city<=4, class<=0) [RHS<=4]` | #54, #58, #59 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #57 `phone <- (addr<=0, class<=4) [RHS<=4]` | #60 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #61 `phone <- (addr<=0, class<=6, type<=6) [RHS<=3]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #72 `phone <- (addr<=0, name<=0) [RHS<=2]` | #64, #70, #71, #75, #76 | condizione ridondante × 5 |
| RHS=phone, soglia 2 | #69 `phone <- (class<=0, type<=6) [RHS<=2]` | #73, #74 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #111 `class <- (addr<=6, name<=2) [RHS<=0]` | #100, #101 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #110 `class <- (addr<=3, name<=3) [RHS<=0]` | #103, #105, #117, #118, #121, #122, #123 | condizione ridondante × 7 |
| RHS=class, soglia 0 | #106 `class <- (name<=0, phone<=6) [RHS<=0]` | #107, #108, #109, #114 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=class, soglia RHS=0) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 106 | `class <- (name<=0, phone<=6) [RHS<=0]` | 11 |
| 110 | `class <- (addr<=3, name<=3) [RHS<=0]` | 21 |

Copertura: Cov(A→B) = 45.45%, Cov(B→A) = 100.00%; il minimo è 45.45%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 84 regole riduce il termine quadratico di circa **2.2 volte** ((124/84)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 47 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_3/soglia_6/rfd_potate_restaurant_2074_3_soglia_6.csv`
