# Potatura semantica delle RFD — restaurant_2074_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_2074_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 376 |
| RFD rimosse | 69 |
| Riduzione | 15.5% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 376 |
| Cluster con più di una RFD | 41 |
| Cluster da una sola RFD | 335 |
| RFD con donor set vuoto (non fuse) | 265 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.40x |

## Lettura del risultato

La riduzione è 15.5% (69 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 41 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=class, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #421 `class <- (addr<=3, name<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 407 | `class <- (addr<=9, name<=3, phone<=4) [RHS<=0]` | 3 | 8 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 421 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 32 | 0.0303 | 0.0000 | **rappresentante** |
| 422 | `class <- (addr<=9, name<=2) [RHS<=0]` | 2 | 33 | 0.0303 | 0.0303 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #407 ha 3 attributi LHS contro 2 di #421, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #429 `class <- (city<=6, name<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 417 | `class <- (name<=0, phone<=6) [RHS<=0]` | 2 | 9 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |
| 418 | `class <- (name<=1, phone<=4) [RHS<=0]` | 2 | 9 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |
| 429 | `class <- (city<=6, name<=0) [RHS<=0]` | 2 | 6 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #429 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #417 (0.2000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #20 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #48 `city <- (addr<=9, name<=2, type<=5) [RHS<=5]` | #54, #55 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #72, #73, #74, #77, #78 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #79, #82 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #95 `phone <- (addr<=6, name<=5) [RHS<=9]` | #87, #89, #90, #119, #120, #121 | condizione ridondante × 6 |
| RHS=phone, soglia 9 | #88 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #115, #122 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #113 `phone <- (addr<=6, class<=9, name<=9) [RHS<=9]` | #91 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #101 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #127 `phone <- (addr<=7, city<=4, class<=9) [RHS<=8]` | #129, #154 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #128, #131, #132 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #174 `phone <- (city<=4, name<=3) [RHS<=8]` | #139 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #149 `phone <- (addr<=2, city<=9, name<=9) [RHS<=8]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #150 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #159 `phone <- (addr<=9, city<=4, class<=9, name<=7) [RHS<=8]` | #157 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #163 `phone <- (addr<=2, name<=7) [RHS<=8]` | #158 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #177 `phone <- (addr<=5, class<=9, name<=9) [RHS<=8]` | #160 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #180 `phone <- (addr<=6, class<=5, name<=9) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #164 `phone <- (addr<=1, name<=9) [RHS<=8]` | #181 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #184 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #277 `phone <- (addr<=2, class<=2) [RHS<=7]` | #213, #260, #261 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #214 `phone <- (addr<=2, city<=4, class<=9) [RHS<=7]` | #263, #280 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #217, #218 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #282, #284 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #267 `phone <- (addr<=0, name<=9) [RHS<=7]` | #279 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #275, #276 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #278 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #292 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #309, #310 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #315 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #347 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #357 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #353 `phone <- (addr<=9, name<=2) [RHS<=4]` | #354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #374 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #429 `class <- (city<=6, name<=0) [RHS<=0]` | #417, #418, #419, #420 | sbilanciata × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 95 | `phone <- (addr<=6, name<=5) [RHS<=9]` | 185 |
| 96 | `phone <- (addr<=2, name<=9) [RHS<=9]` | 73 |

Copertura: Cov(A→B) = 11.35%, Cov(B→A) = 28.77%; il minimo è 11.35%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 376 regole riduce il termine quadratico di circa **1.4 volte** ((445/376)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 265 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_2/soglia_9/rfd_potate_restaurant_2074_2_soglia_9.csv`
