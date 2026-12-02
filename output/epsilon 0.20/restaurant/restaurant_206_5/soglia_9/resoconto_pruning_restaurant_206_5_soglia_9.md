# Potatura semantica delle RFD — restaurant_206_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_206_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 277 |
| RFD rimosse | 168 |
| Riduzione | 37.8% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 277 |
| Cluster con più di una RFD | 74 |
| Cluster da una sola RFD | 203 |
| RFD con donor set vuoto (non fuse) | 12 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.58x |

## Lettura del risultato

La riduzione è 37.8% (168 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 74 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 4 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 43 | 0.1622 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 36 | 0.1622 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 159 | `phone <- (addr<=9, city<=4, class<=9, name<=7) [RHS<=8]` | 4 | 38 | 0.4865 | 0.1622 | sbilanciata (somma distanze 0.4865 contro 0.1622) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=8. Cluster di 4 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 43 | 0.1622 | 0.0000 | **rappresentante** |
| 159 | `phone <- (addr<=9, city<=4, class<=9, name<=7) [RHS<=8]` | 4 | 38 | 0.4865 | 0.1622 | sbilanciata (somma distanze 0.4865 contro 0.1622) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #129 ha la somma di distanze minima (0.1622). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #159 (0.4865). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #12 `city <- (addr<=9, class<=9, name<=7, type<=5) [RHS<=5]` | #16, #34 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #13 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #33 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #46 `city <- (addr<=3, class<=9, type<=5) [RHS<=5]` | #15 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #19 `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | #37, #38, #67 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #24 `city <- (name<=9, phone<=2, type<=5) [RHS<=5]` | #25, #69 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #45 `city <- (addr<=9, class<=0, type<=5) [RHS<=5]` | #48 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71, #105 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #90 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #87, #89 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #102 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #115 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #122 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #121 `phone <- (addr<=8, city<=9, name<=5, type<=9) [RHS<=9]` | #119, #120 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #126 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157, #159 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #156 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #133 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #155 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #140 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #187 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #181 `phone <- (addr<=9, class<=9, name<=4) [RHS<=8]` | #191 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #190, #192 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #195 `phone <- (city<=6, class<=9, name<=4, type<=9) [RHS<=8]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #200, #206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #201 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #238 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #203 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #208 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #209 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #217, #218, #220, #242, #256 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #222 `phone <- (addr<=4, class<=8, name<=9, type<=5) [RHS<=7]` | #228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #249, #254 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #225 `phone <- (addr<=8, class<=9, name<=9, type<=1) [RHS<=7]` | #229, #246 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #226 `phone <- (addr<=8, class<=9, name<=6, type<=5) [RHS<=7]` | #231, #250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #233 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #227 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #230 `phone <- (addr<=8, class<=4, name<=9, type<=3) [RHS<=7]` | #232, #247 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #235 `phone <- (city<=7, class<=9, name<=3) [RHS<=7]` | #237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #239 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #259 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #252 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #257 `phone <- (addr<=9, city<=4, class<=1, name<=6) [RHS<=7]` | #260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #279 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #277 `phone <- (addr<=2, class<=2) [RHS<=7]` | #268 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #272 `phone <- (addr<=4, class<=2, type<=5) [RHS<=7]` | #270, #273 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #276, #285 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #282 `phone <- (addr<=2, name<=7, type<=2) [RHS<=7]` | #289, #290 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #314 `phone <- (addr<=1, class<=4) [RHS<=6]` | #291, #312 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #293 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #295, #300, #305, #307 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 6 | #301 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #294, #296, #297, #299, #303, #304, #308, #317 | condizione ridondante × 8 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #315 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #348 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | #318, #319, #320, #321, #322, #323, #324, #325, #326, #327, #328, #329, #330, #331, #332, #333, #334, #335, #336, #337 | condizione ridondante × 20 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #344 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346, #347, #349 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #345, #350 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #357 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #356, #358 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #369 `phone <- (class<=9, name<=2, type<=5) [RHS<=2]` | #361, #363, #364, #365 | condizione ridondante × 4 |
| RHS=phone, soglia 2 | #370 `phone <- (addr<=0, name<=0) [RHS<=2]` | #362, #374 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #368 `phone <- (class<=9, name<=0, type<=9) [RHS<=2]` | #366, #375 | sbilanciata × 2 |
| RHS=phone, soglia 2 | #372 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #377 `phone <- (addr<=1, city<=4, class<=1, type<=8) [RHS<=1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #389 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #380 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #381, #388 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #386 `phone <- (city<=4, class<=4, name<=3, type<=1) [RHS<=1]` | #382, #383, #384, #387 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 4 | #396 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #397 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #398 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #401 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #422, #430, #434, #435, #438, #439, #441, #443 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #414, #424, #425 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #411, #416, #423, #426, #427, #428 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #431 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #432, #433, #436, #437, #440, #442, #444 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 156 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 143 |

Copertura: Cov(A→B) = 72.44%, Cov(B→A) = 79.02%; il minimo è 72.44%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 277 regole riduce il termine quadratico di circa **2.6 volte** ((445/277)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_206_5/soglia_9/rfd_potate_restaurant_206_5_soglia_9.csv`
