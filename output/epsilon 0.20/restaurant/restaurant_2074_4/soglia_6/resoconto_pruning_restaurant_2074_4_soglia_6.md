# Potatura semantica delle RFD — restaurant_2074_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_2074_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 124 |
| RFD dopo il pruning | 88 |
| RFD rimosse | 36 |
| Riduzione | 29.0% |
| Gruppi (RHS, soglia RHS) | 15 |
| Cluster totali | 88 |
| Cluster con più di una RFD | 13 |
| Cluster da una sola RFD | 75 |
| RFD con donor set vuoto (non fuse) | 63 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.99x |

## Lettura del risultato

La riduzione è 29.0% (36 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 13 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=5. Cluster di 5 regole; rappresentante scelta: #45 `phone <- (addr<=1, name<=4) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 45 | `phone <- (addr<=1, name<=4) [RHS<=5]` | 2 | 27 | 0.0370 | 0.0000 | **rappresentante** |
| 46 | `phone <- (addr<=0, name<=6) [RHS<=5]` | 2 | 27 | 0.0370 | 0.0370 | a parità di distanza, si tiene la prima nell'ordine del file |
| 49 | `phone <- (addr<=2, class<=6, name<=5) [RHS<=5]` | 3 | 6 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #49 ha 3 attributi LHS contro 2 di #45, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #110 `class <- (addr<=3, name<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 108 | `class <- (name<=3, phone<=2) [RHS<=0]` | 2 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.4370) |
| 109 | `class <- (name<=2, phone<=3) [RHS<=0]` | 2 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.4370) |
| 110 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 27 | 0.4370 | 0.0000 | **rappresentante** |
| 111 | `class <- (addr<=6, name<=2) [RHS<=0]` | 2 | 27 | 0.4370 | 0.0370 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #110 ha la somma di distanze minima (0.4370). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #108 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #17 `city <- (addr<=5, name<=6, type<=5) [RHS<=5]` | #2 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #9 `city <- (addr<=1, type<=5) [RHS<=5]` | #10, #11, #12, #14, #15 | condizione ridondante × 5 |
| RHS=phone, soglia 6 | #30 `phone <- (city<=4, name<=1) [RHS<=6]` | #25, #26 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #29 `phone <- (addr<=2, name<=4) [RHS<=6]` | #31, #32 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #42 `phone <- (city<=4, class<=6, name<=2) [RHS<=5]` | #52 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #43, #46, #47, #49 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #44 `phone <- (addr<=0, type<=4) [RHS<=5]` | #51 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #53 `phone <- (city<=4, class<=0) [RHS<=4]` | #56, #60 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #54 `phone <- (addr<=3, name<=3) [RHS<=4]` | #55, #57, #58, #59 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 3 | #61 `phone <- (addr<=0, class<=6, type<=6) [RHS<=3]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #69 `phone <- (class<=0, type<=6) [RHS<=2]` | #64, #70, #72, #74, #75, #76 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #110 `class <- (addr<=3, name<=3) [RHS<=0]` | #100, #101, #108, #109, #111 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #106 `class <- (name<=0, phone<=6) [RHS<=0]` | #107, #114 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 29 | `phone <- (addr<=2, name<=4) [RHS<=6]` | 28 |
| 30 | `phone <- (city<=4, name<=1) [RHS<=6]` | 5 |

Copertura: Cov(A→B) = 36.36%, Cov(B→A) = 80.00%; il minimo è 36.36%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 88 regole riduce il termine quadratico di circa **2.0 volte** ((124/88)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 63 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_4/soglia_6/rfd_potate_restaurant_2074_4_soglia_6.csv`
