# Potatura semantica delle RFD — restaurant_518_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_518_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 326 |
| RFD rimosse | 119 |
| Riduzione | 26.7% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 326 |
| Cluster con più di una RFD | 71 |
| Cluster da una sola RFD | 255 |
| RFD con donor set vuoto (non fuse) | 49 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.86x |

## Lettura del risultato

La riduzione è 26.7% (119 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 71 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=city, soglia RHS=5. Cluster di 2 regole; rappresentante scelta: #13 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 13 | `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | 4 | 13 | 0.0000 | 0.0000 | **rappresentante** |
| 33 | `city <- (addr<=8, class<=6, name<=9, phone<=8, type<=5) [RHS<=5]` | 5 | 11 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #33 ha 5 attributi LHS contro 4 di #13, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=5. Cluster di 6 regole; rappresentante scelta: #18 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 18 | `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | 3 | 5 | 0.3667 | 0.0000 | **rappresentante** |
| 19 | `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | 3 | 6 | 0.9333 | 0.1667 | sbilanciata (somma distanze 0.9333 contro 0.3667) |
| 24 | `city <- (name<=9, phone<=2, type<=5) [RHS<=5]` | 3 | 5 | 0.3667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 37 | `city <- (class<=9, name<=2, type<=5) [RHS<=5]` | 3 | 4 | 0.4000 | 0.0000 | sbilanciata (somma distanze 0.4000 contro 0.3667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #18 ha la somma di distanze minima (0.3667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #19 (0.9333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #13 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #33 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #16 `city <- (addr<=9, class<=9, name<=8, type<=4) [RHS<=5]` | #34 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #18 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #19, #24, #37, #38, #67 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #43 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #27 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #44 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #28 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #45 `city <- (addr<=9, class<=0, type<=5) [RHS<=5]` | #47 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #51 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #48, #60, #62 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #105 `phone <- (addr<=7, class<=7, type<=9) [RHS<=9]` | #73 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #77 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #79 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #90 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #87, #89 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #93 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #118 `phone <- (class<=5, name<=4) [RHS<=9]` | #97 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #115 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #122 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #121 `phone <- (addr<=8, city<=9, name<=5, type<=9) [RHS<=9]` | #119, #120 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #126 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #128 `phone <- (addr<=9, class<=2, name<=9, type<=9) [RHS<=8]` | #132, #156 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #131 `phone <- (addr<=9, class<=9, name<=9, type<=4) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #175 `phone <- (city<=7, name<=1) [RHS<=8]` | #140 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #143 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #191, #195, #196 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #148 `phone <- (city<=4, class<=3, name<=5) [RHS<=8]` | #192 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #153 `phone <- (addr<=8, city<=9, class<=8, name<=9, type<=8) [RHS<=8]` | #155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #180 `phone <- (addr<=6, class<=5, name<=9) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #171 `phone <- (addr<=5, class<=3, type<=9) [RHS<=8]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #200, #206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #238 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #203 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #208 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #218, #250, #256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #217, #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #219 `phone <- (addr<=7, class<=4, name<=9, type<=5) [RHS<=7]` | #220, #230 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #222 `phone <- (addr<=4, class<=8, name<=9, type<=5) [RHS<=7]` | #228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #223 `phone <- (addr<=6, class<=9, name<=9, type<=2) [RHS<=7]` | #225, #246, #251 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #247, #249, #254 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #226 `phone <- (addr<=8, class<=9, name<=6, type<=5) [RHS<=7]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #276 `phone <- (city<=7, name<=0) [RHS<=7]` | #234, #274 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #235 `phone <- (city<=7, class<=9, name<=3) [RHS<=7]` | #237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #258 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #259 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #252 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #260 `phone <- (addr<=7, city<=4, class<=1, name<=8) [RHS<=7]` | #253, #255, #261 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #279 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #293 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #294 `phone <- (addr<=6, class<=4, name<=9, type<=1) [RHS<=6]` | #296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #298 `phone <- (addr<=6, class<=7, name<=6, type<=4) [RHS<=6]` | #300, #305, #307 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #299 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #308 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #309 `phone <- (addr<=2, city<=4, class<=9, name<=7) [RHS<=6]` | #302 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #315 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #314 `phone <- (addr<=1, class<=4) [RHS<=6]` | #312 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #346 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #347 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #357 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #374 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #362, #375 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #372 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #385 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #376, #377 | condizione ridondante × 2 |
| RHS=class, soglia 4 | #396 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #397 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #398 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #401 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #414, #424, #425 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #423, #426, #427 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #411 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #428 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=class, soglia 0 | #430 `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]` | #435, #441, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=class, soglia 0 | #431 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #432, #433, #436, #437, #440, #442, #444 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 165 |
| 110 | `phone <- (addr<=6, class<=7) [RHS<=9]` | 170 |

Copertura: Cov(A→B) = 46.67%, Cov(B→A) = 74.04%; il minimo è 46.67%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 326 regole riduce il termine quadratico di circa **1.9 volte** ((445/326)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 49 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_4/soglia_9/rfd_potate_restaurant_518_4_soglia_9.csv`
