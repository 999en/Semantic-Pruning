# Potatura semantica delle RFD — restaurant_104_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_104_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 291 |
| RFD rimosse | 154 |
| Riduzione | 34.6% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 291 |
| Cluster con più di una RFD | 59 |
| Cluster da una sola RFD | 232 |
| RFD con donor set vuoto (non fuse) | 109 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.34x |

## Lettura del risultato

La riduzione è 34.6% (154 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 59 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 4 regole; rappresentante scelta: #130 `phone <- (addr<=7, class<=6, name<=9, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 130 | `phone <- (addr<=7, class<=6, name<=9, type<=9) [RHS<=8]` | 4 | 7 | 0.0000 | 0.0000 | **rappresentante** |
| 135 | `phone <- (addr<=7, class<=8, name<=9, type<=7) [RHS<=8]` | 4 | 7 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 153 | `phone <- (addr<=8, city<=9, class<=8, name<=9, type<=8) [RHS<=8]` | 5 | 7 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #153 ha 5 attributi LHS contro 4 di #130, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 9 regole; rappresentante scelta: #429 `class <- (city<=6, name<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 417 | `class <- (name<=0, phone<=6) [RHS<=0]` | 2 | 7 | 0.8095 | 0.1429 | sbilanciata (somma distanze 0.8095 contro 0.5714) |
| 418 | `class <- (name<=1, phone<=4) [RHS<=0]` | 2 | 7 | 0.8095 | 0.1429 | sbilanciata (somma distanze 0.8095 contro 0.5714) |
| 429 | `class <- (city<=6, name<=0) [RHS<=0]` | 2 | 6 | 0.5714 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #429 ha la somma di distanze minima (0.5714). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #417 (0.8095). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 9 | #2 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #8 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #43 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #11, #14, #15, #16, #27, #34 | condizione ridondante × 6 |
| RHS=city, soglia 5 | #44 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #12, #28, #29, #32 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #13 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #33, #35 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #18 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #19, #20, #23, #24, #25, #37, #38, #45, #47, #48, #51, #60, #67 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 2 |
| RHS=city, soglia 5 | #21 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #31, #52, #59, #61, #65, #68 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39, #54 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #62 `city <- (addr<=9, name<=9, phone<=3, type<=5) [RHS<=5]` | #69 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #71 `phone <- (addr<=8, city<=9, class<=8, type<=8) [RHS<=9]` | #73 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #79 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #82 `phone <- (city<=7, name<=3, type<=5) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #95 `phone <- (addr<=6, name<=5) [RHS<=9]` | #87, #89, #90 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #93, #107 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #103 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #115 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #122 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #120 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #119, #121 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #126 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #179 `phone <- (addr<=7, class<=2, name<=9) [RHS<=8]` | #128 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #130 `phone <- (addr<=7, class<=6, name<=9, type<=9) [RHS<=8]` | #135, #153, #155 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #131 `phone <- (addr<=9, class<=9, name<=9, type<=4) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #137 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #140, #175, #191 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #163 `phone <- (addr<=2, name<=7) [RHS<=8]` | #149 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #150, #184, #187 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #171 `phone <- (addr<=5, class<=3, type<=9) [RHS<=8]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #177 `phone <- (addr<=5, class<=9, name<=9) [RHS<=8]` | #180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #178 `phone <- (addr<=9, class<=5, name<=6) [RHS<=8]` | #181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #186, #188 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #195 `phone <- (city<=6, class<=9, name<=4, type<=9) [RHS<=8]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #203, #234, #245, #248, #252, #255, #257, #260, #261, #275, #276, #279, #285 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #209 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #218, #243, #256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #217, #219, #220, #223, #230, #242, #246, #251 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #247, #249, #254 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #235 `phone <- (city<=7, class<=9, name<=3) [RHS<=7]` | #237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #244 `phone <- (addr<=7, city<=4, class<=4, name<=9, type<=6) [RHS<=7]` | #253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #258 `phone <- (addr<=9, city<=4, class<=9, name<=4) [RHS<=7]` | #259, #262 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #272, #273 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #281 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #291 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #338 `phone <- (city<=4, class<=9, name<=2) [RHS<=5]` | #339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #343, #345, #350 | condizione ridondante × 3 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #353, #354 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #366 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #368, #375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 2 | #371 `phone <- (addr<=1, class<=9, type<=5) [RHS<=2]` | #372, #373 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #385, #389 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 1 | #404 `class <- (name<=1, phone<=5) [RHS<=1]` | #402 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #414, #424, #425 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #429 `class <- (city<=6, name<=0) [RHS<=0]` | #410, #417, #418, #419, #420, #423, #426, #427 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=class, soglia 0 | #411 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #416, #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 0 | #430 `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]` | #434, #435, #438, #439, #441, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=class, soglia 0 | #431 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #432, #433, #436, #437, #440, #442, #444 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 57 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 57 |

Copertura: Cov(A→B) = 78.95%, Cov(B→A) = 78.95%; il minimo è 78.95%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 291 regole riduce il termine quadratico di circa **2.3 volte** ((445/291)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 109 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_104_4/soglia_9/rfd_potate_restaurant_104_4_soglia_9.csv`
