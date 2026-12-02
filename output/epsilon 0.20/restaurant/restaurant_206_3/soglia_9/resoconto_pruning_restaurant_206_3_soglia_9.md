# Potatura semantica delle RFD — restaurant_206_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_206_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 291 |
| RFD rimosse | 154 |
| Riduzione | 34.6% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 291 |
| Cluster con più di una RFD | 78 |
| Cluster da una sola RFD | 213 |
| RFD con donor set vuoto (non fuse) | 50 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.34x |

## Lettura del risultato

La riduzione è 34.6% (154 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 78 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=city, soglia RHS=5. Cluster di 3 regole; rappresentante scelta: #42 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 27 | `city <- (addr<=9, class<=4, phone<=7, type<=4) [RHS<=5]` | 4 | 10 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 42 | `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | 3 | 10 | 0.2000 | 0.0000 | **rappresentante** |
| 43 | `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | 3 | 8 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |

La regola #27 ha 4 attributi LHS contro 3 di #42, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 7 regole; rappresentante scelta: #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 410 | `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | 3 | 9 | 0.1111 | 0.0000 | **rappresentante** |
| 411 | `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | 3 | 8 | 0.7937 | 0.1111 | sbilanciata (somma distanze 0.7937 contro 0.1111) |
| 416 | `class <- (name<=7, phone<=1, type<=8) [RHS<=0]` | 3 | 9 | 0.1111 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #410 ha la somma di distanze minima (0.1111). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #411 (0.7937). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 9 | #2 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #8 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #18 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #13, #14, #15, #17, #19, #24, #33, #37, #38, #48, #49, #55, #62, #64 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=city, soglia 5 | #16 `city <- (addr<=9, class<=9, name<=8, type<=4) [RHS<=5]` | #34, #35 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #42 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #27, #43 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #29 `city <- (addr<=9, class<=9, phone<=6, type<=4) [RHS<=5]` | #30 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #40 `city <- (addr<=6, class<=9, type<=4) [RHS<=5]` | #41 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #45 `city <- (addr<=9, class<=0, type<=5) [RHS<=5]` | #47 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #66 `city <- (class<=1, name<=6, phone<=8, type<=5) [RHS<=5]` | #69 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #102 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #74, #103 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #110 `phone <- (addr<=6, class<=7) [RHS<=9]` | #76 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #89 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #87, #90 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #117 `phone <- (class<=9, name<=3) [RHS<=9]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #120 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #124, #126 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #128 `phone <- (addr<=9, class<=2, name<=9, type<=9) [RHS<=8]` | #132, #156 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #130 `phone <- (addr<=7, class<=6, name<=9, type<=9) [RHS<=8]` | #153, #155 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #136 `phone <- (addr<=7, class<=9, name<=9, type<=5) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #137 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #139 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #143 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #158 `phone <- (addr<=9, city<=4, class<=4, name<=9) [RHS<=8]` | #161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #181 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #171 `phone <- (addr<=5, class<=3, type<=9) [RHS<=8]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #177 `phone <- (addr<=5, class<=9, name<=9) [RHS<=8]` | #180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #190, #192, #193 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #195 `phone <- (city<=6, class<=9, name<=4, type<=9) [RHS<=8]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #198 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #221, #226, #227, #228, #231, #250 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #233 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #199, #200, #206, #207, #208 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #201 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #209 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #210, #211 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #217, #218, #256 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #219, #242, #244 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #220 `phone <- (addr<=9, class<=3, name<=9, type<=3) [RHS<=7]` | #247 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #222 `phone <- (addr<=4, class<=8, name<=9, type<=5) [RHS<=7]` | #245, #248 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #232, #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #225 `phone <- (addr<=8, class<=9, name<=9, type<=1) [RHS<=7]` | #229, #251 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #235, #237, #276, #285 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #236 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #262 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #238 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #239, #258 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #240 `phone <- (addr<=3, city<=4, name<=5) [RHS<=7]` | #261 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #243 `phone <- (addr<=9, city<=4, class<=8, name<=8, type<=5) [RHS<=7]` | #249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #257 `phone <- (addr<=9, city<=4, class<=1, name<=6) [RHS<=7]` | #260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #279 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #270, #271, #272, #273, #287 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #277 `phone <- (addr<=2, class<=2) [RHS<=7]` | #278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #314 `phone <- (addr<=1, class<=4) [RHS<=6]` | #291, #292 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #293 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #295, #298, #306 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #301 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #317 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #303 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #305, #307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #309 `phone <- (addr<=2, city<=4, class<=9, name<=7) [RHS<=6]` | #310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #315 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #318 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #323 `phone <- (addr<=4, class<=5, name<=6, type<=4) [RHS<=5]` | #324, #325, #333 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #346 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #344 `phone <- (addr<=2, class<=9, type<=2) [RHS<=5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #357 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 2 | #369 `phone <- (class<=9, name<=2, type<=5) [RHS<=2]` | #361 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #374 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #362 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #368 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #376 `phone <- (addr<=1, city<=4, class<=9, type<=5) [RHS<=1]` | #377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #389 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #424 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #411, #416, #423, #426, #427, #428 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #414 `class <- (name<=4, phone<=3, type<=3) [RHS<=0]` | #425 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=class, soglia 0 | #430 `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]` | #434, #435, #438, #439, #441, #443 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #431 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #433, #436, #440, #444 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #432 `class <- (addr<=9, name<=3, phone<=5, type<=2) [RHS<=0]` | #437, #442 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 89 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 61 |

Copertura: Cov(A→B) = 60.67%, Cov(B→A) = 88.52%; il minimo è 60.67%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 291 regole riduce il termine quadratico di circa **2.3 volte** ((445/291)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 50 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_206_3/soglia_9/rfd_potate_restaurant_206_3_soglia_9.csv`
