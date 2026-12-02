# Potatura semantica delle RFD — restaurant_1037_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_1037_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 268 |
| RFD rimosse | 177 |
| Riduzione | 39.8% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 268 |
| Cluster con più di una RFD | 76 |
| Cluster da una sola RFD | 192 |
| RFD con donor set vuoto (non fuse) | 30 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.76x |

## Lettura del risultato

La riduzione è 39.8% (177 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 76 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 4 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 23 | 0.1667 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 10 | 0.1667 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 159 | `phone <- (addr<=9, city<=4, class<=9, name<=7) [RHS<=8]` | 4 | 21 | 0.5000 | 0.1667 | sbilanciata (somma distanze 0.5000 contro 0.1667) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 9 regole; rappresentante scelta: #429 `class <- (city<=6, name<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 421 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 21 | 0.5121 | 0.0667 | sbilanciata (somma distanze 0.5121 contro 0.1333) |
| 422 | `class <- (addr<=9, name<=2) [RHS<=0]` | 2 | 22 | 0.5121 | 0.0667 | sbilanciata (somma distanze 0.5121 contro 0.1333) |
| 429 | `class <- (city<=6, name<=0) [RHS<=0]` | 2 | 15 | 0.1333 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #429 ha la somma di distanze minima (0.1333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #421 (0.5121). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #11 `city <- (addr<=9, class<=6, name<=9, type<=4) [RHS<=5]` | #13, #33, #35 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #12 `city <- (addr<=9, class<=9, name<=7, type<=5) [RHS<=5]` | #16 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #14 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #17 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #15 `city <- (addr<=8, class<=4, name<=8, type<=5) [RHS<=5]` | #34 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #44 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #28 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #37 `city <- (class<=9, name<=2, type<=5) [RHS<=5]` | #38 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #45 `city <- (addr<=9, class<=0, type<=5) [RHS<=5]` | #48 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #49 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #64 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #105 `phone <- (addr<=7, class<=7, type<=9) [RHS<=9]` | #73 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #103 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #74 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #77 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #85 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #86 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #90 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #87, #89 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #119 `phone <- (addr<=9, city<=9, name<=5, type<=8) [RHS<=9]` | #120, #121 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #123 `phone <- (addr<=8, city<=4, class<=5, type<=9) [RHS<=8]` | #125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #124 `phone <- (addr<=9, city<=4, class<=5, type<=5) [RHS<=8]` | #126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157, #159 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #156 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #134 `phone <- (addr<=6, class<=8, name<=9, type<=9) [RHS<=8]` | #133, #155 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #136 `phone <- (addr<=7, class<=9, name<=9, type<=5) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #189 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #145, #146, #147, #175 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #148 `phone <- (city<=4, class<=3, name<=5) [RHS<=8]` | #192 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #163 `phone <- (addr<=2, name<=7) [RHS<=8]` | #149 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #150, #181 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #180 `phone <- (addr<=6, class<=5, name<=9) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #171 `phone <- (addr<=5, class<=3, type<=9) [RHS<=8]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #184 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #195 `phone <- (city<=6, class<=9, name<=4, type<=9) [RHS<=8]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #198 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #233 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #199, #200, #206 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #213 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #261, #263 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #216, #242, #243, #256 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #217 `phone <- (addr<=9, class<=2, name<=9, type<=4) [RHS<=7]` | #218, #232 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #219 `phone <- (addr<=7, class<=4, name<=9, type<=5) [RHS<=7]` | #249 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #220 `phone <- (addr<=9, class<=3, name<=9, type<=3) [RHS<=7]` | #225, #229, #230, #246, #247 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #290 `phone <- (addr<=1, city<=4, name<=9, type<=3) [RHS<=7]` | #221, #228, #251 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #222, #226, #227, #231, #250, #272 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #223 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #254 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #234 `phone <- (city<=8, name<=0, type<=9) [RHS<=7]` | #258 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #285 `phone <- (class<=9, name<=2) [RHS<=7]` | #235, #237, #274, #276 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=phone, soglia 7 | #236 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #252, #257, #260 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #244 `phone <- (addr<=7, city<=4, class<=4, name<=9, type<=6) [RHS<=7]` | #253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #262 `phone <- (addr<=5, city<=4, class<=9, name<=6) [RHS<=7]` | #245, #248 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #267, #279, #280 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #270 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #277 `phone <- (addr<=2, class<=2) [RHS<=7]` | #278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #286 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #314 `phone <- (addr<=1, class<=4) [RHS<=6]` | #291, #315 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #292 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #302, #309, #310, #312 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 6 | #316 `phone <- (addr<=1, name<=9, type<=2) [RHS<=6]` | #293, #294, #295, #296, #297, #299, #306 | condizione ridondante × 7 |
| RHS=phone, soglia 6 | #298 `phone <- (addr<=6, class<=7, name<=6, type<=4) [RHS<=6]` | #304, #308 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #303 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #305, #307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #344 `phone <- (addr<=2, class<=9, type<=2) [RHS<=5]` | #320, #321, #323, #324, #326, #327, #328, #330, #331, #332, #333, #334, #335, #336, #348 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #322 `phone <- (addr<=9, class<=9, name<=3, type<=4) [RHS<=5]` | #329, #337 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #338 `phone <- (city<=4, class<=9, name<=2) [RHS<=5]` | #339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346, #350 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #347 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #357, #358 | condizione ridondante × 2 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #372 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #362, #373 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 2 | #363 `phone <- (addr<=9, class<=1, name<=3, type<=4) [RHS<=2]` | #364, #365 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 2 | #366 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #374 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #385 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #377, #381 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #380 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #388, #389 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #429 `class <- (city<=6, name<=0) [RHS<=0]` | #407, #408, #417, #418, #419, #420, #421, #422 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #414, #424, #425, #431, #432, #433, #436, #437, #440, #442, #444 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #411, #416, #423, #426, #427, #428, #430, #434, #435, #438, #441, #443 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 141 |
| 110 | `phone <- (addr<=6, class<=7) [RHS<=9]` | 187 |

Copertura: Cov(A→B) = 41.84%, Cov(B→A) = 64.84%; il minimo è 41.84%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 268 regole riduce il termine quadratico di circa **2.8 volte** ((445/268)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 30 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1037_4/soglia_9/rfd_potate_restaurant_1037_4_soglia_9.csv`
