# Potatura semantica delle RFD — restaurant_2074_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_2074_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 207 |
| RFD rimosse | 238 |
| Riduzione | 53.5% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 207 |
| Cluster con più di una RFD | 58 |
| Cluster da una sola RFD | 149 |
| RFD con donor set vuoto (non fuse) | 98 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.62x |

## Lettura del risultato

La riduzione è 53.5% (238 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 58 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 3 regole; rappresentante scelta: #87 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 87 | `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | 3 | 55 | 0.0000 | 0.0000 | **rappresentante** |
| 119 | `phone <- (addr<=9, city<=9, name<=5, type<=8) [RHS<=9]` | 4 | 8 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #119 ha 4 attributi LHS contro 3 di #87, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=9. Cluster di 4 regole; rappresentante scelta: #103 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 3 | 17 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |
| 103 | `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | 3 | 7 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (3 attributi), #103 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #75 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #39 `city <- (class<=9, name<=1, type<=6) [RHS<=5]` | #54 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #51 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #59 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #52 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #60 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #102 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #103 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #72, #74, #75 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #88 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #73, #78, #122 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #84 `phone <- (addr<=1) [RHS<=9]` | #79 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83, #86, #99 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 9 | #82 `phone <- (city<=7, name<=3, type<=5) [RHS<=9]` | #85, #98 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #87 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | #119, #120 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #89 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #90, #121 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #97 `phone <- (class<=9, name<=4, type<=9) [RHS<=9]` | #91 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #93, #107 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #100 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #101 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #104, #105 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #143 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #123, #129, #191 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #137 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #124, #126, #128, #131, #132, #136, #142, #146, #147, #185, #188 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 8 | #130 `phone <- (addr<=7, class<=6, name<=9, type<=9) [RHS<=8]` | #133, #134, #135, #153, #154, #155, #157, #159, #195 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=phone, soglia 8 | #138 `phone <- (city<=6, name<=4, type<=2) [RHS<=8]` | #144, #152, #167, #169, #189 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #139 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #140, #145, #171 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #162 `phone <- (addr<=1, type<=7) [RHS<=8]` | #148, #156 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #149 `phone <- (addr<=2, city<=9, name<=9) [RHS<=8]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #176 `phone <- (addr<=4, class<=2) [RHS<=8]` | #150 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #158, #170, #183, #186 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #160 `phone <- (addr<=8, city<=4, class<=9, name<=9) [RHS<=8]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #178 `phone <- (addr<=9, class<=5, name<=6) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #179 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #175 `phone <- (city<=7, name<=1) [RHS<=8]` | #187 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #182 `phone <- (addr<=2, name<=9, type<=7) [RHS<=8]` | #190, #193, #197 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #184 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #192, #194 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #212 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #198, #199, #200, #201, #202, #204, #205, #206, #207, #208, #209, #210, #211, #215, #218, #221, #224, #227, #230, #233, #243, #250, #256, #269, #272, #282 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 7 | #240 `phone <- (addr<=3, city<=4, name<=5) [RHS<=7]` | #203, #245, #248, #252, #262, #263 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #213 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #216, #219, #222, #225, #228, #231, #234, #235, #236, #237, #239, #246, #253, #257, #261, #270, #273, #281 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #214, #217, #220, #223, #226, #229, #232, #242, #249, #255, #271, #289 | condizione ridondante × 12 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #238, #244, #251, #286 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #241 `phone <- (addr<=1, city<=4, name<=7) [RHS<=7]` | #247, #254, #260, #268 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #258 `phone <- (addr<=9, city<=4, class<=9, name<=4) [RHS<=7]` | #259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #266 `phone <- (addr<=5, name<=3) [RHS<=7]` | #287 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #274 `phone <- (city<=6, name<=1) [RHS<=7]` | #276, #277 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #275 `phone <- (city<=4, name<=2) [RHS<=7]` | #279, #280 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #290 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #291 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #293, #295, #297, #299, #301, #303, #305, #307, #316 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #313 `phone <- (city<=4, name<=1) [RHS<=6]` | #292, #294, #296, #298, #300, #302, #304, #306, #308, #309, #310 | condizione ridondante × 11 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #315 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #312 `phone <- (addr<=1, class<=7, type<=9) [RHS<=6]` | #317 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #318, #319, #320, #321, #322, #323, #324, #325, #326, #327, #328, #329, #330, #331, #332, #333, #334, #335, #336, #337, #338, #339, #344, #345, #348 | condizione ridondante × 25 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #342, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #343 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #347 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #352, #357 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #353 `phone <- (addr<=9, name<=2) [RHS<=4]` | #358 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #354 `phone <- (city<=4, name<=0) [RHS<=4]` | #355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #361, #362, #363, #364, #365, #366, #368, #369, #371, #372, #373, #374, #375 | condizione ridondante × 13 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #376, #377, #378, #380, #381, #382, #383, #384, #385, #386, #387, #388, #389 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #422 `class <- (addr<=9, name<=2) [RHS<=0]` | #407 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #408 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 95 | `phone <- (addr<=6, name<=5) [RHS<=9]` | 176 |
| 96 | `phone <- (addr<=2, name<=9) [RHS<=9]` | 93 |

Copertura: Cov(A→B) = 21.02%, Cov(B→A) = 39.78%; il minimo è 21.02%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 207 regole riduce il termine quadratico di circa **4.6 volte** ((445/207)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 98 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_5/soglia_9/rfd_potate_restaurant_2074_5_soglia_9.csv`
