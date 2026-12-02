# Potatura semantica delle RFD — restaurant_518_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_518_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 320 |
| RFD rimosse | 125 |
| Riduzione | 28.1% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 320 |
| Cluster con più di una RFD | 65 |
| Cluster da una sola RFD | 255 |
| RFD con donor set vuoto (non fuse) | 68 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.93x |

## Lettura del risultato

La riduzione è 28.1% (125 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 65 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 25 | 0.0000 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 17 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=5. Cluster di 8 regole; rappresentante scelta: #19 `city <- (name<=3, phone<=5, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 18 | `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | 3 | 6 | 1.3000 | 0.1667 | sbilanciata (somma distanze 1.3000 contro 0.1667) |
| 19 | `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | 3 | 5 | 0.1667 | 0.0000 | **rappresentante** |
| 24 | `city <- (name<=9, phone<=2, type<=5) [RHS<=5]` | 3 | 5 | 0.1667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 37 | `city <- (class<=9, name<=2, type<=5) [RHS<=5]` | 3 | 5 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.1667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #19 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #18 (1.3000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #16 `city <- (addr<=9, class<=9, name<=8, type<=4) [RHS<=5]` | #12, #34 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #19 `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | #18, #24, #25, #37, #38, #67, #69 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #43 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #27 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #44 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #28 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #47 `city <- (addr<=9, phone<=2, type<=5) [RHS<=5]` | #48, #51, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #65 `city <- (class<=9, name<=6, phone<=5, type<=5) [RHS<=5]` | #68 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #87 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | #90 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #95 `phone <- (addr<=6, name<=5) [RHS<=9]` | #89 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #107, #117 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #114 `phone <- (addr<=9, name<=3, type<=7) [RHS<=9]` | #115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #119 `phone <- (addr<=9, city<=9, name<=5, type<=8) [RHS<=9]` | #120, #121 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #156 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #134 `phone <- (addr<=6, class<=8, name<=9, type<=9) [RHS<=8]` | #155 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #140 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #142 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #185, #186 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #146 `phone <- (city<=7, class<=1, name<=5) [RHS<=8]` | #148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #147, #175 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #150, #181 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #180 `phone <- (addr<=6, class<=5, name<=9) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #184 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #191 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #195 `phone <- (city<=6, class<=9, name<=4, type<=9) [RHS<=8]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #210 `phone <- (city<=7, class<=3, name<=6, type<=4) [RHS<=7]` | #211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #242 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #217 `phone <- (addr<=9, class<=2, name<=9, type<=4) [RHS<=7]` | #220, #230 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #218 `phone <- (addr<=9, class<=3, name<=8, type<=4) [RHS<=7]` | #256 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #219 `phone <- (addr<=7, class<=4, name<=9, type<=5) [RHS<=7]` | #244 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #223 `phone <- (addr<=6, class<=9, name<=9, type<=2) [RHS<=7]` | #225, #246, #251 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #247, #254 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #231 `phone <- (addr<=9, class<=9, name<=5, type<=5) [RHS<=7]` | #250 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #233, #282, #283, #289, #290 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #234 `phone <- (city<=8, name<=0, type<=9) [RHS<=7]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #235, #237, #276, #285 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=phone, soglia 7 | #275 `phone <- (city<=4, name<=2) [RHS<=7]` | #238 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #258, #261 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #245 `phone <- (addr<=4, city<=4, class<=8, name<=9, type<=7) [RHS<=7]` | #248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #279 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #277 `phone <- (addr<=2, class<=2) [RHS<=7]` | #278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #292 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #309, #310 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #294 `phone <- (addr<=6, class<=4, name<=9, type<=1) [RHS<=6]` | #304 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #299 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #308 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #301 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #315 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #348 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #347 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #357 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #358 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #374 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #362 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #366 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #377 `phone <- (addr<=1, city<=4, class<=1, type<=8) [RHS<=1]` | #381, #388 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #385, #389 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 4 | #396 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #397 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #398 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #401 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #407, #408, #418, #419, #420, #421, #422, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #414, #424, #425, #431, #432, #433, #436, #437, #440, #442, #444 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #411, #423, #427, #428, #430, #434, #435, #438, #441, #443 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #416 `class <- (name<=7, phone<=1, type<=8) [RHS<=0]` | #426 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 225 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 173 |

Copertura: Cov(A→B) = 58.22%, Cov(B→A) = 75.72%; il minimo è 58.22%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 320 regole riduce il termine quadratico di circa **1.9 volte** ((445/320)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 68 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_2/soglia_9/rfd_potate_restaurant_518_2_soglia_9.csv`
