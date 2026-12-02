# Potatura semantica delle RFD — restaurant_1555_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_1555_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 278 |
| RFD rimosse | 167 |
| Riduzione | 37.5% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 278 |
| Cluster con più di una RFD | 76 |
| Cluster da una sola RFD | 202 |
| RFD con donor set vuoto (non fuse) | 75 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.56x |

## Lettura del risultato

La riduzione è 37.5% (167 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 76 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 3 regole; rappresentante scelta: #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 71 | `phone <- (addr<=8, city<=9, class<=8, type<=8) [RHS<=9]` | 4 | 15 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 104 | `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | 3 | 49 | 0.1633 | 0.0000 | **rappresentante** |
| 105 | `phone <- (addr<=7, class<=7, type<=9) [RHS<=9]` | 3 | 45 | 0.3633 | 0.1633 | sbilanciata (somma distanze 0.3633 contro 0.1633) |

La regola #71 ha 4 attributi LHS contro 3 di #104, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=6. Cluster di 5 regole; rappresentante scelta: #292 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 291 | `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | 3 | 5 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |
| 292 | `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | 3 | 4 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #292 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #291 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 9 | #2 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #8 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #11 `city <- (addr<=9, class<=6, name<=9, type<=4) [RHS<=5]` | #13 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #36 `city <- (addr<=1, type<=5) [RHS<=5]` | #18, #19, #21, #24, #60 | condizione ridondante × 5 |
| RHS=city, soglia 5 | #20 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #23, #25 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #42 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #27 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #44 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #28, #30, #31, #32 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #39 `city <- (class<=9, name<=1, type<=6) [RHS<=5]` | #54 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #48 `city <- (addr<=9, name<=2, type<=5) [RHS<=5]` | #51, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #52 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #59 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #65 `city <- (class<=9, name<=6, phone<=5, type<=5) [RHS<=5]` | #66, #68 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71, #105 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #73, #77 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #78 `phone <- (addr<=9, class<=9, name<=9, type<=9) [RHS<=9]` | #91 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #79 `phone <- (city<=6, name<=3, type<=9) [RHS<=9]` | #85, #99 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #90 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #87, #89 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #97 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #102 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #120 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #119, #121 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #169 `phone <- (addr<=9, class<=1, type<=5) [RHS<=8]` | #126 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #140 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #129, #154, #159 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #131 `phone <- (addr<=9, class<=9, name<=9, type<=4) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #156, #158 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #135 `phone <- (addr<=7, class<=8, name<=9, type<=7) [RHS<=8]` | #153, #155, #160 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #139 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #143, #147, #189, #191, #195, #196 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #146 `phone <- (city<=7, class<=1, name<=5) [RHS<=8]` | #157, #184 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #148 `phone <- (city<=4, class<=3, name<=5) [RHS<=8]` | #192 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #150 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #181, #190 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #177 `phone <- (addr<=5, class<=9, name<=9) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #187 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #174 `phone <- (city<=4, name<=3) [RHS<=8]` | #193 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #235 `phone <- (city<=7, class<=9, name<=3) [RHS<=7]` | #198, #203, #204, #237, #238 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #200, #206, #209, #210, #211 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 7 | #201 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #202, #205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #212 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #244 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #213 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #286 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #214 `phone <- (addr<=2, city<=4, class<=9) [RHS<=7]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #217, #220, #230 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #234 `phone <- (city<=8, name<=0, type<=9) [RHS<=7]` | #236, #252 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #240 `phone <- (addr<=3, city<=4, name<=5) [RHS<=7]` | #280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #241 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #263 `phone <- (addr<=3, city<=4, class<=9, name<=9) [RHS<=7]` | #245 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #253, #257, #259, #260, #261, #262 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #255 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #267 `phone <- (addr<=0, name<=9) [RHS<=7]` | #258 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #270 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #271, #273 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #276, #285 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #282 `phone <- (addr<=2, name<=7, type<=2) [RHS<=7]` | #289 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #292 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #291, #302, #309, #315 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #293 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #312 `phone <- (addr<=1, class<=7, type<=9) [RHS<=6]` | #310 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #338 `phone <- (city<=4, class<=9, name<=2) [RHS<=5]` | #339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #344 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #345, #350 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #354 `phone <- (city<=4, name<=0) [RHS<=4]` | #355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #366 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #362 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #372, #373 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #374 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #377, #378, #380, #381, #385, #388, #389 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 4 | #396 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #397 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #398 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #400, #401 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=class, soglia 1 | #404 `class <- (name<=1, phone<=5) [RHS<=1]` | #402, #405 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #410, #411, #416, #422, #425, #426, #430, #434, #438, #439, #443 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #429 `class <- (city<=6, name<=0) [RHS<=0]` | #409, #412, #413, #414, #423, #427, #431, #432, #433, #436, #437, #440, #442, #444 | condizione ridondante × 14 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #424, #428, #435, #441 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 95 | `phone <- (addr<=6, name<=5) [RHS<=9]` | 180 |
| 110 | `phone <- (addr<=6, class<=7) [RHS<=9]` | 102 |

Copertura: Cov(A→B) = 17.07%, Cov(B→A) = 6.86%; il minimo è 6.86%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 278 regole riduce il termine quadratico di circa **2.6 volte** ((445/278)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 75 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1555_1/soglia_9/rfd_potate_restaurant_1555_1_soglia_9.csv`
