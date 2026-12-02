# Potatura semantica delle RFD — restaurant_155_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_155_5.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 124 |
| RFD dopo il pruning | 74 |
| RFD rimosse | 50 |
| Riduzione | 40.3% |
| Gruppi (RHS, soglia RHS) | 15 |
| Cluster totali | 74 |
| Cluster con più di una RFD | 18 |
| Cluster da una sola RFD | 56 |
| RFD con donor set vuoto (non fuse) | 27 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.81x |

## Lettura del risultato

La riduzione è 40.3% (50 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 18 cluster fusi la copertura reciproca minima è 0.7500, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=4. Cluster di 4 regole; rappresentante scelta: #54 `phone <- (addr<=3, name<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 54 | `phone <- (addr<=3, name<=3) [RHS<=4]` | 2 | 5 | 0.2500 | 0.0000 | **rappresentante** |
| 55 | `phone <- (addr<=6, name<=2) [RHS<=4]` | 2 | 5 | 0.2500 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 59 | `phone <- (addr<=1, class<=6, name<=6) [RHS<=4]` | 3 | 5 | 0.2500 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #59 ha 3 attributi LHS contro 2 di #54, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=5. Cluster di 7 regole; rappresentante scelta: #10 `city <- (class<=6, name<=2, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3 | `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | 3 | 3 | 0.2500 | 0.0000 | sbilanciata (somma distanze 0.2500 contro 0.0000) |
| 4 | `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | 3 | 4 | 0.7500 | 0.0000 | sbilanciata (somma distanze 0.7500 contro 0.0000) |
| 10 | `city <- (class<=6, name<=2, type<=5) [RHS<=5]` | 3 | 3 | 0.0000 | 0.0000 | **rappresentante** |
| 11 | `city <- (class<=0, name<=6, type<=5) [RHS<=5]` | 3 | 3 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (3 attributi), #10 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #4 (0.7500). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #9 `city <- (addr<=1, type<=5) [RHS<=5]` | #2, #14, #16, #19 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #10 `city <- (class<=6, name<=2, type<=5) [RHS<=5]` | #3, #4, #6, #7, #11, #12 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #21 `city <- (class<=6, name<=6, phone<=5, type<=5) [RHS<=5]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #31 `phone <- (addr<=1, class<=4) [RHS<=6]` | #25, #26 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #29 `phone <- (addr<=2, name<=4) [RHS<=6]` | #32 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #42 `phone <- (city<=4, class<=6, name<=2) [RHS<=5]` | #52 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #46, #49 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #53 `phone <- (city<=4, class<=0) [RHS<=4]` | #57, #60 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #54 `phone <- (addr<=3, name<=3) [RHS<=4]` | #55, #56, #59 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 2 | #71 `phone <- (class<=6, name<=2, type<=5) [RHS<=2]` | #63 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #75 `phone <- (addr<=3, name<=3, type<=6) [RHS<=2]` | #64, #76 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #68 `phone <- (city<=6, name<=0, type<=6) [RHS<=2]` | #70 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #85 `phone <- (city<=4, class<=0, type<=6) [RHS<=1]` | #78 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #79 `phone <- (city<=4, name<=0, type<=6) [RHS<=1]` | #81, #88, #89 | condizione ridondante × 3 |
| RHS=class, soglia 2 | #94 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #95 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #97 `class <- (name<=1, phone<=5) [RHS<=1]` | #98 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #106 `class <- (name<=0, phone<=6) [RHS<=0]` | #100, #101, #103, #105, #107, #108, #109, #110, #111, #113, #114, #117, #118, #121, #122, #123 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=class, soglia 0 | #102 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #115, #119 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=city, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 13 | `city <- (addr<=6, class<=6, type<=4) [RHS<=5]` | 12 |
| 17 | `city <- (addr<=5, name<=6, type<=5) [RHS<=5]` | 8 |

Copertura: Cov(A→B) = 16.67%, Cov(B→A) = 25.00%; il minimo è 16.67%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 74 regole riduce il termine quadratico di circa **2.8 volte** ((124/74)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 27 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_155_5/soglia_6/rfd_potate_restaurant_155_5_soglia_6.csv`
