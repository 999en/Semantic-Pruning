# Potatura semantica delle RFD — restaurant_206_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_206_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 124 |
| RFD dopo il pruning | 63 |
| RFD rimosse | 61 |
| Riduzione | 49.2% |
| Gruppi (RHS, soglia RHS) | 15 |
| Cluster totali | 63 |
| Cluster con più di una RFD | 25 |
| Cluster da una sola RFD | 38 |
| RFD con donor set vuoto (non fuse) | 7 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.87x |

## Lettura del risultato

La riduzione è 49.2% (61 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 25 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=class, soglia RHS=0. Cluster di 3 regole; rappresentante scelta: #103 `class <- (name<=6, phone<=2, type<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 103 | `class <- (name<=6, phone<=2, type<=6) [RHS<=0]` | 3 | 6 | 0.0000 | 0.0000 | **rappresentante** |
| 105 | `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | 3 | 6 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 113 | `class <- (city<=6, name<=3, phone<=3, type<=6) [RHS<=0]` | 4 | 6 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #113 ha 4 attributi LHS contro 3 di #103, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=4. Cluster di 3 regole; rappresentante scelta: #54 `phone <- (addr<=3, name<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 54 | `phone <- (addr<=3, name<=3) [RHS<=4]` | 2 | 5 | 0.1667 | 0.0000 | **rappresentante** |
| 55 | `phone <- (addr<=6, name<=2) [RHS<=4]` | 2 | 6 | 0.3333 | 0.1667 | sbilanciata (somma distanze 0.3333 contro 0.1667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #54 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #55 (0.3333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #3 `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | #10, #11 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #28 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #24 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #31 `phone <- (addr<=1, class<=4) [RHS<=6]` | #25 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #29 `phone <- (addr<=2, name<=4) [RHS<=6]` | #32 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #51 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | #34, #35, #36, #37, #38, #39, #40, #41 | condizione ridondante × 8 |
| RHS=phone, soglia 5 | #43 `phone <- (class<=6, name<=2, type<=6) [RHS<=5]` | #50 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #44 `phone <- (addr<=0, type<=4) [RHS<=5]` | #48 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #46, #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #47 `phone <- (addr<=1, class<=6, type<=6) [RHS<=5]` | #52 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #54 `phone <- (addr<=3, name<=3) [RHS<=4]` | #55, #59 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #57 `phone <- (addr<=0, class<=4) [RHS<=4]` | #58, #60 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 3 | #61 `phone <- (addr<=0, class<=6, type<=6) [RHS<=3]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #71 `phone <- (class<=6, name<=2, type<=5) [RHS<=2]` | #63, #65, #66, #67 | condizione ridondante × 4 |
| RHS=phone, soglia 2 | #72 `phone <- (addr<=0, name<=0) [RHS<=2]` | #64, #75, #76 | condizione ridondante × 3 |
| RHS=phone, soglia 2 | #68 `phone <- (city<=6, name<=0, type<=6) [RHS<=2]` | #70 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #69 `phone <- (class<=0, type<=6) [RHS<=2]` | #74 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #85 `phone <- (city<=4, class<=0, type<=6) [RHS<=1]` | #78 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #79 `phone <- (city<=4, name<=0, type<=6) [RHS<=1]` | #80, #81, #88, #89 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #86 `phone <- (city<=4, class<=4, name<=3, type<=1) [RHS<=1]` | #82, #83, #84, #87 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 2 | #94 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #95 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #110 `class <- (addr<=3, name<=3) [RHS<=0]` | #100, #101, #111, #117, #118, #121, #122, #123 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #102 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #104, #112 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 0 | #103 `class <- (name<=6, phone<=2, type<=6) [RHS<=0]` | #105, #113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 0 | #106 `class <- (name<=0, phone<=6) [RHS<=0]` | #107, #108, #109, #114 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #115 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #116, #119, #120 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=city, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 13 | `city <- (addr<=6, class<=6, type<=4) [RHS<=5]` | 15 |
| 17 | `city <- (addr<=5, name<=6, type<=5) [RHS<=5]` | 25 |

Copertura: Cov(A→B) = 13.33%, Cov(B→A) = 8.33%; il minimo è 8.33%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 63 regole riduce il termine quadratico di circa **3.9 volte** ((124/63)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_206_5/soglia_6/rfd_potate_restaurant_206_5_soglia_6.csv`
