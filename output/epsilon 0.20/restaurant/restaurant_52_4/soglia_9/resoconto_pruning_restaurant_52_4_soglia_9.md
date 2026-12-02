# Potatura semantica delle RFD — restaurant_52_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_52_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 225 |
| RFD rimosse | 220 |
| Riduzione | 49.4% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 225 |
| Cluster con più di una RFD | 61 |
| Cluster da una sola RFD | 164 |
| RFD con donor set vuoto (non fuse) | 45 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.91x |

## Lettura del risultato

La riduzione è 49.4% (220 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 61 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 16 | 0.0000 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 15 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 189 | `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | 4 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 192 | `phone <- (city<=7, class<=3, name<=5, type<=8) [RHS<=8]` | 4 | 5 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 193 | `phone <- (city<=7, class<=2, name<=6, type<=6) [RHS<=8]` | 4 | 4 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #189 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #193 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 9 | #2 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #8 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #3 `city <- (addr<=3, phone<=5, type<=5) [RHS<=9]` | #6 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #40 `city <- (addr<=6, class<=9, type<=4) [RHS<=5]` | #11, #14, #15, #16, #27, #34, #46 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #13 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #12, #33 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #25 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #17, #45, #47, #48, #51, #52, #60, #62, #69 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=city, soglia 5 | #18 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #19, #21, #24, #37, #38, #65, #67, #68 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #44 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #28 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #42 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #43 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #71, #74 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #77 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #93 `phone <- (name<=1, type<=9) [RHS<=9]` | #79, #106, #107 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #87 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | #89, #90, #119, #120, #121 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #115 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #88, #122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #97, #114, #117, #118 | condizione ridondante × 4 |
| RHS=phone, soglia 9 | #103 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #101, #104 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #126 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #156 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #134 `phone <- (addr<=6, class<=8, name<=9, type<=9) [RHS<=8]` | #155 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #135 `phone <- (addr<=7, class<=8, name<=9, type<=7) [RHS<=8]` | #153 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #136 `phone <- (addr<=7, class<=9, name<=9, type<=5) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #173 `phone <- (city<=6, name<=2) [RHS<=8]` | #139, #140, #175 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #164 `phone <- (addr<=1, name<=9) [RHS<=8]` | #143, #146, #147, #150, #165, #181, #184, #187, #190, #191, #195, #196 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #171 `phone <- (addr<=5, class<=3, type<=9) [RHS<=8]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #185 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #192, #193 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #198 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #199, #200, #206, #209, #211, #216, #227, #272, #273 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #236 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #203, #238, #239, #241, #253, #258, #261 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #207, #208, #210, #232, #282 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #242, #256 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #217 `phone <- (addr<=9, class<=2, name<=9, type<=4) [RHS<=7]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #221 `phone <- (addr<=5, class<=9, name<=8, type<=4) [RHS<=7]` | #229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #223 `phone <- (addr<=6, class<=9, name<=9, type<=2) [RHS<=7]` | #225, #251 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #228, #230, #254 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #226 `phone <- (addr<=8, class<=9, name<=6, type<=5) [RHS<=7]` | #231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #234, #235, #237, #266, #267, #274, #276, #277, #279, #280, #281, #285 | condizione ridondante × 12 |
| RHS=phone, soglia 7 | #286 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #244, #287 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #278 `phone <- (addr<=1, class<=9) [RHS<=7]` | #264, #268 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #270 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #291, #312, #314, #315 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #292 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #302, #309, #310 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #316 `phone <- (addr<=1, name<=9, type<=2) [RHS<=6]` | #293, #295, #297, #298, #300, #317 | condizione ridondante × 6 |
| RHS=phone, soglia 6 | #294 `phone <- (addr<=6, class<=4, name<=9, type<=1) [RHS<=6]` | #296, #299 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #304 `phone <- (addr<=6, city<=4, class<=4, name<=9, type<=1) [RHS<=6]` | #306, #308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #318, #319, #320, #321, #322, #323, #324, #326, #327, #328, #329, #330, #331, #332, #333, #334, #335, #336, #337, #344, #348 | condizione ridondante × 21 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #339, #342, #343, #346, #347, #349, #350 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #353, #355, #356, #357, #358 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #361 `phone <- (city<=8, class<=4, name<=3, type<=1) [RHS<=2]` | #363, #364, #365 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #362, #366, #368, #370, #372, #373, #374, #375 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #369 `phone <- (class<=9, name<=2, type<=5) [RHS<=2]` | #371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #379 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #376, #377, #378, #380, #381, #385, #387, #388, #389 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 1 | #404 `class <- (name<=1, phone<=5) [RHS<=1]` | #402 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #409, #410, #411, #412, #413, #414, #416, #418, #419, #420, #423, #424, #425, #426, #427, #428, #429 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 76 | `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | 55 |
| 91 | `phone <- (addr<=9, city<=7, class<=9, name<=9) [RHS<=9]` | 44 |

Copertura: Cov(A→B) = 60.00%, Cov(B→A) = 75.00%; il minimo è 60.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 225 regole riduce il termine quadratico di circa **3.9 volte** ((445/225)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 45 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_52_4/soglia_9/rfd_potate_restaurant_52_4_soglia_9.csv`
