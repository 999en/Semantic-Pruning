# Potatura semantica delle RFD — restaurant_206_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_206_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 284 |
| RFD rimosse | 161 |
| Riduzione | 36.2% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 284 |
| Cluster con più di una RFD | 81 |
| Cluster da una sola RFD | 203 |
| RFD con donor set vuoto (non fuse) | 78 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.46x |

## Lettura del risultato

La riduzione è 36.2% (161 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 81 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 14 | 0.0000 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 13 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=8. Cluster di 5 regole; rappresentante scelta: #165 `phone <- (addr<=6, name<=3) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 164 | `phone <- (addr<=1, name<=9) [RHS<=8]` | 2 | 5 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |
| 165 | `phone <- (addr<=6, name<=3) [RHS<=8]` | 2 | 4 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #165 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #164 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 9 | #2 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #8 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #11 `city <- (addr<=9, class<=6, name<=9, type<=4) [RHS<=5]` | #34 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #12 `city <- (addr<=9, class<=9, name<=7, type<=5) [RHS<=5]` | #35 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #37 `city <- (class<=9, name<=2, type<=5) [RHS<=5]` | #13, #14, #15, #38, #48 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39, #54 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #43 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #27 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #29 `city <- (addr<=9, class<=9, phone<=6, type<=4) [RHS<=5]` | #30 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #36 `city <- (addr<=1, type<=5) [RHS<=5]` | #47 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #49 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #64 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #59 `city <- (addr<=7, name<=4, phone<=7, type<=5) [RHS<=5]` | #60 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #77 `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | #73 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #93 `phone <- (name<=1, type<=9) [RHS<=9]` | #79 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #85 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #86 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #95 `phone <- (addr<=6, name<=5) [RHS<=9]` | #87, #89, #90, #119, #120, #121 | condizione ridondante × 6 |
| RHS=phone, soglia 9 | #88 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #115, #122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #106, #107, #117 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #118 `phone <- (class<=5, name<=4) [RHS<=9]` | #97 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #126 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #128 `phone <- (addr<=9, class<=2, name<=9, type<=9) [RHS<=8]` | #132, #156 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #134 `phone <- (addr<=6, class<=8, name<=9, type<=9) [RHS<=8]` | #155 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #135 `phone <- (addr<=7, class<=8, name<=9, type<=7) [RHS<=8]` | #153 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #136 `phone <- (addr<=7, class<=9, name<=9, type<=5) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #174 `phone <- (city<=4, name<=3) [RHS<=8]` | #137 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #138 `phone <- (city<=6, name<=4, type<=2) [RHS<=8]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #139, #140, #147, #175 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #143 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #196 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #145 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #149 `phone <- (addr<=2, city<=9, name<=9) [RHS<=8]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #150, #164, #184, #187 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #179 `phone <- (addr<=7, class<=2, name<=9) [RHS<=8]` | #161, #180 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #176 `phone <- (addr<=4, class<=2) [RHS<=8]` | #172 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #191 `phone <- (city<=8, class<=9, name<=4, type<=7) [RHS<=8]` | #195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #198 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #200, #206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #201 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #207 `phone <- (city<=7, class<=9, name<=4, type<=3) [RHS<=7]` | #221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #208 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #216, #219, #226, #231, #244, #249, #254 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=phone, soglia 7 | #212 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #214 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #242 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #217 `phone <- (addr<=9, class<=2, name<=9, type<=4) [RHS<=7]` | #256 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #220 `phone <- (addr<=9, class<=3, name<=9, type<=3) [RHS<=7]` | #224, #230, #232, #247, #250 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #283 `phone <- (addr<=4, name<=4, type<=5) [RHS<=7]` | #222, #227 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #223 `phone <- (addr<=6, class<=9, name<=9, type<=2) [RHS<=7]` | #225, #246, #251 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #234, #235, #237, #276, #285 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #259 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #252 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #257 `phone <- (addr<=9, city<=4, class<=1, name<=6) [RHS<=7]` | #261, #263 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #268, #277, #278 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #267, #279, #280, #281 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #270 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #287 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #271 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #286 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #314 `phone <- (addr<=1, class<=4) [RHS<=6]` | #291, #312 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #293 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #298 `phone <- (addr<=6, class<=7, name<=6, type<=4) [RHS<=6]` | #300, #305, #307 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #315 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #344 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346, #347, #349 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #357 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #358 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #370 `phone <- (addr<=0, name<=0) [RHS<=2]` | #362, #374, #375 | condizione ridondante × 3 |
| RHS=phone, soglia 2 | #366 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #372 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #376 `phone <- (addr<=1, city<=4, class<=9, type<=5) [RHS<=1]` | #377, #378 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 2 | #400 `class <- (addr<=2, phone<=1, type<=8) [RHS<=2]` | #401 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #414, #424, #425 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #411, #416, #423, #426, #427 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #429 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #430 `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]` | #434, #435, #438, #439, #441, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=class, soglia 0 | #431 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #432, #433, #436, #437, #440, #442, #444 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 72 | `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | 67 |
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 95 |

Copertura: Cov(A→B) = 85.07%, Cov(B→A) = 66.28%; il minimo è 66.28%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 284 regole riduce il termine quadratico di circa **2.5 volte** ((445/284)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 78 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_206_2/soglia_9/rfd_potate_restaurant_206_2_soglia_9.csv`
