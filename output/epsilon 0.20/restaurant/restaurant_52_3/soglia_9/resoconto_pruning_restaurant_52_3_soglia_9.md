# Potatura semantica delle RFD — restaurant_52_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_52_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 292 |
| RFD rimosse | 153 |
| Riduzione | 34.4% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 292 |
| Cluster con più di una RFD | 44 |
| Cluster da una sola RFD | 248 |
| RFD con donor set vuoto (non fuse) | 167 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.32x |

## Lettura del risultato

La riduzione è 34.4% (153 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 44 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 4 | 0.0000 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #11 `city <- (addr<=9, class<=6, name<=9, type<=4) [RHS<=5]` | #33 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #16 `city <- (addr<=9, class<=9, name<=8, type<=4) [RHS<=5]` | #34 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #36 `city <- (addr<=1, type<=5) [RHS<=5]` | #49, #50, #55 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #40 `city <- (addr<=6, class<=9, type<=4) [RHS<=5]` | #41 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #52 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #59, #61 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #73 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #85 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #86 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #87, #88, #89, #90, #107, #112, #117 | condizione ridondante × 7 |
| RHS=phone, soglia 9 | #93 `phone <- (name<=1, type<=9) [RHS<=9]` | #114, #115, #119, #120, #121, #122 | condizione ridondante × 6 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #123 `phone <- (addr<=8, city<=4, class<=5, type<=9) [RHS<=8]` | #125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #124 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #126 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #128 `phone <- (addr<=9, class<=2, name<=9, type<=9) [RHS<=8]` | #132, #156 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #134 `phone <- (addr<=6, class<=8, name<=9, type<=9) [RHS<=8]` | #135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #138 `phone <- (city<=6, name<=4, type<=2) [RHS<=8]` | #141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #162 `phone <- (addr<=1, type<=7) [RHS<=8]` | #140, #182, #184, #187, #189, #190, #191, #192, #195, #196 | condizione ridondante × 10 |
| RHS=phone, soglia 8 | #163 `phone <- (addr<=2, name<=7) [RHS<=8]` | #143, #145, #146, #147, #150, #164, #165, #166, #173, #175, #178, #181 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #153 `phone <- (addr<=8, city<=9, class<=8, name<=9, type<=8) [RHS<=8]` | #155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #179 `phone <- (addr<=7, class<=2, name<=9) [RHS<=8]` | #161, #180 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #169 `phone <- (addr<=9, class<=1, type<=5) [RHS<=8]` | #170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #176 `phone <- (addr<=4, class<=2) [RHS<=8]` | #172 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #198 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #203, #204, #245, #252, #255 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #275 `phone <- (city<=4, name<=2) [RHS<=7]` | #212, #214, #236, #238, #239, #240, #241, #257, #258, #259, #261, #262, #263 | condizione ridondante × 13 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #217, #218, #220, #225, #229, #230, #232, #242, #243, #246, #247, #256 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #234, #268, #281 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #235, #237, #266, #267, #274, #276, #277, #278, #279, #280, #285 | condizione ridondante × 11 |
| RHS=phone, soglia 7 | #286 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #291, #314, #315 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #313 `phone <- (city<=4, name<=1) [RHS<=6]` | #292, #309, #310 | condizione ridondante × 3 |
| RHS=phone, soglia 5 | #339 `phone <- (class<=9, name<=2, type<=9) [RHS<=5]` | #343, #347, #349 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346, #350 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #355, #356, #357, #358 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #362, #366, #368, #372, #373, #374, #375 | condizione ridondante × 7 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #377, #378, #381, #385, #388, #389 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #404 `class <- (name<=1, phone<=5) [RHS<=1]` | #402 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #410, #411, #416, #418, #419, #420, #423, #426, #427, #428, #429 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 32 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 29 |

Copertura: Cov(A→B) = 59.38%, Cov(B→A) = 65.52%; il minimo è 59.38%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 292 regole riduce il termine quadratico di circa **2.3 volte** ((445/292)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 167 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_52_3/soglia_9/rfd_potate_restaurant_52_3_soglia_9.csv`
