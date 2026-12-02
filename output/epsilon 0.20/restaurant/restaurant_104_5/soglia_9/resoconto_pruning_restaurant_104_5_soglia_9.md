# Potatura semantica delle RFD — restaurant_104_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_104_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 248 |
| RFD rimosse | 197 |
| Riduzione | 44.3% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 248 |
| Cluster con più di una RFD | 86 |
| Cluster da una sola RFD | 162 |
| RFD con donor set vuoto (non fuse) | 34 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.22x |

## Lettura del risultato

La riduzione è 44.3% (197 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 86 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 14 | 0.0000 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 13 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 7 regole; rappresentante scelta: #430 `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 430 | `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]` | 4 | 5 | 0.3333 | 0.0000 | **rappresentante** |
| 434 | `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | 4 | 5 | 0.3333 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 435 | `class <- (addr<=7, name<=9, phone<=2, type<=8) [RHS<=0]` | 4 | 6 | 0.8333 | 0.1667 | sbilanciata (somma distanze 0.8333 contro 0.3333) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #430 ha la somma di distanze minima (0.3333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #435 (0.8333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 9 | #4 `city <- (addr<=5, phone<=4, type<=5) [RHS<=9]` | #5 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #11 `city <- (addr<=9, class<=6, name<=9, type<=4) [RHS<=5]` | #16, #34 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #12 `city <- (addr<=9, class<=9, name<=7, type<=5) [RHS<=5]` | #13, #14, #15, #33, #35 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=city, soglia 5 | #21 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #65, #68, #69 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39, #54 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #27 `city <- (addr<=9, class<=4, phone<=7, type<=4) [RHS<=5]` | #29 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #43 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #32 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #40 `city <- (addr<=6, class<=9, type<=4) [RHS<=5]` | #41 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #44 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #59 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #51 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #52, #60 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71, #103 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #73, #74 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #77 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #95 `phone <- (addr<=6, name<=5) [RHS<=9]` | #87, #89, #90 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #113 `phone <- (addr<=6, class<=9, name<=9) [RHS<=9]` | #91 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #93 `phone <- (name<=1, type<=9) [RHS<=9]` | #107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #115 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #122 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #117 `phone <- (class<=9, name<=3) [RHS<=9]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #120 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #119, #121 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #126, #167, #170 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #130 `phone <- (addr<=7, class<=6, name<=9, type<=9) [RHS<=8]` | #135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #131 `phone <- (addr<=9, class<=9, name<=9, type<=4) [RHS<=8]` | #136, #152 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #156 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #134 `phone <- (addr<=6, class<=8, name<=9, type<=9) [RHS<=8]` | #153, #155 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #174 `phone <- (city<=4, name<=3) [RHS<=8]` | #139 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #175 `phone <- (city<=7, name<=1) [RHS<=8]` | #140 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #147 `phone <- (city<=8, class<=9, name<=3) [RHS<=8]` | #143, #196 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #145 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #150 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #180 `phone <- (addr<=6, class<=5, name<=9) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #185, #186, #188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #184 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #190 `phone <- (city<=7, class<=1, name<=6, type<=8) [RHS<=8]` | #192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #191 `phone <- (city<=8, class<=9, name<=4, type<=7) [RHS<=8]` | #195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #200, #206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #201 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #202, #208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #238 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #203 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #236 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #204 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #205 `phone <- (city<=7, class<=1, name<=8, type<=5) [RHS<=7]` | #209, #210, #211 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #214 `phone <- (addr<=2, city<=4, class<=9) [RHS<=7]` | #241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #215, #216, #217, #218, #221, #226, #227, #231, #242, #256, #283 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #219 `phone <- (addr<=7, class<=4, name<=9, type<=5) [RHS<=7]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #220, #282, #284 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #222 `phone <- (addr<=4, class<=8, name<=9, type<=5) [RHS<=7]` | #228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #223 `phone <- (addr<=6, class<=9, name<=9, type<=2) [RHS<=7]` | #225, #251 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #254 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #229 `phone <- (addr<=8, class<=9, name<=8, type<=2) [RHS<=7]` | #230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #234 `phone <- (city<=8, name<=0, type<=9) [RHS<=7]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #235, #237, #274, #276, #285 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #257, #260 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #245 `phone <- (addr<=4, city<=4, class<=8, name<=9, type<=7) [RHS<=7]` | #248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #246 `phone <- (addr<=9, city<=4, class<=9, name<=9, type<=2) [RHS<=7]` | #247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #259 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #252 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #279 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #267 `phone <- (addr<=0, name<=9) [RHS<=7]` | #277, #278, #280 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #270 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #272, #273 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #291, #314, #315 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #292 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #302, #309, #310 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #293 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #295, #298, #300 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #294 `phone <- (addr<=6, class<=4, name<=9, type<=1) [RHS<=6]` | #297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #318 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #344 `phone <- (addr<=2, class<=9, type<=2) [RHS<=5]` | #320, #321, #326, #327, #328, #330, #331, #332, #334, #335, #336, #337, #348 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #322, #323, #324, #325, #329, #333, #345 | condizione ridondante × 7 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346, #350 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #347, #349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #353 `phone <- (addr<=9, name<=2) [RHS<=4]` | #352, #356 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #357, #358 | condizione ridondante × 2 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #372 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #362, #373 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #371 `phone <- (addr<=1, class<=9, type<=5) [RHS<=2]` | #363, #364 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #366, #368, #375 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #380 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #377, #378, #381 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #386 `phone <- (city<=4, class<=4, name<=3, type<=1) [RHS<=1]` | #387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 4 | #396 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #397 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #400 `class <- (addr<=2, phone<=1, type<=8) [RHS<=2]` | #398, #401 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=class, soglia 1 | #404 `class <- (name<=1, phone<=5) [RHS<=1]` | #402 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #407, #408, #418, #419, #420, #421, #422, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2; sbilanciata × 2 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #414, #424, #425, #431, #432, #433, #436, #437, #440, #442, #444 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #416, #423, #426, #427, #428 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #430 `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]` | #434, #435, #438, #439, #441, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 69 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 89 |

Copertura: Cov(A→B) = 79.71%, Cov(B→A) = 61.80%; il minimo è 61.80%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 248 regole riduce il termine quadratico di circa **3.2 volte** ((445/248)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 34 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_104_5/soglia_9/rfd_potate_restaurant_104_5_soglia_9.csv`
