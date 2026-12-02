# Potatura semantica delle RFD — restaurant_518_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_518_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 124 |
| RFD dopo il pruning | 73 |
| RFD rimosse | 51 |
| Riduzione | 41.1% |
| Gruppi (RHS, soglia RHS) | 15 |
| Cluster totali | 73 |
| Cluster con più di una RFD | 25 |
| Cluster da una sola RFD | 48 |
| RFD con donor set vuoto (non fuse) | 13 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.89x |

## Lettura del risultato

La riduzione è 41.1% (51 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 25 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=class, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #110 `class <- (addr<=3, name<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 100 | `class <- (addr<=4, name<=3, phone<=6) [RHS<=0]` | 3 | 8 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 110 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 12 | 0.0000 | 0.0000 | **rappresentante** |
| 111 | `class <- (addr<=6, name<=2) [RHS<=0]` | 2 | 12 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #100 ha 3 attributi LHS contro 2 di #110, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=5. Cluster di 6 regole; rappresentante scelta: #6 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3 | `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | 3 | 7 | 0.8857 | 0.1429 | sbilanciata (somma distanze 0.8857 contro 0.1429) |
| 6 | `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | 3 | 7 | 0.1429 | 0.0000 | **rappresentante** |
| 7 | `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | 3 | 7 | 0.1429 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 10 | `city <- (class<=6, name<=2, type<=5) [RHS<=5]` | 3 | 4 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.1429) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6 ha la somma di distanze minima (0.1429). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3 (0.8857). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #16 `city <- (addr<=6, phone<=2, type<=5) [RHS<=5]` | #2 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #6 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #3, #7, #10, #11, #12 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #21 `city <- (class<=6, name<=6, phone<=5, type<=5) [RHS<=5]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #31 `phone <- (addr<=1, class<=4) [RHS<=6]` | #25 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #29 `phone <- (addr<=2, name<=4) [RHS<=6]` | #32 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #35 `phone <- (addr<=6, class<=1, name<=6, type<=4) [RHS<=5]` | #37, #39 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #43, #49 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #46 `phone <- (addr<=0, name<=6) [RHS<=5]` | #50 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #54 `phone <- (addr<=3, name<=3) [RHS<=4]` | #55, #59 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #57 `phone <- (addr<=0, class<=4) [RHS<=4]` | #60 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #61 `phone <- (addr<=0, class<=6, type<=6) [RHS<=3]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #75 `phone <- (addr<=3, name<=3, type<=6) [RHS<=2]` | #64 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #71 `phone <- (class<=6, name<=2, type<=5) [RHS<=2]` | #65, #66 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #68 `phone <- (city<=6, name<=0, type<=6) [RHS<=2]` | #70, #76 | sbilanciata × 2 |
| RHS=phone, soglia 2 | #69 `phone <- (class<=0, type<=6) [RHS<=2]` | #74 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #77 `phone <- (addr<=1, city<=4, class<=6, type<=5) [RHS<=1]` | #83, #84, #87 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #80 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #78, #81, #88 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #79 `phone <- (city<=4, name<=0, type<=6) [RHS<=1]` | #85, #89 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 1 | #98 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #99 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #110 `class <- (addr<=3, name<=3) [RHS<=0]` | #100, #101, #111 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #102 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #104, #112 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 0 | #103 `class <- (name<=6, phone<=2, type<=6) [RHS<=0]` | #105, #113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 0 | #106 `class <- (name<=0, phone<=6) [RHS<=0]` | #107, #108, #109, #114 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #115 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #116, #117, #122, #123 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #118 `class <- (addr<=2, name<=6, phone<=3, type<=6) [RHS<=0]` | #119, #120, #121 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=city, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 13 | `city <- (addr<=6, class<=6, type<=4) [RHS<=5]` | 18 |
| 17 | `city <- (addr<=5, name<=6, type<=5) [RHS<=5]` | 32 |

Copertura: Cov(A→B) = 16.67%, Cov(B→A) = 14.29%; il minimo è 14.29%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 73 regole riduce il termine quadratico di circa **2.9 volte** ((124/73)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_3/soglia_6/rfd_potate_restaurant_518_3_soglia_6.csv`
