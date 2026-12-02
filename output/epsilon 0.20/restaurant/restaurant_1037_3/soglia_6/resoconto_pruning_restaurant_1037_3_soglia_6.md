# Potatura semantica delle RFD — restaurant_1037_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_1037_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 124 |
| RFD dopo il pruning | 80 |
| RFD rimosse | 44 |
| Riduzione | 35.5% |
| Gruppi (RHS, soglia RHS) | 15 |
| Cluster totali | 80 |
| Cluster con più di una RFD | 18 |
| Cluster da una sola RFD | 62 |
| RFD con donor set vuoto (non fuse) | 25 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.40x |

## Lettura del risultato

La riduzione è 35.5% (44 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 18 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=class, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #111 `class <- (addr<=6, name<=2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 100 | `class <- (addr<=4, name<=3, phone<=6) [RHS<=0]` | 3 | 10 | 0.1000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 110 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 19 | 0.3364 | 0.1364 | sbilanciata (somma distanze 0.3364 contro 0.1364) |
| 111 | `class <- (addr<=6, name<=2) [RHS<=0]` | 2 | 22 | 0.1364 | 0.0000 | **rappresentante** |

La regola #100 ha 3 attributi LHS contro 2 di #111, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=5. Cluster di 8 regole; rappresentante scelta: #10 `city <- (class<=6, name<=2, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4 | `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | 3 | 6 | 0.5000 | 0.0000 | sbilanciata (somma distanze 0.5000 contro 0.2000) |
| 5 | `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | 3 | 6 | 1.3000 | 0.2000 | sbilanciata (somma distanze 1.3000 contro 0.2000) |
| 10 | `city <- (class<=6, name<=2, type<=5) [RHS<=5]` | 3 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 11 | `city <- (class<=0, name<=6, type<=5) [RHS<=5]` | 3 | 5 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #10 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5 (1.3000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #16 `city <- (addr<=6, phone<=2, type<=5) [RHS<=5]` | #2 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #10 `city <- (class<=6, name<=2, type<=5) [RHS<=5]` | #3, #4, #5, #6, #11, #21, #22 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #7 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #12 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #31 `phone <- (addr<=1, class<=4) [RHS<=6]` | #25 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #29 `phone <- (addr<=2, name<=4) [RHS<=6]` | #32 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #46, #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #54 `phone <- (addr<=3, name<=3) [RHS<=4]` | #55, #59 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #57 `phone <- (addr<=0, class<=4) [RHS<=4]` | #60 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #61 `phone <- (addr<=0, class<=6, type<=6) [RHS<=3]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #75 `phone <- (addr<=3, name<=3, type<=6) [RHS<=2]` | #64, #76 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #68 `phone <- (city<=6, name<=0, type<=6) [RHS<=2]` | #70 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #69 `phone <- (class<=0, type<=6) [RHS<=2]` | #74 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #79 `phone <- (city<=4, name<=0, type<=6) [RHS<=1]` | #77, #81, #87, #89 | condizione ridondante × 4 |
| RHS=phone, soglia 1 | #85 `phone <- (city<=4, class<=0, type<=6) [RHS<=1]` | #78 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #111 `class <- (addr<=6, name<=2) [RHS<=0]` | #100, #101, #110 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=class, soglia 0 | #102 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #104, #115, #116, #119, #120 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #103 `class <- (name<=6, phone<=2, type<=6) [RHS<=0]` | #105, #117, #118, #121, #122, #123 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #106 `class <- (name<=0, phone<=6) [RHS<=0]` | #107, #108, #109, #114 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=city, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 17 | `city <- (addr<=5, name<=6, type<=5) [RHS<=5]` | 33 |
| 20 | `city <- (addr<=6, name<=6, phone<=6, type<=5) [RHS<=5]` | 23 |

Copertura: Cov(A→B) = 56.52%, Cov(B→A) = 56.52%; il minimo è 56.52%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 80 regole riduce il termine quadratico di circa **2.4 volte** ((124/80)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 25 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1037_3/soglia_6/rfd_potate_restaurant_1037_3_soglia_6.csv`
