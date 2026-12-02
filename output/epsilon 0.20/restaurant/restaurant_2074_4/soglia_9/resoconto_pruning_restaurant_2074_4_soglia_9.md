# Potatura semantica delle RFD — restaurant_2074_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_2074_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 304 |
| RFD rimosse | 141 |
| Riduzione | 31.7% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 304 |
| Cluster con più di una RFD | 47 |
| Cluster da una sola RFD | 257 |
| RFD con donor set vuoto (non fuse) | 205 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.14x |

## Lettura del risultato

La riduzione è 31.7% (141 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 47 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=7. Cluster di 3 regole; rappresentante scelta: #266 `phone <- (addr<=5, name<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 266 | `phone <- (addr<=5, name<=3) [RHS<=7]` | 2 | 33 | 0.2000 | 0.0000 | **rappresentante** |
| 279 | `phone <- (addr<=9, class<=9, name<=3) [RHS<=7]` | 3 | 7 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #279 ha 3 attributi LHS contro 2 di #266, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #421 `class <- (addr<=3, name<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 419 | `class <- (name<=2, phone<=3) [RHS<=0]` | 2 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.4370) |
| 420 | `class <- (name<=3, phone<=2) [RHS<=0]` | 2 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.4370) |
| 421 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 27 | 0.4370 | 0.0000 | **rappresentante** |
| 422 | `class <- (addr<=9, name<=2) [RHS<=0]` | 2 | 27 | 0.4370 | 0.0370 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #421 ha la somma di distanze minima (0.4370). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #419 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #42 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #11, #12, #13, #14, #15, #16, #43, #51, #52 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #36 `city <- (addr<=1, type<=5) [RHS<=5]` | #17, #38, #39, #44, #45, #46, #55 | condizione ridondante × 7 |
| RHS=city, soglia 5 | #37 `city <- (class<=9, name<=2, type<=5) [RHS<=5]` | #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #40 `city <- (addr<=6, class<=9, type<=4) [RHS<=5]` | #41 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #48 `city <- (addr<=9, name<=2, type<=5) [RHS<=5]` | #54 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #75 `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | #72, #73, #74 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #110 `phone <- (addr<=6, class<=7) [RHS<=9]` | #76 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #97 `phone <- (class<=9, name<=4, type<=9) [RHS<=9]` | #78, #98, #99, #111 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #85, #86 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #89 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #87, #90, #119, #120, #121 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #88 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #115, #122 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #93 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #117 `phone <- (class<=9, name<=3) [RHS<=9]` | #114 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #181 `phone <- (addr<=9, class<=9, name<=4) [RHS<=8]` | #128, #132, #184 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #178 `phone <- (addr<=9, class<=5, name<=6) [RHS<=8]` | #129, #130, #179 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #131, #136, #168, #170, #185 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #171 `phone <- (addr<=5, class<=3, type<=9) [RHS<=8]` | #133, #134, #177, #180, #187 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #135 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #143 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #144, #145, #175 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #146 `phone <- (city<=7, class<=1, name<=5) [RHS<=8]` | #147, #148, #149 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #160 `phone <- (addr<=8, city<=4, class<=9, name<=9) [RHS<=8]` | #161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #162 `phone <- (addr<=1, type<=7) [RHS<=8]` | #176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #212 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #213, #214, #235, #236, #237, #238, #239, #241, #257, #258, #260, #261, #262, #263 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6; sbilanciata × 2 |
| RHS=phone, soglia 7 | #271 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #215, #216, #217, #218, #219, #220, #221, #224, #226, #230, #231, #232 | condizione ridondante × 12 |
| RHS=phone, soglia 7 | #275 `phone <- (city<=4, name<=2) [RHS<=7]` | #259 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #268, #277, #278 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #279, #281 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #267 `phone <- (addr<=0, name<=9) [RHS<=7]` | #280 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #283 `phone <- (addr<=4, name<=4, type<=5) [RHS<=7]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #285 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #313 `phone <- (city<=4, name<=1) [RHS<=6]` | #291, #292, #309, #310 | condizione ridondante × 4 |
| RHS=phone, soglia 6 | #293 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #295, #298, #300 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #312, #314, #315 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 5 | #338 `phone <- (city<=4, class<=9, name<=2) [RHS<=5]` | #350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #339, #342, #343, #345, #346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #348 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #347 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #354, #358 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #355, #356, #357 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #362, #368, #370, #372, #373, #374, #375 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #419, #420, #422 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 95 | `phone <- (addr<=6, name<=5) [RHS<=9]` | 180 |
| 96 | `phone <- (addr<=2, name<=9) [RHS<=9]` | 92 |

Copertura: Cov(A→B) = 20.56%, Cov(B→A) = 40.22%; il minimo è 20.56%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 304 regole riduce il termine quadratico di circa **2.1 volte** ((445/304)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 205 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_4/soglia_9/rfd_potate_restaurant_2074_4_soglia_9.csv`
