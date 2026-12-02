# Potatura semantica delle RFD — restaurant_104_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_restaurant.csv`
- Dataset: `restaurant_104_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 445 |
| RFD dopo il pruning | 237 |
| RFD rimosse | 208 |
| Riduzione | 46.7% |
| Gruppi (RHS, soglia RHS) | 23 |
| Cluster totali | 237 |
| Cluster con più di una RFD | 90 |
| Cluster da una sola RFD | 147 |
| RFD con donor set vuoto (non fuse) | 11 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.53x |

## Lettura del risultato

La riduzione è 46.7% (208 regole su 445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 90 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 129 | `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 4 | 16 | 0.0000 | 0.0000 | **rappresentante** |
| 154 | `phone <- (addr<=9, city<=9, class<=9, name<=7, type<=9) [RHS<=8]` | 5 | 16 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #154 ha 5 attributi LHS contro 4 di #129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #208 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 208 | `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | 4 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 209 | `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | 4 | 5 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 211 | `phone <- (city<=7, class<=2, name<=6, type<=5) [RHS<=7]` | 4 | 4 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #208 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #211 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 5 | #11 `city <- (addr<=9, class<=6, name<=9, type<=4) [RHS<=5]` | #13, #14, #15, #33 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=city, soglia 5 | #12 `city <- (addr<=9, class<=9, name<=7, type<=5) [RHS<=5]` | #16, #34 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #18 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #19, #24, #37, #38, #45, #47, #48, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=city, soglia 5 | #26 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #39, #54 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #51 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #60 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #56 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #67 `city <- (class<=9, name<=8, phone<=4, type<=5) [RHS<=5]` | #68 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #104 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #71 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #72 `phone <- (addr<=9, city<=7, class<=9, type<=8) [RHS<=9]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #105 `phone <- (addr<=7, class<=7, type<=9) [RHS<=9]` | #73 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #76 `phone <- (addr<=6, city<=9, class<=9) [RHS<=9]` | #77 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #106 `phone <- (city<=5, name<=3) [RHS<=9]` | #79 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #81 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #84 `phone <- (addr<=1) [RHS<=9]` | #114 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #85 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #86 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #87 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | #90 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #95 `phone <- (addr<=6, name<=5) [RHS<=9]` | #89 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #92 `phone <- (name<=0) [RHS<=9]` | #93, #107 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #118 `phone <- (class<=5, name<=4) [RHS<=9]` | #97 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #102 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #115 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #122 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #120 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #119, #121 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #168 `phone <- (addr<=9, class<=3, type<=4) [RHS<=8]` | #126, #169 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #129 `phone <- (addr<=9, class<=9, name<=7, type<=9) [RHS<=8]` | #154, #157 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #131 `phone <- (addr<=9, class<=9, name<=9, type<=4) [RHS<=8]` | #152 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #132 `phone <- (addr<=9, class<=4, name<=9, type<=8) [RHS<=8]` | #156 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #133 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #135 `phone <- (addr<=7, class<=8, name<=9, type<=7) [RHS<=8]` | #153, #155 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #175 `phone <- (city<=7, name<=1) [RHS<=8]` | #140, #190 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #142 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #144 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #145 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #163 `phone <- (addr<=2, name<=7) [RHS<=8]` | #149, #182 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #165 `phone <- (addr<=6, name<=3) [RHS<=8]` | #150, #187 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #180 `phone <- (addr<=6, class<=5, name<=9) [RHS<=8]` | #161 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #162 `phone <- (addr<=1, type<=7) [RHS<=8]` | #164, #184 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #167 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #171 `phone <- (addr<=5, class<=3, type<=9) [RHS<=8]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #183 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #188 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #189 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #195 `phone <- (city<=6, class<=9, name<=4, type<=9) [RHS<=8]` | #191, #196 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #199 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #200, #206, #207 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #201 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #208 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #209, #210, #211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #215 `phone <- (addr<=9, class<=3, name<=7, type<=5) [RHS<=7]` | #218, #256 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #216 `phone <- (addr<=8, class<=2, name<=9, type<=5) [RHS<=7]` | #219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #217 `phone <- (addr<=9, class<=2, name<=9, type<=4) [RHS<=7]` | #242 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #220 `phone <- (addr<=9, class<=3, name<=9, type<=3) [RHS<=7]` | #230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #221 `phone <- (addr<=5, class<=9, name<=8, type<=4) [RHS<=7]` | #222, #227, #228 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #229 `phone <- (addr<=8, class<=9, name<=8, type<=2) [RHS<=7]` | #223, #232 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #224 `phone <- (addr<=7, class<=6, name<=9, type<=4) [RHS<=7]` | #225, #251, #254 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #265 `phone <- (addr<=1, type<=1) [RHS<=7]` | #231, #233, #282 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #288 `phone <- (class<=0) [RHS<=7]` | #234, #274, #276, #285 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #235 `phone <- (city<=7, class<=9, name<=3) [RHS<=7]` | #237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #241 `phone <- (addr<=1, city<=4, name<=7) [RHS<=7]` | #290 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #245 `phone <- (addr<=4, city<=4, class<=8, name<=9, type<=7) [RHS<=7]` | #248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #246 `phone <- (addr<=9, city<=4, class<=9, name<=9, type<=2) [RHS<=7]` | #247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #257 `phone <- (addr<=9, city<=4, class<=1, name<=6) [RHS<=7]` | #259, #260, #261 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #264 `phone <- (addr<=0, type<=7) [RHS<=7]` | #266, #278, #279, #280 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #277 `phone <- (addr<=2, class<=2) [RHS<=7]` | #268 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #269 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #270 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #272, #273 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #286 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #311 `phone <- (addr<=2, name<=4) [RHS<=6]` | #291 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #292 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #302, #303, #304, #305, #307, #309, #310 | condizione ridondante × 7 |
| RHS=phone, soglia 6 | #301 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #293, #294, #295, #297, #300, #316 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #296 `phone <- (addr<=4, class<=9, name<=9, type<=2) [RHS<=6]` | #299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #306 `phone <- (addr<=4, city<=4, class<=9, name<=9, type<=4) [RHS<=6]` | #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #314 `phone <- (addr<=1, class<=4) [RHS<=6]` | #312, #315 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #318 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #340 `phone <- (addr<=0, type<=4) [RHS<=5]` | #320, #321, #322, #323, #324, #325, #326, #329, #330, #331, #332, #333, #335, #336, #337, #344, #348 | condizione ridondante × 17 |
| RHS=phone, soglia 5 | #327 `phone <- (addr<=5, class<=7, name<=8, type<=2) [RHS<=5]` | #328, #334 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #341 `phone <- (addr<=1, name<=4) [RHS<=5]` | #343, #346 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #342 `phone <- (addr<=0, name<=6) [RHS<=5]` | #345, #349 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #347 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #351 `phone <- (city<=4, class<=0) [RHS<=4]` | #354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #352 `phone <- (addr<=3, name<=3) [RHS<=4]` | #357 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #353 `phone <- (addr<=9, name<=2) [RHS<=4]` | #356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #355 `phone <- (addr<=0, class<=4) [RHS<=4]` | #358 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #359 `phone <- (addr<=0, class<=9, type<=9) [RHS<=3]` | #360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #369 `phone <- (class<=9, name<=2, type<=5) [RHS<=2]` | #361, #363, #364, #365, #371 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #370 `phone <- (addr<=0, name<=0) [RHS<=2]` | #362, #372, #373, #374, #375 | condizione ridondante × 5 |
| RHS=phone, soglia 2 | #367 `phone <- (class<=0, type<=9) [RHS<=2]` | #366, #368 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #380 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #376, #377, #378, #381, #382, #383, #384, #386, #387, #388, #389 | condizione ridondante × 11 |
| RHS=class, soglia 0 | #421 `class <- (addr<=3, name<=3) [RHS<=0]` | #407, #408, #422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #409 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #412, #413, #414, #424, #425 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #410 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #411, #416, #423, #426, #427, #428 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #417 `class <- (name<=0, phone<=6) [RHS<=0]` | #418, #419, #420, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #430 `class <- (addr<=9, name<=4, phone<=3, type<=8) [RHS<=0]` | #434, #435, #438, #439, #441, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=class, soglia 0 | #431 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #432, #433, #436, #437, #440, #442, #444 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 75 | `phone <- (addr<=9, city<=4, class<=9) [RHS<=9]` | 74 |
| 77 | `phone <- (addr<=7, city<=7, class<=9) [RHS<=9]` | 73 |

Copertura: Cov(A→B) = 70.27%, Cov(B→A) = 71.23%; il minimo è 70.27%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 445 a 237 regole riduce il termine quadratico di circa **3.5 volte** ((445/237)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 11 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_104_2/soglia_9/rfd_potate_restaurant_104_2_soglia_9.csv`
