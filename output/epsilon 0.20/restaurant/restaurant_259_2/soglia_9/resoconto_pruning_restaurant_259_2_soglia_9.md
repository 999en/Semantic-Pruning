# Potatura semantica delle RFD — restaurant_259_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_259_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 270 |
| RFD rimosse | 175 |
| Riduzione | 39.3% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 270 |
| Cluster con più di una RFD | 79 |
| Cluster da una sola RFD | 191 |
| RFD con donor set vuoto (non fuse) | 16 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.72x |

## Lettura del risultato

La riduzione è 39.3% (175 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 79 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 4 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 30 | 0.2000 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 18 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 159 | `phone <- (addr<=9, city<=4, class<=9, name<=7) [RHS<=8]` | 4 | 21 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=7. Cluster di 10 regole; rappresentante scelta: #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 199 | `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | 4 | 5 | 0.8000 | 0.0000 | **rappresentante** |
| 200 | `phone <- (city<=8, class<=5, name<=4, type<=5) [RHS<=7]` | 4 | 5 | 0.8000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 201 | `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | 4 | 4 | 1.6000 | 0.2000 | sbilanciata (somma distanze 1.6000 contro 0.8000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #199 ha la somma di distanze minima (0.8000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #201 (1.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #16 `city <- (addr<=9, class<=9, name<=8, type<=4) [RHS<=5]` | #11, #34 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #13 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #33 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #14 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #15 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #21 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #65 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #24 `city <- (name<=9, phone<=2, type<=5) [RHS<=5]` | #25, #37, #38, #45, #47, #48, #51, #60, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=city, soglia 5 | #39 `city <- (class<=9, name<=1, type<=6) [RHS<=5]` | #26, #54 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #43 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #27, #42 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #49 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #64 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #52 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #59 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71, #105 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #77 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #85 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #86 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #87 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | #90 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #107, #117 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #118 `phone <- (class<=5, name<=4) [RHS<=9]` | #97 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #121 `phone <- (addr<=8, city<=9, name<=5, type<=9) [RHS<=9]` | #119, #120 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #126, #170 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157, #159 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #130 `phone <- (addr<=7, class<=6, name<=9, type<=9) [RHS<=8]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #156 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #136 `phone <- (addr<=7, class<=9, name<=9, type<=5) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #137 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #145 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #175 `phone <- (city<=7, name<=1) [RHS<=8]` | #147 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #150 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #153 `phone <- (addr<=8, city<=9, class<=8, name<=9, type<=8) [RHS<=8]` | #155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #180 `phone <- (addr<=6, class<=5, name<=9) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #171 `phone <- (addr<=5, class<=3, type<=9) [RHS<=8]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #184 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #195 `phone <- (city<=6, class<=9, name<=4, type<=9) [RHS<=8]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #200, #201, #205, #206, #207, #208, #209, #210, #211 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 4 |
| RHS=phone, soglia 7 | #238 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #204 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #214 `phone <- (addr<=2, city<=4, class<=9) [RHS<=7]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #283 `phone <- (addr<=4, name<=4, type<=5) [RHS<=7]` | #215, #216, #226, #231, #242, #256 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #282 `phone <- (addr<=2, name<=7, type<=2) [RHS<=7]` | #217, #218, #227, #229 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #219 `phone <- (addr<=7, class<=4, name<=9, type<=5) [RHS<=7]` | #222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #220 `phone <- (addr<=9, class<=3, name<=9, type<=3) [RHS<=7]` | #223, #225, #228, #230, #251 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #221 `phone <- (addr<=5, class<=9, name<=8, type<=4) [RHS<=7]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #254 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #276 `phone <- (city<=7, name<=0) [RHS<=7]` | #235, #237, #274, #285 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #246 `phone <- (addr<=9, city<=4, class<=9, name<=9, type<=2) [RHS<=7]` | #247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #259 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #252 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #253 `phone <- (addr<=9, city<=4, class<=1, name<=9, type<=6) [RHS<=7]` | #255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #279, #281 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #270 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #286 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #314 `phone <- (addr<=1, class<=4) [RHS<=6]` | #291, #312 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #293 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #295, #297, #298, #300 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 6 | #294 `phone <- (addr<=6, class<=4, name<=9, type<=1) [RHS<=6]` | #296, #299 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #309 `phone <- (addr<=2, city<=4, class<=9, name<=7) [RHS<=6]` | #302, #310 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #303 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #304 `phone <- (addr<=6, city<=4, class<=4, name<=9, type<=1) [RHS<=6]` | #306, #308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #318 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #319, #322 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #348 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | #320, #321, #323, #324, #325, #326, #327, #328, #329, #330, #331, #332, #333, #334, #335, #336, #337 | condizione ridondante × 17 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #344 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #345, #350 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 5 | #346 `phone <- (addr<=2, class<=9, name<=5) [RHS<=5]` | #347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #358 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #361 `phone <- (city<=8, class<=4, name<=3, type<=1) [RHS<=2]` | #362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #363 `phone <- (addr<=9, class<=1, name<=3, type<=4) [RHS<=2]` | #364, #365 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 2 | #366 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #372 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #374 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #377 `phone <- (addr<=1, city<=4, class<=1, type<=8) [RHS<=1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #388 `phone <- (addr<=3, city<=4, name<=3, type<=9) [RHS<=1]` | #389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 4 | #396 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #397 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #398 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #401 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #409, #411, #412, #413, #414, #416, #422, #424, #425, #428, #430, #431, #432, #433, #436, #437, #438, #440, #441, #442, #443, #444 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #423, #426, #427 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #434 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #435, #439 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 180 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 164 |

Copertura: Cov(A→B) = 69.44%, Cov(B→A) = 76.22%; il minimo è 69.44%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 270 regole riduce il termine quadratico di circa **2.7 volte** ((445/270)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 16 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_259_2/soglia_9/rfd_potate_restaurant_259_2_soglia_9.csv`
