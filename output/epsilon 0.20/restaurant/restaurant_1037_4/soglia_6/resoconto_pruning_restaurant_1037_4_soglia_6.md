# Potatura semantica delle RFD — restaurant_1037_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_restaurant.csv`
- Dataset: `restaurant_1037_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 124 |
| RFD dopo il pruning | 79 |
| RFD rimosse | 45 |
| Riduzione | 36.3% |
| Gruppi (RHS, soglia RHS) | 15 |
| Cluster totali | 79 |
| Cluster con più di una RFD | 18 |
| Cluster da una sola RFD | 61 |
| RFD con donor set vuoto (non fuse) | 19 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.46x |

## Lettura del risultato

La riduzione è 36.3% (45 regole su 124). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 18 cluster fusi la copertura reciproca minima è 0.8333, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=1. Cluster di 2 regole; rappresentante scelta: #85 `phone <- (city<=4, class<=0, type<=6) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 78 | `phone <- (addr<=1, city<=4, class<=1, type<=6) [RHS<=1]` | 4 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 85 | `phone <- (city<=4, class<=0, type<=6) [RHS<=1]` | 3 | 4 | 0.0000 | 0.0000 | **rappresentante** |

La regola #78 ha 4 attributi LHS contro 3 di #85, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 9 regole; rappresentante scelta: #114 `class <- (city<=6, name<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 110 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 21 | 0.5121 | 0.0667 | sbilanciata (somma distanze 0.5121 contro 0.1333) |
| 111 | `class <- (addr<=6, name<=2) [RHS<=0]` | 2 | 22 | 0.5121 | 0.0667 | sbilanciata (somma distanze 0.5121 contro 0.1333) |
| 114 | `class <- (city<=6, name<=0) [RHS<=0]` | 2 | 15 | 0.1333 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #114 ha la somma di distanze minima (0.1333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #110 (0.5121). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #10 `city <- (class<=6, name<=2, type<=5) [RHS<=5]` | #11 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #31 `phone <- (addr<=1, class<=4) [RHS<=6]` | #25, #32 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #48 `phone <- (addr<=2, class<=6, type<=2) [RHS<=5]` | #35, #37, #38, #41, #51 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #36 `phone <- (addr<=6, class<=6, name<=3, type<=4) [RHS<=5]` | #40 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #43 `phone <- (class<=6, name<=2, type<=6) [RHS<=5]` | #50 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #45 `phone <- (addr<=1, name<=4) [RHS<=5]` | #46, #49, #52 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #54 `phone <- (addr<=3, name<=3) [RHS<=4]` | #55 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #57 `phone <- (addr<=0, class<=4) [RHS<=4]` | #59, #60 | condizione ridondante × 2 |
| RHS=phone, soglia 3 | #61 `phone <- (addr<=0, class<=6, type<=6) [RHS<=3]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #75 `phone <- (addr<=3, name<=3, type<=6) [RHS<=2]` | #64, #76 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #65 `phone <- (addr<=6, class<=1, name<=3, type<=4) [RHS<=2]` | #66, #67 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 2 | #68 `phone <- (city<=6, name<=0, type<=6) [RHS<=2]` | #70 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #69 `phone <- (class<=0, type<=6) [RHS<=2]` | #74 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #85 `phone <- (city<=4, class<=0, type<=6) [RHS<=1]` | #78 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #88 `phone <- (addr<=3, city<=4, name<=3, type<=6) [RHS<=1]` | #89 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #114 `class <- (city<=6, name<=0) [RHS<=0]` | #100, #101, #106, #107, #108, #109, #110, #111 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=class, soglia 0 | #102 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #104, #112, #115, #116, #119, #120 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #103 `class <- (name<=6, phone<=2, type<=6) [RHS<=0]` | #105, #113, #117, #118, #121, #123 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=4) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 54 | `phone <- (addr<=3, name<=3) [RHS<=4]` | 23 |
| 58 | `phone <- (addr<=6, class<=0) [RHS<=4]` | 18 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 66.67%; il minimo è 66.67%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 124 a 79 regole riduce il termine quadratico di circa **2.5 volte** ((124/79)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 19 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1037_4/soglia_6/rfd_potate_restaurant_1037_4_soglia_6.csv`
