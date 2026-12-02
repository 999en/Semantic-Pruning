# Potatura semantica delle RFD — restaurant_2074_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_2074_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 329 |
| RFD rimosse | 116 |
| Riduzione | 26.1% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 329 |
| Cluster con più di una RFD | 50 |
| Cluster da una sola RFD | 279 |
| RFD con donor set vuoto (non fuse) | 192 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.83x |

## Lettura del risultato

La riduzione è 26.1% (116 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 50 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 4 regole; rappresentante scelta: #75 `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 72 | `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | 4 | 5 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 3 | 20 | 0.0000 | 0.0000 | **rappresentante** |
| 102 | `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | 3 | 11 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #72 ha 4 attributi LHS contro 3 di #75, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=9. Cluster di 4 regole; rappresentante scelta: #103 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 101 | `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | 3 | 11 | 0.3485 | 0.1667 | sbilanciata (somma distanze 0.3485 contro 0.3333) |
| 103 | `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | 3 | 12 | 0.3333 | 0.0000 | **rappresentante** |
| 104 | `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | 3 | 11 | 0.3485 | 0.1667 | sbilanciata (somma distanze 0.3485 contro 0.3333) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #103 ha la somma di distanze minima (0.3333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #101 (0.3485). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 9 | #3 `city <- (addr<=3, phone<=5, type<=5) [RHS<=9]` | #7 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #43 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #11, #12, #16 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #20 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #49 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #64 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #103 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #71, #101, #104 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #75 `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | #72, #74, #102 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #73, #77 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #78 `phone <- (addr<=9, class<=9, name<=9, type<=9) [RHS<=9]` | #91 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #79 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #93 `phone <- (name<=1, type<=9) [RHS<=9]` | #82 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #87 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | #90 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #88 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #115, #122 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #89 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #120, #121 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #107 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #123 `phone <- (addr<=8, city<=4, class<=5, type<=9) [RHS<=8]` | #125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #124, #126 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #179 `phone <- (addr<=7, class<=2, name<=9) [RHS<=8]` | #128, #130, #134 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #153, #157, #158 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #154, #159 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #137 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #138, #183, #188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #139, #140, #142 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #143 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #191, #195, #196 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #150 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #160 `phone <- (addr<=8, city<=4, class<=9, name<=9) [RHS<=8]` | #156 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #162 `phone <- (addr<=1, type<=7) [RHS<=8]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #176 `phone <- (addr<=4, class<=2) [RHS<=8]` | #172 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #177 `phone <- (addr<=5, class<=9, name<=9) [RHS<=8]` | #180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #238 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #203 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #277 `phone <- (addr<=2, class<=2) [RHS<=7]` | #212, #268, #272 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #278 `phone <- (addr<=1, class<=9) [RHS<=7]` | #213 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #214 `phone <- (addr<=2, city<=4, class<=9) [RHS<=7]` | #270, #273, #287 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #233, #234, #266 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #240, #289 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #282 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #314 `phone <- (addr<=1, class<=4) [RHS<=6]` | #291, #292 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #301 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #348 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #347, #349 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #357 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #358 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #370 `phone <- (addr<=0, name<=0) [RHS<=2]` | #366, #374, #375 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #380, #388, #389 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 4 | #396 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #397 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #398 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #400, #401 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 1 | #404 `class <- (name<=1, phone<=5) [RHS<=1]` | #402, #405, #406 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #409, #410, #411, #412, #413, #414, #416, #422, #430, #431, #432, #433, #434, #435, #436, #437, #438, #439, #440, #441, #442, #443, #444 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 95 | `phone <- (addr<=6, name<=5) [RHS<=9]` | 175 |
| 96 | `phone <- (addr<=2, name<=9) [RHS<=9]` | 89 |

Copertura: Cov(A→B) = 20.00%, Cov(B→A) = 39.33%; il minimo è 20.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 329 regole riduce il termine quadratico di circa **1.8 volte** ((445/329)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 192 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_1/soglia_9/rfd_potate_restaurant_2074_1_soglia_9.csv`
