# Potatura semantica delle RFD — restaurant_155_2, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_155_2.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 124 |
| RFD dopo il pruning | 46 |
| RFD rimosse | 78 |
| Riduzione | 62.9% |
| Gruppi (RHS, soglia RHS) | 15 |
| Cluster totali | 46 |
| Cluster con più di una RFD | 23 |
| Cluster da una sola RFD | 23 |
| RFD con donor set vuoto (non fuse) | 7 |
| Stima del fattore quadratico (iniziali/finali)^2 | 7.27x |

## Lettura del risultato

La riduzione è 62.9% (78 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 23 cluster fusi la copertura reciproca minima è 0.7500, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=2. Cluster di 8 regole; rappresentante scelta: #72 `phone <- (addr<=0, name<=0) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 64 | `phone <- (addr<=1, class<=6, name<=6, type<=6) [RHS<=2]` | 4 | 6 | 0.2857 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 69 | `phone <- (class<=0, type<=6) [RHS<=2]` | 2 | 7 | 0.8571 | 0.1429 | sbilanciata (somma distanze 0.8571 contro 0.2857) |
| 72 | `phone <- (addr<=0, name<=0) [RHS<=2]` | 2 | 6 | 0.2857 | 0.0000 | **rappresentante** |

La regola #64 ha 4 attributi LHS contro 2 di #72, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=2. Cluster di 6 regole; rappresentante scelta: #71 `phone <- (class<=6, name<=2, type<=5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 71 | `phone <- (class<=6, name<=2, type<=5) [RHS<=2]` | 3 | 3 | 0.2500 | 0.0000 | **rappresentante** |
| 73 | `phone <- (addr<=1, class<=6, type<=5) [RHS<=2]` | 3 | 4 | 1.2500 | 0.2500 | sbilanciata (somma distanze 1.2500 contro 0.2500) |

Tra le regole rimaste a parità di dimensionalità (3 attributi), #71 ha la somma di distanze minima (0.2500). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #73 (1.2500). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #3 `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | #6, #10 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #7 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #12, #19 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #13 `city <- (addr<=6, class<=6, type<=4) [RHS<=5]` | #8 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #9 `city <- (addr<=1, type<=5) [RHS<=5]` | #16 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #14 `city <- (addr<=6, class<=1, type<=5) [RHS<=5]` | #15 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #21 `city <- (class<=6, name<=6, phone<=5, type<=5) [RHS<=5]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #28 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #24, #27, #33 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #31 `phone <- (addr<=1, class<=4) [RHS<=6]` | #25 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #29 `phone <- (addr<=2, name<=4) [RHS<=6]` | #26, #30, #32 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #48 `phone <- (addr<=2, class<=6, type<=2) [RHS<=5]` | #34, #35, #36, #37, #38, #39, #40, #41, #51 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #42, #43, #46, #49, #50 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #47 `phone <- (addr<=1, class<=6, type<=6) [RHS<=5]` | #52 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #53 `phone <- (city<=4, class<=0) [RHS<=4]` | #54, #55, #56, #58, #59 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #57 `phone <- (addr<=0, class<=4) [RHS<=4]` | #60 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #61 `phone <- (addr<=0, class<=6, type<=6) [RHS<=3]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #71 `phone <- (class<=6, name<=2, type<=5) [RHS<=2]` | #63, #65, #66, #67, #73 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 2 | #72 `phone <- (addr<=0, name<=0) [RHS<=2]` | #64, #68, #69, #70, #74, #75, #76 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=phone, soglia 1 | #77 `phone <- (addr<=1, city<=4, class<=6, type<=5) [RHS<=1]` | #82, #83, #84, #86, #87 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #79 `phone <- (city<=4, name<=0, type<=6) [RHS<=1]` | #78, #80, #81, #85, #88, #89 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #111 `class <- (addr<=6, name<=2) [RHS<=0]` | #100, #101, #110 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=class, soglia 0 | #102 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #104, #115, #116, #119, #120 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #105 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #112, #113, #117, #118, #121, #123 | condizione ridondante × 6 |
| RHS=class, soglia 0 | #106 `class <- (name<=0, phone<=6) [RHS<=0]` | #107, #108, #109, #114 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=city, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 17 | `city <- (addr<=5, name<=6, type<=5) [RHS<=5]` | 24 |
| 20 | `city <- (addr<=6, name<=6, phone<=6, type<=5) [RHS<=5]` | 15 |

Copertura: Cov(A→B) = 37.50%, Cov(B→A) = 60.00%; il minimo è 37.50%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 46 regole riduce il termine quadratico di circa **7.3 volte** ((124/46)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_155_2/soglia_6/rfd_potate_restaurant_155_2_soglia_6.csv`
