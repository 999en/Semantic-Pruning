# Potatura semantica delle RFD — restaurant_259_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_259_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 295 |
| RFD rimosse | 150 |
| Riduzione | 33.7% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 295 |
| Cluster con più di una RFD | 80 |
| Cluster da una sola RFD | 215 |
| RFD con donor set vuoto (non fuse) | 86 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.28x |

## Lettura del risultato

La riduzione è 33.7% (150 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 80 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #106 `phone <- (city<=5, name<=3) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 79 | `phone <- (city<=6, name<=3, type<=9) [RHS<=9]` | 3 | 17 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 106 | `phone <- (city<=5, name<=3) [RHS<=9]` | 2 | 21 | 0.0000 | 0.0000 | **rappresentante** |

La regola #79 ha 3 attributi LHS contro 2 di #106, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #266 `phone <- (addr<=5, name<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 266 | `phone <- (addr<=5, name<=3) [RHS<=7]` | 2 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 267 | `phone <- (addr<=0, name<=9) [RHS<=7]` | 2 | 5 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #266 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #267 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #11 `city <- (addr<=9, class<=6, name<=9, type<=4) [RHS<=5]` | #33, #35 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #12 `city <- (addr<=9, class<=9, name<=7, type<=5) [RHS<=5]` | #16, #34 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #14 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #15 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #18 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #19 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #24 `city <- (name<=9, phone<=2, type<=5) [RHS<=5]` | #37, #38 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #45 `city <- (addr<=9, class<=0, type<=5) [RHS<=5]` | #48, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #51 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #60 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #65 `city <- (class<=9, name<=6, phone<=5, type<=5) [RHS<=5]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #77 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #78 `phone <- (addr<=9, class<=9, name<=9, type<=9) [RHS<=9]` | #91 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #79 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #85 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #86 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #87 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | #119, #120 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #88 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #114, #115 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #95 `phone <- (addr<=6, name<=5) [RHS<=9]` | #89 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #90 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #121 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #93 `phone <- (name<=1, type<=9) [RHS<=9]` | #107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #102 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #112 `phone <- (addr<=9, class<=9, name<=6) [RHS<=9]` | #122 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #124, #126 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #150 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #130, #161 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #153, #156 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #135 `phone <- (addr<=7, class<=8, name<=9, type<=7) [RHS<=8]` | #133, #134, #155 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #174 `phone <- (city<=4, name<=3) [RHS<=8]` | #139 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #175 `phone <- (city<=7, name<=1) [RHS<=8]` | #140, #173 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #143 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #191, #195, #196 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #148, #189, #192 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #145 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #146, #190 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #164 `phone <- (addr<=1, name<=9) [RHS<=8]` | #149 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #166, #181 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #177 `phone <- (addr<=5, class<=9, name<=9) [RHS<=8]` | #180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #182 `phone <- (addr<=2, name<=9, type<=7) [RHS<=8]` | #184, #187 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #198 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #200, #206, #207 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #201 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #205, #208, #210 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #238 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #203 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #209 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #278 `phone <- (addr<=1, class<=9) [RHS<=7]` | #214, #268 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #217, #218, #220 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #225 `phone <- (addr<=8, class<=9, name<=9, type<=1) [RHS<=7]` | #229, #232 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #276 `phone <- (city<=7, name<=0) [RHS<=7]` | #234 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #235 `phone <- (city<=7, class<=9, name<=3) [RHS<=7]` | #237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #240, #244, #252, #253, #255, #257, #258, #259, #260, #261, #262 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #263 `phone <- (addr<=3, city<=4, class<=9, name<=9) [RHS<=7]` | #245, #248 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #270, #272, #273 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #267, #279, #280 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #285 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #291 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #309 `phone <- (addr<=2, city<=4, class<=9, name<=7) [RHS<=6]` | #302, #310 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #314, #315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #318 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #344 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #347 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #355, #356, #357 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #369 `phone <- (class<=9, name<=2, type<=5) [RHS<=2]` | #361 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #374 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #362, #375 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #366 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #372, #373 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #377 `phone <- (addr<=1, city<=4, class<=1, type<=8) [RHS<=1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #380 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #381, #388, #389 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #386 `phone <- (city<=4, class<=4, name<=3, type<=1) [RHS<=1]` | #387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #411, #412 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #416, #423, #426, #427, #428 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #413 `class <- (name<=8, phone<=2, type<=4) [RHS<=0]` | #414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #429 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #430 `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]` | #434, #435, #438, #439, #441, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=class, soglia 0 | #433 `class <- (addr<=9, name<=9, phone<=2, type<=5) [RHS<=0]` | #436, #440, #444 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 86 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 65 |

Copertura: Cov(A→B) = 54.65%, Cov(B→A) = 72.31%; il minimo è 54.65%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 295 regole riduce il termine quadratico di circa **2.3 volte** ((445/295)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 86 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_259_5/soglia_9/rfd_potate_restaurant_259_5_soglia_9.csv`
