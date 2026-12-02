# Potatura semantica delle RFD — restaurant_104_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_104_3.csv`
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
| Cluster con più di una RFD | 17 |
| Cluster da una sola RFD | 56 |
| RFD con donor set vuoto (non fuse) | 39 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.89x |

## Lettura del risultato

La riduzione è 41.1% (51 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 17 cluster fusi la copertura reciproca minima è 1.0000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=6. Cluster di 2 regole; rappresentante scelta: #31 `phone <- (addr<=1, class<=4) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 25 | `phone <- (addr<=1, city<=5, class<=6) [RHS<=6]` | 3 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 31 | `phone <- (addr<=1, class<=4) [RHS<=6]` | 2 | 4 | 0.0000 | 0.0000 | **rappresentante** |

La regola #25 ha 3 attributi LHS contro 2 di #31, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=phone, soglia 6 | #28 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #24 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #31 `phone <- (addr<=1, class<=4) [RHS<=6]` | #25 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #30 `phone <- (city<=4, name<=1) [RHS<=6]` | #26, #27, #33 | condizione ridondante × 3 |
| RHS=phone, soglia 5 | #44 `phone <- (addr<=0, type<=4) [RHS<=5]` | #35, #36, #37, #38, #39, #40, #41, #42, #48, #51 | condizione ridondante × 10 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #46, #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #47 `phone <- (addr<=1, class<=6, type<=6) [RHS<=5]` | #50 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #53 `phone <- (city<=4, class<=0) [RHS<=4]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #54 `phone <- (addr<=3, name<=3) [RHS<=4]` | #55, #58, #59 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #57 `phone <- (addr<=0, class<=4) [RHS<=4]` | #60 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #61 `phone <- (addr<=0, class<=6, type<=6) [RHS<=3]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #71 `phone <- (class<=6, name<=2, type<=5) [RHS<=2]` | #63 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #74 `phone <- (addr<=1, class<=1, type<=6) [RHS<=2]` | #64, #75, #76 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 2 | #73 `phone <- (addr<=1, class<=6, type<=5) [RHS<=2]` | #65, #66, #67 | condizione ridondante × 3 |
| RHS=phone, soglia 2 | #69 `phone <- (class<=0, type<=6) [RHS<=2]` | #68, #70 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #79 `phone <- (city<=4, name<=0, type<=6) [RHS<=1]` | #77, #78, #80, #81, #82, #83, #84, #85, #86, #87, #88, #89 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #110 `class <- (addr<=3, name<=3) [RHS<=0]` | #100, #101, #111 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #106 `class <- (name<=0, phone<=6) [RHS<=0]` | #108, #109, #114 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 25 | `phone <- (addr<=1, city<=5, class<=6) [RHS<=6]` | 4 |
| 29 | `phone <- (addr<=2, name<=4) [RHS<=6]` | 4 |

Copertura: Cov(A→B) = 75.00%, Cov(B→A) = 75.00%; il minimo è 75.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 73 regole riduce il termine quadratico di circa **2.9 volte** ((124/73)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 39 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_104_3/soglia_6/rfd_potate_restaurant_104_3_soglia_6.csv`
