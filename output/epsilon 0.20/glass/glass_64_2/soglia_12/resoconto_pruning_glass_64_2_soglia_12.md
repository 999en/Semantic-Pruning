# Potatura semantica delle RFD — glass_64_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_64_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 11600 |
| RFD rimosse | 7147 |
| Riduzione | 38.1% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 11600 |
| Cluster con più di una RFD | 2192 |
| Cluster da una sola RFD | 9408 |
| RFD con donor set vuoto (non fuse) | 7996 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.61x |

## Lettura del risultato

La riduzione è 38.1% (7147 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2192 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 7 regole; rappresentante scelta: #11434 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11373 | `Ca <- (Ba<=2, K<=0.9, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | 5 | 450 | 0.3589 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 11433 | `Ca <- (K<=0.9, Mg<=1.2, Na<=1, Type<=2) [RHS<=4]` | 4 | 438 | 0.3896 | 0.0519 | sbilanciata (somma distanze 0.3896 contro 0.3558) |
| 11434 | `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | 4 | 462 | 0.3558 | 0.0000 | **rappresentante** |

La regola #11373 ha 5 attributi LHS contro 4 di #11434, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 24 regole; rappresentante scelta: #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16678 | `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | 3 | 49 | 3.1835 | 0.1400 | sbilanciata (somma distanze 3.1835 contro 1.1947) |
| 16798 | `Ba <- (Al<=0.1, K<=0.7, Na<=1.2) [RHS<=2]` | 3 | 62 | 1.9523 | 0.0862 | sbilanciata (somma distanze 1.9523 contro 1.1947) |
| 16827 | `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | 3 | 57 | 1.1947 | 0.0000 | **rappresentante** |
| 16830 | `Ba <- (Al<=0.1, Ca<=1, Type<=4) [RHS<=2]` | 3 | 55 | 1.7459 | 0.0351 | sbilanciata (somma distanze 1.7459 contro 1.1947) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #16827 ha la somma di distanze minima (1.1947). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #16678 (3.1835). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43, #220 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #14 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #16, #51, #52, #170, #175, #177, #202, #207, #212, #217 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #21 `Na <- (Al<=0, Ca<=4, ID<=12, K<=0.3, Mg<=1.2) [RHS<=1.2]` | #105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #62 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #28, #58 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #141, #206, #225, #260, #281, #282 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130, #235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #94, #110, #121, #133, #236 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #116, #134, #246 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #244 `Na <- (Al<=0.7, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.2]` | #38, #41, #47, #113, #122, #245, #278 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #42 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #240 `Na <- (Al<=0.2, ID<=3, K<=0, Si<=0.9) [RHS<=1.2]` | #45, #109, #242 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #46, #277 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #55, #117 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #56 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #61 `Na <- (Ca<=1, ID<=2, K<=0.4, Mg<=1.2, Si<=1) [RHS<=1.2]` | #214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #261, #293 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #79 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #222, #237, #250 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #290 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #107, #119 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #126, #200, #209, #210, #224, #259, #280 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #179, #274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #269 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #168 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #285, #288, #289 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #275 `Na <- (Al<=0.3, K<=0.1, Si<=0, Type<=1) [RHS<=1.2]` | #185, #196 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #270 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #193, #273, #284, #286 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #230 `Na <- (Al<=0, ID<=4, K<=0.2, Si<=1.2) [RHS<=1.2]` | #233, #253 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #294 `Na <- (ID<=12, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #297, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #381 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #295, #299, #343, #344, #354, #355, #356, #376, #377, #399 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #380 `Na <- (Al<=0.1, ID<=1, K<=0, Si<=1.2) [RHS<=1.1]` | #298, #383 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #341, #374, #384 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #302 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #337, #394 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #316 `Na <- (ID<=12, K<=0.4, Si<=0) [RHS<=1.1]` | #321, #389, #398, #402 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #327 `Na <- (Al<=0.3, Mg<=1.2, Si<=0, Type<=0) [RHS<=1.1]` | #329, #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #332 `Na <- (Ca<=1, ID<=12, Mg<=1.2, Si<=0) [RHS<=1.1]` | #362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #373, #379 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #363 `Na <- (Al<=0.2, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.1]` | #372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #368 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #371, #403, #404, #405 | sbilanciata × 5 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #415, #420, #424, #431, #437, #444, #446, #450, #451, #454 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #412 `Na <- (Al<=0.7, ID<=12, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1]` | #416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #447 `Na <- (Al<=0.5, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #421, #430, #435 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1 | #425 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #439, #449, #452, #455 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #463 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #464 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #466, #470, #489, #490, #515 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #494, #496, #497 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Na, soglia 0.9 | #471 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #484 `Na <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #478, #495, #498 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #520 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=0.8]` | #521, #522 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #551 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #524, #534, #549 | condizione ridondante × 3 |
| RHS=Na, soglia 0.8 | #530 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #586 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #569, #578 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #602 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.6]` | #603, #605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #604 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #606, #607, #622, #623 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #753, #754 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #712 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.2]` | #715, #756, #757, #795, #797 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #726 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1) [RHS<=1.2]` | #713, #728, #730, #746, #789, #790, #791, #802, #807 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #714 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.1, Na<=0.7) [RHS<=1.2]` | #729, #731 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #723 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #776 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #739 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #792, #799 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #800 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #742, #788, #798 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #748 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #781, #785, #786, #804 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #749 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #750, #766, #767, #768, #769, #773, #774, #778, #783, #787 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #793 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=1.2]` | #755, #758, #759, #794 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #849 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=0.7, Type<=5) [RHS<=1.1]` | #810, #815, #850, #874, #896 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #904 `Mg <- (Ca<=0, Na<=0.2, Si<=0.5, Type<=0) [RHS<=1.1]` | #811, #812, #828, #854, #855, #866, #872 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.1 | #813 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1.1]` | #814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #824 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #851 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #829 `Mg <- (Al<=0.5, Ca<=1, ID<=12, Na<=1.2, Si<=0) [RHS<=1.1]` | #900, #901 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #832 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #830 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #867 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #834 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, ID<=12, Na<=0.7, Si<=1.1) [RHS<=1.1]` | #835, #895 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #836 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #839, #873 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #876, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #846 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #894 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860, #906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #918 `Mg <- (ID<=2, Na<=0.2, Si<=0.5) [RHS<=1.1]` | #863 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #869 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #870, #879, #881, #883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #998, #1014, #1095, #1098 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #922, #923, #986, #991, #1072 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #949 `Mg <- (Al<=0.2, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #924, #925, #962, #990, #1016, #1062 | condizione ridondante × 6 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #927, #929, #945, #963, #965, #969, #974, #985, #992, #1030, #1053, #1073, #1101, #1102, #1115 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #930 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #967, #1055, #1056 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #936 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #938, #954, #956, #958, #977, #981, #1003, #1006, #1007, #1010, #1011, #1027, #1028, #1041, #1043, #1045, #1046, #1048, #1051, #1058, #1059, #1060 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 1 | #937 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #1024, #1054, #1070, #1087, #1116 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #942 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1064 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #1000 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1017 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.1, Na<=0.8, Type<=3) [RHS<=1]` | #1021, #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1080 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.9, Si<=0.7) [RHS<=1]` | #1025, #1078 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #1068 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, ID<=12, K<=0.5, Na<=0.9, Si<=1.1) [RHS<=1]` | #1069, #1120 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1322 `Mg <- (Ca<=1, ID<=12, Na<=0.3, Si<=0) [RHS<=0.9]` | #1122, #1126, #1157, #1211, #1212, #1214, #1267, #1268, #1269, #1298, #1302, #1303, #1306, #1307, #1310, #1338, #1381, #1392 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1151 `Mg <- (Al<=0, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1125, #1132, #1134, #1160, #1166, #1232, #1279, #1289, #1344, #1345, #1347, #1375, #1376, #1379, #1382, #1383 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.9 | #1133 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #1233, #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1248 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #1141, #1142, #1143, #1144, #1145, #1250, #1251 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1323 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=1.1) [RHS<=0.9]` | #1146, #1163, #1170, #1171, #1172, #1173, #1174, #1175, #1187, #1196, #1197, #1198, #1199, #1200, #1228, #1229, #1252, #1254, #1260, #1262, #1291, #1292, #1293, #1294, #1295, #1296, #1297, #1299, #1327, #1328, #1329, #1371, #1410, #1425, #1436 | condizione ridondante × 35 |
| RHS=Mg, soglia 0.9 | #1356 `Mg <- (Al<=0.3, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.9]` | #1159, #1249 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1413 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #1169, #1241, #1414 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1182 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1240 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1245 `Mg <- (K<=0, Na<=0, Type<=0) [RHS<=0.9]` | #1184, #1234, #1236, #1239 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1186 `Mg <- (Al<=0.2, Ca<=0, ID<=12, K<=0.3, Na<=0.6) [RHS<=0.9]` | #1374 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1193 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1204, #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1311 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1319 `Mg <- (Al<=0.3, Ca<=2, ID<=12, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1217, #1423 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #1218 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #1312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1339 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1219, #1220 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1330 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, ID<=12, Na<=0.9, Si<=1.1) [RHS<=0.9]` | #1225, #1226, #1227, #1435 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1237 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1349 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=0.4, Si<=0.5) [RHS<=0.9]` | #1264, #1265, #1430 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1314 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271, #1300, #1315 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301, #1437 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1396 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #1316, #1317, #1324 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1444 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #1518, #1566, #1570, #1575, #1590, #1596, #1653, #1654, #1655 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1462, #1492, #1512, #1595, #1630, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1467, #1506 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #1571 `Mg <- (Ca<=0, ID<=9, Na<=0.2, Si<=1.1) [RHS<=0.8]` | #1468, #1469, #1471, #1472, #1473, #1475, #1476, #1477, #1478, #1479, #1480, #1481, #1486, #1498, #1557, #1561, #1563, #1579, #1662 | condizione ridondante × 19 |
| RHS=Mg, soglia 0.8 | #1484 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1493 `Mg <- (Al<=0.3, Ca<=1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #1516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1573 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #1497, #1525, #1560, #1562, #1564, #1581 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.8 | #1578 `Mg <- (Al<=0.9, Ba<=0, Ca<=0, ID<=4, Na<=0.9, Si<=1.1) [RHS<=0.8]` | #1523, #1524, #1526, #1527, #1528, #1529, #1580, #1582, #1585 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #1649 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #1623 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1637 `Mg <- (ID<=12, Na<=0.1, Si<=0) [RHS<=0.8]` | #1651 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1796 `Mg <- (Ca<=0, ID<=3, Na<=0.2) [RHS<=0.7]` | #1671, #1677, #1678, #1679, #1681, #1685, #1690, #1706, #1729, #1732, #1734, #1742, #1750, #1794 | condizione ridondante × 14 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1748, #1758 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1743 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #1689, #1722, #1723, #1730, #1733, #1737, #1752, #1793, #1800 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1692 `Mg <- (Al<=0.2, Ca<=0, ID<=12, K<=0.2, Na<=0.6) [RHS<=0.7]` | #1764 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711, #1784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1717 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #1787 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1749 `Mg <- (Al<=0.9, Ba<=0, Ca<=0, ID<=4, Na<=0.9, Si<=0.8) [RHS<=0.7]` | #1718, #1751, #1753, #1754 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1779 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1740, #1755 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1772 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #1782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1781 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1785 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1884 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.2) [RHS<=0.6]` | #1806, #1807, #1820, #1823, #1828, #1829, #1831, #1832, #1834, #1835, #1853 | condizione ridondante × 11 |
| RHS=Mg, soglia 0.6 | #1824 `Mg <- (Al<=0.2, Ca<=0, ID<=8, K<=0.2, Na<=0.6) [RHS<=0.6]` | #1825, #1869, #1870 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1865 `Mg <- (Ca<=0, ID<=7, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1838, #1882, #1886 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1966 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #1895, #1951, #2015 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #2060 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #1896, #1997, #2017, #2044 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #1999 `Mg <- (Ca<=0, ID<=4, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #1906, #1907, #1911, #1916, #1929, #1930, #1952, #1954, #1957, #1970, #1974, #1985, #1989, #2002, #2006, #2008, #2010, #2039, #2066 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #2058 `Mg <- (Ca<=0, ID<=2, Na<=0.2) [RHS<=0.5]` | #1933, #1937, #1942, #1943, #1953, #1956, #1958, #1973, #1981, #1988, #1996, #2000, #2004, #2007, #2009, #2013, #2038, #2046 | condizione ridondante × 18 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2023 `Mg <- (Al<=0.2, ID<=1, K<=0, Si<=1.2) [RHS<=0.5]` | #1936, #1944, #1945, #2026 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2040 `Mg <- (Al<=0.2, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.5]` | #1963 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #2003 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2083 `Mg <- (Ca<=0, ID<=3, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #2070, #2072, #2122 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2110 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2154 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #2132, #2191 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2143 `Mg <- (Ca<=0, ID<=2, Na<=0.3, Si<=0.3) [RHS<=0.3]` | #2137, #2138, #2147, #2175 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2196 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2193 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2215 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2197 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2198, #2208 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #2232 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2287 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #2235, #2259, #2288 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2263 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2264, #2297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2517 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #2412 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2421 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2426 `Al <- (Ba<=1, ID<=12, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2427 `Al <- (Ba<=0, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2430 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #2490 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493, #2496, #2522, #2523, #2526, #2527 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2444 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2436, #2440, #2445 | sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2524 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2457 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8, Type<=3) [RHS<=1.2]` | #2459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2468 `Al <- (K<=1.2, Na<=0.1, Type<=0) [RHS<=1.2]` | #2533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2469, #2503, #2514 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2470 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #2504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2471 `Al <- (Ba<=0, ID<=12, K<=1.2, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2502 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2499 `Al <- (Ba<=2, ID<=12, K<=1.2, Na<=0.3, Type<=0) [RHS<=1.2]` | #2509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2508 `Al <- (Ba<=0, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1.2]` | #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2648 `Al <- (Ba<=0, K<=0.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2698 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #2536, #2582, #2647 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2538 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #2544 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2717 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #2543 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2570 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2548, #2550 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2654 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2690 `Al <- (Ca<=1, ID<=12, Na<=0.3, Type<=0) [RHS<=1.1]` | #2556, #2668, #2669 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2557 `Al <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=1.1]` | #2628, #2703, #2705 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2559 `Al <- (ID<=7, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2599, #2667 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2670 `Al <- (Ca<=1, ID<=11, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2562, #2607, #2653 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2563 `Al <- (Ba<=2, Ca<=2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2694 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2564, #2590, #2627, #2696 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2566 `Al <- (Ba<=1, ID<=12, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2683, #2728 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2568 `Al <- (Ba<=1, ID<=11, K<=0.5, Na<=0.2) [RHS<=1.1]` | #2673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2634 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2663 `Al <- (Ca<=5, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #2574, #2666 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2576 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #2577, #2578, #2581, #2611, #2612, #2613, #2640, #2681, #2716, #2729, #2730, #2733, #2735 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2580 `Al <- (ID<=12, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2699 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2595 `Al <- (Ca<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.1]` | #2600, #2601 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2682, #2695 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2605, #2684 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2616, #2630, #2645 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2635 `Al <- (Ca<=1, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2617, #2618, #2677, #2678, #2679 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2737 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #2626, #2659, #2661 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2631 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #2632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2649 `Al <- (ID<=7, K<=1.2, Na<=0.2) [RHS<=1.1]` | #2651, #2726 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2657 `Al <- (Ca<=1, ID<=12, K<=0.4, Si<=0.6) [RHS<=1.1]` | #2655, #2719 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2674 `Al <- (Ba<=0, Ca<=1, K<=0.5, Na<=0.1, Type<=2) [RHS<=1.1]` | #2676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2714 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2692, #2700, #2710 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2968 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #2739, #2952, #2958, #2985 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2967 `Al <- (Ca<=2, ID<=3, Si<=0.4, Type<=1) [RHS<=1]` | #2740, #2861, #2984 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2743 `Al <- (ID<=12, K<=0.7, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1]` | #2837, #2842, #2941 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2744 `Al <- (ID<=12, K<=0.5, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1]` | #2859, #2940 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2845, #2858, #2947 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2752 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #2803, #2809, #2810 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2753, #2868, #2927, #3006 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2946 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2756 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2758, #2760, #2883 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2784, #2991 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2982 `Al <- (Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #2768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2774 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2973, #2974 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2816 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2777 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2788 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #2814, #2900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2857, #2922 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2791, #2792, #2823, #2915 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2963 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #2793, #2833, #2840, #2959, #3000, #3009, #3010 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2794 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #3001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2795 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2797 `Al <- (Ca<=2, ID<=12, Na<=0.1, Si<=1) [RHS<=1]` | #3005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2836, #2867, #2882, #2997 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2806 `Al <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #2854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2851 `Al <- (Ba<=1, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2807, #2852, #2948, #2949 | sbilanciata × 4 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2812 `Al <- (Ca<=0, ID<=12, Si<=0.6) [RHS<=1]` | #2988 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2873 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #2815, #2990 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2822 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #2839 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2829 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #2911, #2912 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2831 `Al <- (ID<=7, K<=1.2, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=1]` | #2853, #2893 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2961 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2838 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Na<=0.8, Si<=0.6) [RHS<=1]` | #2894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3003 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2844, #3002 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2919 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2855, #2897, #2950 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2921 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2856, #2899, #2951 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2865 `Al <- (Ca<=1, ID<=12, K<=0.5, Na<=0.7, Si<=0.4) [RHS<=1]` | #2866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2992 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2884 `Al <- (ID<=10, Mg<=1.2, Na<=0.1, Si<=1.2) [RHS<=1]` | #2890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2885 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2917, #2936, #2970 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2898 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #2920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2925 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.3, Si<=1) [RHS<=1]` | #2939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2926 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3396 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3028, #3064, #3166 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3029 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3066, #3171, #3272, #3379, #3403 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3033, #3113, #3182, #3239, #3340 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3034 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3035, #3181 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3232, #3235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3041, #3233, #3237, #3243 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3089, #3119, #3156, #3209, #3215, #3280, #3297, #3309, #3352, #3368, #3406, #3412 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3045, #3046, #3112 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3194 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3060, #3115, #3188, #3271, #3275 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3422, #3444 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3058 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3312, #3314 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3173 `Al <- (ID<=7, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3061 `Al <- (ID<=9, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3063 `Al <- (ID<=2, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3164 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3123, #3305, #3378 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3068 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3392 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #3071 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3145 `Al <- (Ca<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3087, #3246, #3430 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3090 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #3157, #3221, #3438, #3439 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3091 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3092, #3134, #3135, #3381, #3382 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3094, #3099, #3136, #3138, #3229, #3386 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3096, #3139, #3140, #3288 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3098 `Al <- (Ca<=1, K<=0.1, Mg<=0, Si<=0.2, Type<=3) [RHS<=0.9]` | #3111 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3120 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #3299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3121 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3129, #3225, #3230, #3347, #3408, #3423 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3131 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3358, #3418 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3212 `Al <- (Ca<=1, ID<=10, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3141, #3317 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3142 `Al <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3202, #3203 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3397 `Al <- (Ca<=0, ID<=12, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #3163, #3255, #3257, #3301, #3313, #3399, #3400, #3401 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3175 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3165, #3170, #3270 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3167 `Al <- (ID<=6, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3252, #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3172 `Al <- (ID<=3, K<=0.4, Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=0.9]` | #3253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3267, #3268 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3178 `Al <- (Ca<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3176, #3204, #3371 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3179 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3183, #3185, #3263, #3265, #3337, #3339, #3446, #3448 | a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3240 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.2) [RHS<=0.9]` | #3191, #3242 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3195 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3373, #3374, #3380 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3214 `Al <- (Ca<=1, ID<=12, K<=0.3, Na<=1.2, Si<=0.3) [RHS<=0.9]` | #3304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3356 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3328 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3231, #3327, #3357, #3420 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3238 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3332 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3290, #3295 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3308, #3447 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3261 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3266 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3276 `Al <- (Ca<=1, ID<=8, Mg<=0.3, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3278 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3302, #3307 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3319 `Al <- (Ca<=1, K<=0.7, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3344 `Al <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0.9]` | #3421, #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3432 `Al <- (ID<=9, Na<=0.1, Si<=1) [RHS<=0.9]` | #3443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3543, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3486, #3493, #3561, #3711 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3498, #3499 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3471 `Al <- (ID<=9, K<=0.3, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #3492, #3495 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3476 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #3684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3477 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #3511, #3590 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3658 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #3478, #3701, #3720 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3696 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3527 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3661 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3485, #3593, #3705 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3509, #3525 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3591 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3490, #3491, #3500, #3513, #3516, #3532, #3560, #3704, #3708 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3562, #3596, #3707, #3709 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3515, #3531, #3730 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3501 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3510 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.8]` | #3526, #3592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3512 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #3528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3725 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3514, #3530, #3533 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3524 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #3563, #3700, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3583 `Al <- (K<=1.2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3534, #3535 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3538 `Al <- (ID<=1, K<=1.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #3691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3703 `Al <- (ID<=7, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3594, #3595, #3706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606, #3672, #3723, #3727, #3728 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3665 `Al <- (ID<=1, K<=1.2, Na<=1.2, Si<=0.1) [RHS<=0.8]` | #3613, #3735, #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3615 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3702 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3627 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3629 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3666, #3736 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3654 `Al <- (K<=0.3, Mg<=1.2, Si<=0, Type<=0) [RHS<=0.8]` | #3635, #3641 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3659 `Al <- (ID<=1, K<=0.4, Na<=1.2, Si<=0.4) [RHS<=0.8]` | #3687, #3699, #3710, #3721 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3748 `Al <- (Ca<=2, ID<=1, Na<=0.3) [RHS<=0.8]` | #3734 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3777, #3780, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3758 `Al <- (Ba<=1, ID<=2, Mg<=0, Si<=0.1) [RHS<=0.7]` | #3778, #3896 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3874 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #3766, #3774, #3803, #3899, #3959, #3960 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3906 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3791, #3795, #3807, #3820, #3859, #3860, #3861, #3865, #3912, #3913, #3922, #3991, #4055, #4057, #4058 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3998 `Al <- (Ba<=0, ID<=12, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3792, #3805, #3808, #3864 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3809 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #3793, #3821, #3857, #3866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3813, #3882, #3941, #3988, #4034, #4071 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3814 `Al <- (ID<=1, K<=1.2, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=0.7]` | #4075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3815, #3893, #3989, #4050, #4078 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #3824, #4043, #4087 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3892, #3972, #4049, #4089, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #4047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3833, #4040, #4041, #4044, #4048 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4038, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3938, #4088 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4042 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3844 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4052 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3845 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3910, #4076 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4019 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #3878, #3894, #3969, #3974, #4036, #4046 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #4037 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3881, #3907 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3886, #3905, #3971, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3890, #3970 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3895 `Al <- (ID<=1, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #4059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4074 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #3923 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3990 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #3952, #3994, #4003 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3957 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #4060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3958 `Al <- (Ba<=1, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.7]` | #4080, #4081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3980 `Al <- (Ba<=0, ID<=2, K<=0.3, Na<=0.2) [RHS<=0.7]` | #4004 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4020 `Al <- (ID<=1, K<=1.2, Na<=0.2) [RHS<=0.7]` | #4086 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4163 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4110 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4125 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #4130, #4138, #4143, #4289, #4381 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4127 `Al <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.2) [RHS<=0.6]` | #4129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4322, #4355 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4222 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #4137, #4169, #4356, #4398, #4399, #4469, #4472, #4473 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4139, #4291, #4294 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4446 `Al <- (Ba<=1, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4151, #4391 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4181, #4183, #4184, #4232, #4238, #4303, #4304, #4305, #4310, #4315, #4316, #4335, #4339, #4343, #4362, #4370, #4415, #4417, #4418, #4420 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #4237 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4186, #4266, #4344, #4367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4187 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #4337, #4338 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4216 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4225 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4352, #4458, #4460 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4244 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4408 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4297 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4541, #4703, #4719, #4736 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #4515 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Si<=0.1) [RHS<=0.5]` | #4681, #4788 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4650 `Al <- (ID<=2, K<=1.2, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4531, #4705, #4708 | condizione ridondante × 3 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4799, #4905, #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #4976 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5423, #5501 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125, #5258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227, #5405, #5407 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5310 `Si <- (Al<=0.1, Ca<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5127, #5138, #5142, #5168, #5169, #5175, #5178, #5182, #5187, #5215, #5326, #5327, #5373, #5375, #5376, #5378, #5379, #5383, #5432, #5433, #5455, #5457, #5492, #5498 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5321 `Si <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=1.2]` | #5128, #5210, #5309, #5312, #5322, #5325, #5332, #5388, #5424, #5430, #5451, #5452, #5471, #5497, #5502, #5503, #5504, #5505, #5522, #5537 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5335, #5381 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5303 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5131, #5340, #5470, #5518 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5201, #5304 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5354 `Si <- (K<=0, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5133, #5300, #5420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5135, #5298, #5301, #5305, #5307, #5360, #5391, #5397, #5526 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5139, #5146, #5156, #5181, #5429, #5453, #5458, #5491 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5141 `Si <- (Al<=0, Ca<=1, K<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #5145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5401, #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5147 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #5358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5343, #5359, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5150, #5190, #5194, #5308 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5540 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #5153, #5172, #5173, #5193, #5195, #5235, #5242, #5243, #5250, #5252, #5253, #5276, #5277, #5281, #5284, #5338, #5346, #5347, #5353, #5394, #5396, #5418, #5439, #5459, #5460, #5465, #5482, #5483, #5484, #5485, #5486, #5490, #5514, #5525, #5527, #5528, #5529, #5530 | condizione ridondante × 38 |
| RHS=Si, soglia 1.2 | #5361 `Si <- (Al<=0.2, ID<=12, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5154 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189, #5228 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5311 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5161, #5334, #5374, #5428, #5494, #5506 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5163, #5267 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5170, #5171, #5436, #5476, #5519 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5174 `Si <- (Al<=1.2, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5371, #5377 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5179 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #5454, #5456 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5500 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5431 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #5184 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5362 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5199 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5323, #5437, #5524 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511, #5516 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5211, #5266, #5270, #5386 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5265, #5387 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5368 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0, Na<=0.5) [RHS<=1.2]` | #5237, #5392, #5449, #5507 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5239 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5438, #5440 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5520 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5247 `Si <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5302 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5248, #5295, #5296 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5257 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5259 `Si <- (Al<=0.4, K<=0.3, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5262 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=1.2]` | #5268, #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5489 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #5286, #5447, #5464 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5488 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #5287, #5446, #5448, #5463 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5294, #5474 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5317 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5462 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5342 `Si <- (Al<=0.2, Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.2]` | #5324 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5493 `Si <- (Al<=0.6, Ca<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5328, #5389, #5450, #5535, #5536 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5341 `Si <- (Al<=0.2, Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5344 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5345 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5348 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5356 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5384 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5517 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #5364, #5367 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5385 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5411 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5468 `Si <- (Ca<=1, ID<=10, K<=0.1, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #5469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5632 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #5547, #5549, #5550, #5556, #5606, #5630, #5661, #5663, #5664, #5669, #5674, #5675, #5676, #5677, #5679, #5691, #5694, #5697, #5700, #5701, #5751, #5752, #5767, #5774, #5776, #5785 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5548, #5555, #5633, #5640 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5553, #5634, #5638, #5696, #5715, #5716, #5847, #5851 | condizione ridondante × 8 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554, #5723, #5724, #5757 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5558, #5722, #5725, #5760, #5761, #5762 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5807 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5844 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5683, #5828 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5567, #5572, #5595, #5599, #5743 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5569 `Si <- (Al<=0.2, Ba<=2, ID<=12, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.1]` | #5588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5856 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #5573, #5578, #5583, #5585, #5610, #5613, #5647, #5648, #5649, #5746, #5747, #5778, #5779, #5786, #5787, #5788, #5789, #5790, #5792, #5793, #5794, #5811, #5812, #5813, #5822, #5823, #5824, #5825, #5827, #5831, #5832, #5833, #5834, #5835, #5837, #5839, #5840, #5841 | condizione ridondante × 38 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5601, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5582, #5600, #5736, #5737 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5594 `Si <- (ID<=4, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5584, #5598, #5688, #5733, #5741, #5748, #5838 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5782 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #5587 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5848 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #5603, #5714, #5759 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5616 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #5619, #5687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5819 `Si <- (Al<=0.1, Ca<=4, ID<=1, Mg<=0.3) [RHS<=1.1]` | #5620 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5624 `Si <- (Al<=0.2, Ba<=2, ID<=2, Mg<=0.1, Na<=1.2) [RHS<=1.1]` | #5627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5625 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5626 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5629 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5659, #5772, #5801, #5802, #5803 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #5641 `Si <- (Ca<=0, Mg<=0.7, Na<=0.1) [RHS<=1.1]` | #5631, #5636, #5662, #5702, #5756, #5780, #5781, #5809 | condizione ridondante × 8 |
| RHS=Si, soglia 1.1 | #5817 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #5642, #5829 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5749 `Si <- (Ca<=2, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5643, #5644, #5703, #5818 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5658 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5666 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5783, #5784 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5852 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5670, #5708, #5710, #5721, #5726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5692, #5717, #5758 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5718 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5698, #5719 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5711 `Si <- (K<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #5750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753, #5799, #5815 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5731 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.2) [RHS<=1.1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5745 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5826, #5836 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5777 `Si <- (Ba<=2, Ca<=1, ID<=12, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #5796, #5797 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5843 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5923, #5987, #6169 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5940 `Si <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=1]` | #5859, #5861, #5862, #5863, #5866, #5868, #5869, #5903, #5925, #5930, #5936, #5937, #5938, #5941, #5988, #5989, #5990, #5995, #5998, #6000, #6001, #6002, #6003, #6038, #6073, #6078, #6094, #6140, #6142, #6157, #6170, #6172, #6173, #6193, #6194, #6195, #6196, #6223, #6226, #6228, #6229, #6231, #6234 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #5867, #6130, #6135, #6146 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #5994 `Si <- (Ca<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #5864, #5982, #6032, #6033, #6040, #6043, #6044, #6046, #6048, #6069, #6072, #6145, #6149, #6151, #6154, #6156, #6175, #6177, #6179, #6181, #6198 | condizione ridondante × 21 |
| RHS=Si, soglia 1 | #5870 `Si <- (Al<=0.2, Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5875 `Si <- (Ca<=0, ID<=4, K<=0.3, Na<=0.4) [RHS<=1]` | #5871, #5877, #5957, #5958, #5959, #5962, #5964, #5965, #5967, #5968, #5969, #5971, #5972, #5973, #5976, #5977, #5978, #5981, #6016, #6023, #6024, #6028, #6030, #6034, #6084, #6087, #6088, #6089, #6093, #6163, #6186, #6199, #6200, #6201, #6202, #6203, #6204, #6205, #6206, #6207, #6208, #6209, #6210, #6213, #6214, #6215, #6233, #6239, #6240, #6242, #6244, #6245, #6247, #6248, #6249, #6256, #6257, #6260 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5917, #6014, #6253 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5908, #5909, #6238, #6246 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5924, #6018, #6054 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5878 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #5918, #5919, #5944, #6066 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5882 `Si <- (ID<=7, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6006, #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6096 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #5884, #6005, #6097, #6183 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5888 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #5885, #5886, #5920, #6008, #6182 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #6101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5895, #5906, #5913, #6112, #6113, #6120 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6168 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #5899, #6119 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122, #6279 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5933 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #5904, #6159 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5907 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6017 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5942 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #6059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5943 `Si <- (Al<=0.2, Ca<=3, ID<=4, K<=0, Mg<=0) [RHS<=1]` | #6063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5947 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6092, #6254 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6080, #6090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5950 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #5953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5951 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0, Na<=0.6) [RHS<=1]` | #6211 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6098 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #5956, #6065 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6026 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #5974, #6061 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5983 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6217 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5996 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5993, #6013, #6071, #6074, #6079, #6134, #6153, #6158, #6188, #6232 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6129 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6082, #6137 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6007 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6022 `Si <- (Al<=0.1, Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1]` | #6056, #6058, #6060 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6049 `Si <- (Al<=0.6, Ca<=0, K<=0.3, Mg<=0.1, Na<=0.4) [RHS<=1]` | #6070, #6075, #6147, #6150, #6152, #6155, #6162, #6176, #6178, #6180, #6197 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6051 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #6166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6057 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6064, #6189, #6212 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6114 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #6261 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6115 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #6185 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6123 `Si <- (Al<=0.2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1]` | #6255 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6126 `Si <- (Al<=0.7, K<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6237 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6236, #6252 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6262 `Si <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #6278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6369 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #6285, #6286, #6287, #6291, #6320, #6321, #6322, #6328, #6334, #6367, #6400, #6440, #6442, #6444, #6445, #6446, #6447, #6448, #6449, #6451, #6465, #6487, #6488, #6492, #6493, #6494, #6495, #6500, #6522, #6527, #6551 | condizione ridondante × 31 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6294, #6312, #6313, #6469, #6474, #6563 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6295 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #6310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6385, #6452, #6460, #6466 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302, #6317, #6478, #6509, #6510 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6306, #6307, #6318, #6470 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #6304 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6314, #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6305 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6319, #6481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6329 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #6390, #6395, #6427 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6330 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #6431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6378 `Si <- (Al<=0.2, Ca<=0, ID<=8, K<=0.2, Na<=0.4) [RHS<=0.9]` | #6335, #6338, #6346, #6347, #6349, #6351, #6352, #6353, #6357, #6358, #6359, #6360, #6380, #6396, #6455, #6516, #6517, #6518, #6519, #6531, #6539, #6549 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.9 | #6416 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6337, #6356 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418, #6426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6377 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #6355, #6419 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6473 `Si <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6362, #6436, #6482 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6368 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6398, #6399, #6521, #6528, #6529 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6386 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #6393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6403 `Si <- (Al<=0.1, Ca<=0, K<=0.4, Mg<=0, Na<=0.5) [RHS<=0.9]` | #6405, #6441, #6498, #6503, #6512 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6410 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6417 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #6435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6425, #6483, #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6454 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #6489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6456 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6468, #6505 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6648 `Si <- (Ca<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6564, #6565, #6566, #6642, #6643, #6644, #6645, #6646, #6676, #6679, #6711, #6712, #6714, #6716, #6752, #6760, #6813, #6816, #6817, #6819 | condizione ridondante × 20 |
| RHS=Si, soglia 0.8 | #6571 `Si <- (Al<=0.1, Ca<=0, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.8]` | #6675, #6687, #6757, #6759, #6806, #6849 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6624 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6580, #6584, #6585, #6588, #6607, #6608, #6611, #6613, #6621, #6631, #6632, #6635, #6661, #6670, #6725, #6768, #6769, #6791, #6794, #6807, #6808, #6809, #6810, #6811, #6812, #6841, #6845, #6865, #6870 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6688 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6601, #6776 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6625, #6633, #6691, #6723, #6729, #6835 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6626, #6694, #6721 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6627 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6628, #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6668 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #6629, #6702, #6708 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6634, #6796, #6839 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6851 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6649 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6659 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #6672, #6706 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6667, #6874 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6669 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6671 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #6703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6678 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6692 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #6727, #6798, #6836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6699 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6700 `Si <- (Al<=0.1, ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #6705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6719 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6783, #6785, #6786, #6831, #6833, #6842 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #6722 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6795 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6724 `Si <- (Ba<=0, ID<=12, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6805 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6728 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6789 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6734 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #6748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6782 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #6799, #6802, #6830, #6844 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6792 `Si <- (Al<=0.2, Ba<=0, ID<=12, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6797 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6958 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #6889, #6908, #6909, #6919, #6923, #6953, #6954, #6955 | condizione ridondante × 8 |
| RHS=Si, soglia 0.7 | #6964 `Si <- (Ba<=0, ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.7]` | #6899, #6900, #6903, #6904 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #6926 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #6907, #6921, #6927, #6935, #6937, #6939, #6966 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6911 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #6920, #6924, #6934, #6965 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #6915 `Si <- (Al<=0.1, Mg<=0, Na<=0, Type<=0) [RHS<=0.7]` | #6914, #6916, #6932 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6928 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #6940, #6948, #6949 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #6968 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6936, #6952, #6969 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #7019 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #7000, #7027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #7014 `Si <- (Al<=0.1, Ca<=0, Mg<=0, Na<=0) [RHS<=0.6]` | #7056 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #7042 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.3) [RHS<=0.6]` | #7044, #7045, #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #7057 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #7160 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #7089 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #7096, #7100, #7112, #7118, #7120, #7125, #7128, #7129 | condizione ridondante × 8 |
| RHS=Si, soglia 0.4 | #7161 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #7166, #7187, #7212 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7251 `K <- (Al<=0.8, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7270, #7276 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7269 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7303 `K <- (Ba<=1, ID<=3, Na<=0.4, Si<=1.2) [RHS<=1.2]` | #7278 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7280 `K <- (Ba<=1, Ca<=3, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #7292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7311 `K <- (Al<=1.2, Ba<=0, Si<=0.1) [RHS<=1.1]` | #7416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7313 `K <- (Ba<=0, Ca<=2, Mg<=1.2, Na<=0.8) [RHS<=1.1]` | #7321, #7359 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7314 `K <- (Ca<=2, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7336, #7404, #7425 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7320 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=1.2, Type<=5) [RHS<=1.1]` | #7326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7322 `K <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=2) [RHS<=1.1]` | #7376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7323 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1.2, Type<=1) [RHS<=1.1]` | #7324, #7325, #7397 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.1 | #7374 `K <- (Al<=0.1, Ca<=1, Na<=0.2) [RHS<=1.1]` | #7330 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7375 `K <- (Al<=0.2, Ca<=1, Na<=0.1) [RHS<=1.1]` | #7340, #7429 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7344 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=1.1]` | #7379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7345 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=1.1]` | #7390 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7363, #7365, #7384, #7385 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7366 `K <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=1.2, Si<=1) [RHS<=1.1]` | #7369, #7370, #7389 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7371 `K <- (Ba<=0, Ca<=8, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=1.1]` | #7372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7378 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.6) [RHS<=1.1]` | #7391 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7406 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2) [RHS<=1.1]` | #7411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7420, #7423 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7474 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=1.2) [RHS<=1]` | #7434, #7578 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7436 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Type<=0) [RHS<=1]` | #7488, #7489, #7490, #7514, #7515, #7516, #7517, #7551, #7552, #7553, #7554 | condizione ridondante × 11 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7547 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7584 `K <- (Al<=0.5, Ba<=1, Ca<=1, ID<=12) [RHS<=1]` | #7440 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7443 `K <- (Ba<=1, Ca<=1, Na<=1.2, Type<=1) [RHS<=1]` | #7470 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7444, #7494, #7537, #7561, #7563 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7448 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.2) [RHS<=1]` | #7463, #7528, #7550, #7587 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7449 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #7564, #7571 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7462 `K <- (Al<=0.6, Ba<=1, Ca<=1, Mg<=1.2, Type<=0) [RHS<=1]` | #7577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7467 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.2, Type<=3) [RHS<=1]` | #7469, #7538 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7471, #7475 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7472 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.2) [RHS<=1]` | #7501, #7567, #7586 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7476 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #7498, #7499, #7500, #7565, #7566 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7541, #7542 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7479, #7502, #7510 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7483 `K <- (Al<=1.2, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7486 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=3) [RHS<=1]` | #7555 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7520 `K <- (Al<=1.2, Ba<=0, Mg<=0.6, Na<=1.2, Si<=1) [RHS<=1]` | #7532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7548 `K <- (Ba<=0, Ca<=2, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=1]` | #7569 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7583 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #7568 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7588 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #7591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7626 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7596, #7597, #7709, #7710 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7643, #7644, #7645, #7648 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7602 `K <- (Al<=0.5, Ba<=1, Ca<=1, Na<=1, Type<=3) [RHS<=0.9]` | #7634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7686 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #7607, #7609, #7616, #7716 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7608, #7614, #7688, #7744 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7713 `K <- (Ca<=1, Na<=0.8, Si<=1.2, Type<=2) [RHS<=0.9]` | #7610, #7655, #7714 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7611 `K <- (Ba<=1, Ca<=1, Na<=1, Type<=0) [RHS<=0.9]` | #7750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7613 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #7640, #7657 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7687 `K <- (Ca<=1, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7615, #7654, #7715, #7717, #7736, #7737, #7755, #7756 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7619 `K <- (Ba<=0, Mg<=1.2, Na<=1, Si<=1, Type<=0) [RHS<=0.9]` | #7676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7751 `K <- (Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7620, #7646, #7680, #7702, #7726 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #7624 `K <- (Ba<=1, Ca<=1, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.9]` | #7636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7625 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1, Type<=0) [RHS<=0.9]` | #7627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7628 `K <- (Al<=1.2, Ba<=0, Ca<=1, Mg<=1.2, Si<=0.9) [RHS<=0.9]` | #7630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7739 `K <- (Ba<=1, Ca<=1, Na<=0.8, Si<=1) [RHS<=0.9]` | #7638 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7745 `K <- (Ca<=1, Si<=0.5, Type<=0) [RHS<=0.9]` | #7641 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7647 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=0.9]` | #7649, #7681, #7703 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7663 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Type<=0) [RHS<=0.9]` | #7652, #7653, #7720 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7664, #7690, #7743 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7668, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7670 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=0.9]` | #7673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7691 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7696 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=0.9]` | #7697, #7698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #7712 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #7718, #7738 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7730 `K <- (Al<=0.3, Ba<=2, Ca<=1, Si<=0.6) [RHS<=0.9]` | #7719, #7722, #7731 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7721 `K <- (Al<=0.5, Ca<=1, Si<=0.5, Type<=5) [RHS<=0.9]` | #7723, #7732 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7758 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #7763, #8030, #8031, #8047, #8048, #8151 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7944 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=12, Type<=0) [RHS<=0.8]` | #7765, #8049, #8050, #8093, #8095, #8096 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7772 `K <- (Ba<=0, ID<=7, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #7812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7779, #7780, #7807, #7810, #7865, #7904, #8021, #8022, #8024, #8025, #8104, #8105, #8106, #8118, #8119, #8143, #8144, #8145, #8155 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8075, #8080 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7903 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #7802 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7864, #7901, #7909, #7922, #7973, #8081, #8094, #8146, #8147 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8121 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=1) [RHS<=0.8]` | #7808, #7929, #8122, #8134 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #7809, #8023, #8133 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7813 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=1.2) [RHS<=0.8]` | #7846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #8036, #8150 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #8037 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #8084, #8102 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7820, #7835, #7853, #7914, #7995, #8051, #8097 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7879 `K <- (Ca<=1, ID<=7, Si<=1.2) [RHS<=0.8]` | #7837 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7838 `K <- (Ba<=0, Ca<=2, ID<=12, Si<=0.6) [RHS<=0.8]` | #7839, #8098 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7840 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.2) [RHS<=0.8]` | #8131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7841 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #8062, #8063 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7847 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #7850, #7912, #7913, #8091, #8092 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8157 `K <- (Ca<=1, ID<=7, Na<=1.2) [RHS<=0.8]` | #7852, #8055 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7860, #7905, #8035 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7857 `K <- (Al<=0.1, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #7955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7939 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=1.1) [RHS<=0.8]` | #7861, #7862, #7928, #7937, #8043 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8066 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #7915, #8065, #8139 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7918 `K <- (Ba<=0, ID<=7, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=0.8]` | #7919, #8045, #8046 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7920 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924, #7925, #7952, #7953 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #7954, #8083 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #8040 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7985 `K <- (Al<=1.1, Ba<=0, ID<=7, Mg<=1.2, Na<=1.2) [RHS<=0.8]` | #7986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8128 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #8060, #8061 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #8110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8109 `K <- (Ba<=1, Ca<=1, Na<=0.5, Si<=1.2) [RHS<=0.8]` | #8111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8161, #8238, #8239, #8304, #8518, #8556, #8557, #8632, #8667, #8668 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8392 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #8162, #8303, #8439, #8520, #8669 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8502 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=1.2) [RHS<=0.7]` | #8163, #8169, #8243, #8337 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8166, #8167, #8200, #8574, #8664, #8665, #8694, #8696 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8170 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.2) [RHS<=0.7]` | #8241, #8701 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8174 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8398, #8566 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8197, #8234, #8235, #8274, #8456, #8462, #8467, #8540, #8585, #8596, #8670, #8671, #8733, #8734 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #8203 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #8336, #8355, #8416, #8718, #8719 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8209, #8211, #8212 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8214 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8565, #8728 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8222, #8226, #8227, #8229, #8287, #8363, #8364, #8365, #8369, #8384, #8474, #8492, #8493, #8507, #8517, #8558, #8588, #8590, #8592, #8624, #8625, #8636, #8680, #8753, #8754, #8765, #8767, #8768 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #8298 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #8223, #8309, #8385, #8431, #8472, #8475, #8479, #8494, #8499, #8751 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8752 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8225 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8311 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Si<=0.6) [RHS<=0.7]` | #8228, #8373, #8515 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8594 `K <- (Al<=0.1, Ba<=0, ID<=12, Si<=0.2) [RHS<=0.7]` | #8233, #8366, #8370, #8682 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8236 `K <- (Ba<=0, Fe<=0, ID<=4, Mg<=1.2, Si<=1.2) [RHS<=0.7]` | #8458, #8735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8240 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #8301, #8388, #8406, #8407, #8655 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8644 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #8242, #8684, #8702, #8707 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8244, #8651, #8705, #8706 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8748 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8256, #8356, #8415, #8449, #8749 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8257, #8258, #8417, #8418, #8560, #8697, #8698, #8746, #8747 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8253 `K <- (Ca<=1, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8254 `K <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #8450, #8640 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8286 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8367, #8376, #8656, #8661 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8394, #8395 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8310 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #8391, #8396, #8438, #8495, #8500 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8645 `K <- (Al<=0.2, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8314, #8338, #8340, #8374, #8505, #8514 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8324 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #8445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8325 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8368, #8584, #8614, #8729 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8335 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8339, #8424 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8371 `K <- (Al<=0.2, Ba<=1, Ca<=1, Na<=1.2, Si<=1.1) [RHS<=0.7]` | #8423, #8425 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8408 `K <- (Al<=1.2, Ba<=0, ID<=1) [RHS<=0.7]` | #8381, #8382, #8383, #8563, #8626 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8387 `K <- (Ca<=1, ID<=1, Si<=1.2) [RHS<=0.7]` | #8621, #8758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8389 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2) [RHS<=0.7]` | #8393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8401 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.1, Type<=4) [RHS<=0.7]` | #8572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8639 `K <- (Ca<=1, Na<=1.1, Si<=0.3, Type<=4) [RHS<=0.7]` | #8422, #8709 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8716 `K <- (Ca<=1, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8442 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8444, #8720 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8532, #8595 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8623 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=6, Si<=1.2) [RHS<=0.7]` | #8513 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8628 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, Si<=1, Type<=2) [RHS<=0.7]` | #8629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8633 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.5, Type<=3) [RHS<=0.7]` | #8703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8646 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9703, #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8773 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #9460 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8845, #9577, #9605 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8782, #8920, #9035, #9037, #9081, #9087, #9128, #9187, #9239, #9262, #9334, #9351, #9395, #9504, #9657, #9669, #9696 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8789, #8793, #9056, #9088, #9219, #9364 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #8791, #8792, #8876, #9068, #9472, #9640, #9667 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8900, #9057, #9101, #9470, #9471 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8804, #8805, #8927, #8928, #8929, #8930, #8933, #8934, #8935, #9153, #9154, #9155, #9162, #9356, #9357, #9358, #9410, #9544, #9545, #9546, #9547, #9548, #9632, #9633, #9634, #9635, #9636, #9639 | condizione ridondante × 27; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9000 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.2) [RHS<=0.6]` | #8836, #9109, #9384, #9385 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8842 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #9522, #9542, #9707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9075 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8846, #8847, #8849, #9050, #9084, #9156, #9158, #9159, #9160, #9161, #9359, #9578, #9579, #9582, #9625, #9627, #9628 | condizione ridondante × 10; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #8856, #8988, #8989, #9080, #9091, #9614 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #8854, #9085 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #8861, #8883, #9114, #9433, #9621 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9048 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #8871, #9232, #9432, #9689 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9025 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #8872, #9089, #9221, #9254, #9255, #9487, #9693 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8888 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #8889, #8890, #8898, #9007, #9013, #9014, #9370, #9389, #9508 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8891, #9138 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8916 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #9009, #9010, #9285, #9286 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #8931, #9198, #9637, #9638 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8921 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9129, #9251, #9281, #9664 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #8926, #8932, #9163, #9196, #9556, #9630 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8971 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8987 `K <- (Al<=0.5, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8990 `K <- (Al<=0.1, ID<=4, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9020, #9243, #9257 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9003 `K <- (Ba<=0, Ca<=2, ID<=3, Na<=0.8) [RHS<=0.6]` | #9004, #9454, #9687 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201, #9390, #9457 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9600 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #9023, #9296, #9519 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #9069 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9453 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #9036, #9041, #9055, #9168, #9411, #9590, #9593, #9609 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9045 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9108, #9429, #9665 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #9233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9052, #9054, #9360, #9361, #9362, #9626 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9053 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9688 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9110, #9200 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9152 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9355, #9629 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9157 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9592, #9612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #9581, #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9561 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9953, #9969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9719, #9721, #9757, #9834, #9840, #9905, #9912, #9913, #9943, #9960, #9962 | condizione ridondante × 11 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9802, #9803, #9820, #9944, #9963 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9718, #9815, #9842 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9889 `K <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0) [RHS<=0.5]` | #9724, #9782, #9886 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9733 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9801, #9832, #9848, #9849, #9954 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9734 `K <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9763, #9777, #9879 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9754, #9755, #9856 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9758 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #9751, #9808, #9927 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9780 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9920, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9838 `K <- (Al<=0.1, Ca<=1, ID<=8, Na<=0.2, Si<=1.2) [RHS<=0.5]` | #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10116 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #9981, #10066, #10118 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #10142 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.4]` | #9986, #10085, #10088 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #10059 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #9990 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #9991 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #10058 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10037 `K <- (Ca<=1, Mg<=0, Na<=0, Si<=0.7) [RHS<=0.4]` | #10002, #10130, #10131, #10133, #10147 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10201, #10241 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #10189 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #10226 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #10338 `K <- (Al<=0.3, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #10344, #10346, #10381, #10398, #10405, #10408, #10532 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #10360 `K <- (Ca<=1, ID<=12, Mg<=0, Na<=0) [RHS<=0.2]` | #10345, #10382, #10401, #10418, #10457, #10480, #10488, #10496, #10510, #10526, #10534 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10403 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #10361 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #10594 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #10751 `Ca <- (Ba<=12) [RHS<=11]` | #10748, #10749, #10750, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #10758 `Ca <- (Type<=4) [RHS<=10]` | #10756, #10757 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10762, #10763, #10767, #10770 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764, #10769 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10788 `Ca <- (Al<=1, Na<=1.2) [RHS<=8]` | #10774, #10778, #10781, #10785, #10787 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10776, #10789 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10782, #10786 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10840 `Ca <- (ID<=12, K<=0.5, Na<=0.7) [RHS<=7]` | #10793, #10837 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10852 `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10795, #10796, #10800, #10824, #10830, #10843, #10844, #10863 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10828 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #10798, #10829, #10864 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10825, #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10801, #10803, #10806, #10808, #10820, #10822, #10842, #10851 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10804, #10823, #10845 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10812 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #10838, #10839 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10813, #10831, #10855, #10861 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10867 `Ca <- (Al<=0.8, Na<=1.2, Si<=0.5) [RHS<=6]` | #10956, #11004 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975, #11006 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10910 `Ca <- (K<=0, Si<=1.1, Type<=4) [RHS<=6]` | #10869, #10894, #10967 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10906, #10968, #10991 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10873 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10874 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #10875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10882, #10897, #10900, #10923, #10940, #10982, #10984, #11000 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10884 `Ca <- (Al<=1.2, Ba<=1, Mg<=1.2, Si<=1.2) [RHS<=6]` | #10883, #10935, #10943, #10964, #10966, #10979, #10986 | sbilanciata × 7 |
| RHS=Ca, soglia 6 | #10885 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #10903, #10960 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886, #10887, #10889, #10892, #10936, #10947, #10948 | condizione ridondante × 7 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10888, #10890, #10973 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10891 `Ca <- (Al<=0.8, K<=1.2, Na<=0.5, Si<=1.2) [RHS<=6]` | #10946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10898 `Ca <- (K<=0.5, Na<=1.2, Si<=1.2, Type<=0) [RHS<=6]` | #10992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10899, #10988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10921 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #10901, #10933, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10963 `Ca <- (Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=6]` | #10915, #10920, #10976 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10916, #10934, #10938, #10941, #10950, #10981 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10926, #10928 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10965 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10944 `Ca <- (Al<=1.2, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #10945, #10980 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10952, #10953 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10954 `Ca <- (Al<=0.7, Na<=1.2, Si<=1.2, Type<=1) [RHS<=6]` | #10955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10969, #10998 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10970 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #10997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11012 `Ca <- (Al<=0.4, ID<=4, Na<=1.2) [RHS<=5]` | #11157, #11260 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11013 `Ca <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=5]` | #11158, #11283 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11014 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11170 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11042, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11242 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #11025, #11078, #11097, #11203 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11028, #11029, #11056, #11130, #11133, #11184, #11195, #11227, #11289 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #11239 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2) [RHS<=5]` | #11032, #11177 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11094, #11145, #11147, #11171, #11175, #11240, #11267, #11285, #11286, #11287 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11152 `Ca <- (K<=1, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11036, #11051, #11052, #11053, #11095, #11144, #11146, #11150, #11178, #11202, #11219, #11223, #11263, #11266 | sbilanciata × 11; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11037 `Ca <- (Mg<=0, Na<=0.3) [RHS<=5]` | #11210 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11079, #11101 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11043, #11104 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11220, #11222 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11046 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #11143, #11151, #11179, #11215, #11264 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11047 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #11211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11048, #11128, #11275 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11127 `Ca <- (Al<=0.6, ID<=12, Si<=0.3) [RHS<=5]` | #11049, #11282 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11050 `Ca <- (ID<=12, K<=0.3, Si<=1.2) [RHS<=5]` | #11120, #11174 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11183 `Ca <- (Al<=0.3, Ba<=0, Na<=1.2, Si<=0.5) [RHS<=5]` | #11055, #11193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11057 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11058 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #11065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11230 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #11059, #11068 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180, #11190 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11182 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #11062, #11192 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186, #11197 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11066 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11199 `Ca <- (Al<=0.7, Na<=0.9, Si<=0.2, Type<=1) [RHS<=5]` | #11067, #11188, #11200 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11069, #11189, #11224, #11290 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11070, #11073, #11074, #11234 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11236 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #11071, #11075, #11077 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11235 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #11072, #11233 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11080, #11271 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11085 `Ca <- (K<=0.2, Na<=1.1, Si<=1.1, Type<=0) [RHS<=5]` | #11084, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11086 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11173, #11262 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11092 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11259 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11112, #11165, #11253 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11268, #11284 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11134, #11231, #11292 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11132, #11225, #11291 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11218, #11265 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11204 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11168 `Ca <- (Al<=1.2, ID<=12, Mg<=1.2, Type<=0) [RHS<=5]` | #11270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11172 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #11274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11194 `Ca <- (Al<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=5]` | #11249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11212 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=5]` | #11216 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11272 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11447 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=4]` | #11293, #11310, #11352, #11383, #11413, #11444, #11446, #11449, #11468, #11473, #11474, #11483, #11496, #11544, #11597 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #11294 `Ca <- (Al<=0.1, ID<=11, Na<=0.1) [RHS<=4]` | #11377 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11296 `Ca <- (Al<=1.2, Ba<=2, Mg<=1.2, Na<=0) [RHS<=4]` | #11321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11407, #11412, #11509, #11523, #11602 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11409, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #11520 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11410, #11605 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11303 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #11367, #11491 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11332 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11308, #11323, #11324, #11334, #11380, #11385, #11386, #11414, #11482, #11484, #11510, #11512, #11514, #11594, #11595 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11333, #11338, #11381, #11451, #11469, #11485, #11528, #11552, #11596 | condizione ridondante × 10 |
| RHS=Ca, soglia 4 | #11450 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=4]` | #11311, #11331, #11379, #11382, #11401, #11513, #11555, #11588 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11375, #11411, #11445, #11529, #11553, #11554 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11318 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.3, Type<=2) [RHS<=4]` | #11325, #11586 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11326 `Ca <- (Al<=1, Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #11400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11336 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #11328 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11593 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11329 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11335 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #11330, #11337, #11384, #11387 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11396 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #11339, #11408, #11486, #11517 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11499 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.2, Type<=1) [RHS<=4]` | #11341, #11346, #11369, #11416 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11502 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #11345, #11415, #11423 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11477 `Ca <- (ID<=12, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=4]` | #11351, #11559 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11426, #11427, #11428 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11354 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #11359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11572 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11518 `Ca <- (K<=0.2, Na<=0, Si<=1.2) [RHS<=4]` | #11363 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11376, #11575, #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11551 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11434 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | #11373, #11433, #11435, #11443, #11481, #11492 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11532, #11534, #11562 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11392 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11533 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11535 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=1) [RHS<=4]` | #11395, #11465 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11584 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=4]` | #11399, #11402 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11404 `Ca <- (Al<=0.8, ID<=12, Si<=0) [RHS<=4]` | #11406, #11580, #11582 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11429 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11430 `Ca <- (Al<=0.4, K<=0.3, Na<=1.1, Si<=0.6, Type<=0) [RHS<=4]` | #11431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11547, #11548, #11560 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11448 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=4]` | #11556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11581 `Ca <- (ID<=12, Na<=0.4, Si<=0.5) [RHS<=4]` | #11478 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11493, #11550, #11565, #11566 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11567 `Ca <- (Al<=0.4, K<=1.2, Mg<=1.2, Na<=0.9) [RHS<=4]` | #11495, #11558 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11504, #11505 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11545 `Ca <- (Ba<=2, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=4]` | #11531, #11583 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11536 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.2) [RHS<=4]` | #11578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11561 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11549 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11589 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.3, Si<=1.2) [RHS<=4]` | #11590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11796 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11613, #11616, #12246 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11905, #11967, #11982, #12352, #12359, #12433 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #12026, #12360, #12399, #12459 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12217 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #11620, #11914, #11962, #11984, #12022, #12096, #12102, #12222, #12248 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12207 `Ca <- (K<=1.2, Mg<=1.2, Na<=0) [RHS<=3]` | #11621, #12361, #12362, #12396 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11622 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #11909, #12256 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11624, #11908, #12253 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11625 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #11989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11626 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #12231 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11631, #11669, #11670, #11671 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11635 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #12380, #12393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11758, #11920, #11942, #11944, #12129, #12378, #12383, #12395, #12451, #12464 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11686, #11845, #11881, #12387, #12392 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11927 `Ca <- (Al<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=3]` | #11641, #11795, #12176 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12012 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #11643, #12322 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11644 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.2, Si<=0.5) [RHS<=3]` | #11707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #12228 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12469 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #11647, #12312, #12324 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12421 `Ca <- (Al<=0.5, ID<=9, K<=1.2, Si<=0.3) [RHS<=3]` | #11648, #11710 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11649, #11711 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11650, #11712, #12186, #12309, #12318, #12470 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651, #12316, #12317, #12472 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11653 `Ca <- (ID<=12, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #11804, #12008 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #12002, #12007 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11655 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #11656, #12006 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12323 `Ca <- (ID<=3, K<=1.2, Na<=0.7, Si<=0.3) [RHS<=3]` | #11658, #12473 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11661, #11725 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11663 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #11667, #11728, #11753, #12128 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11665 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Type<=0) [RHS<=3]` | #11998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11937 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=3]` | #11675, #12488 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12074 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #11676, #11936, #12487 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11677, #11682, #12489 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11882 `Ca <- (K<=0.4, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=3]` | #11679 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12080 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #11680 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12382 `Ca <- (Al<=0.1, Mg<=1.2, Si<=1, Type<=1) [RHS<=3]` | #11681, #12073, #12199 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11684 `Ca <- (Ba<=0, ID<=4, Si<=0.2) [RHS<=3]` | #11953, #12062 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #11954, #12070 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764, #11768, #11778, #11860, #11861, #12279 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11688, #11695, #11769, #11836, #12095, #12268, #12431 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11691, #11775, #11834, #12100 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11692 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.2, Si<=1.2, Type<=1) [RHS<=3]` | #11890, #11892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12284 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #11693, #11771, #11835, #11848, #11856, #11865, #12272, #12273, #12290 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12076, #12432 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11696, #11879, #11880, #12194, #12338 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12021 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=3]` | #11699, #11705, #11773 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12014 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11700 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11704, #11871, #11885, #11945 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12016 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11702, #11941, #12078 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703, #11957 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11706, #11829, #11862, #11863, #12342 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11708, #11874, #12313 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11713 `Ca <- (Al<=0.5, ID<=12, K<=0.2, Na<=0.8, Si<=1.2) [RHS<=3]` | #11875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #11738, #12171 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11717 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11718 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #11743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11720 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11722 `Ca <- (Al<=0.3, K<=0.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11723, #11755 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11727, #11737, #12142 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11735, #11736 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11928 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #12137, #12140, #12147 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #11745 `Ca <- (Al<=0.2, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11746 `Ca <- (Al<=0.2, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12148 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11917 `Ca <- (Al<=0.6, Na<=0.2, Si<=0.4, Type<=0) [RHS<=3]` | #11748, #11932, #12149 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #12389, #12452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11948, #12385 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11770 `Ca <- (Ba<=0, K<=0.9, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=3]` | #11763, #11772, #11777, #11847, #11852, #11853, #11854, #11855, #12033, #12091, #12337 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12267 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=3]` | #11766, #11818, #11822, #11886, #11887, #12153, #12195, #12339, #12428 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12215 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Type<=1) [RHS<=3]` | #11767, #12083, #12084, #12085, #12086, #12092, #12277 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11832 `Ca <- (Al<=1.2, K<=1.1, Mg<=1.2, Na<=1, Si<=0.4) [RHS<=3]` | #11774, #12345, #12349 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #12025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12229 `Ca <- (ID<=1, Mg<=1.2, Si<=1.1) [RHS<=3]` | #11780, #12052, #12063 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11782 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #12108 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11783 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11784 `Ca <- (Al<=1.2, ID<=2, Mg<=1, Na<=1.2) [RHS<=3]` | #12056, #12109, #12236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12057 `Ca <- (ID<=12, K<=1.2, Mg<=1, Na<=1.1) [RHS<=3]` | #11786, #11792, #11793, #11964, #12049, #12054, #12055, #12058, #12110, #12113, #12115, #12235, #12237, #12238 | sbilanciata × 7; condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12297 `Ca <- (ID<=2, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11788 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #12111 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794, #12112, #12114 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #11803, #12418 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11805 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #12187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11807 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #12042, #12305 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11977 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.6, Na<=0.9) [RHS<=3]` | #11809, #11819, #12093, #12364, #12365, #12466 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11810 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1) [RHS<=3]` | #11823, #12328 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11935 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11811 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11812 `Ca <- (Al<=0.6, K<=0.6, Mg<=1.2, Na<=1.1, Si<=1) [RHS<=3]` | #11826, #11841, #12327 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11813 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.2, Na<=0.7, Si<=1.2) [RHS<=3]` | #11893, #12241, #12331 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | #11814, #12155, #12332 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11815, #11894, #12242, #12335 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11978 `Ca <- (Al<=0.3, K<=1.1, Mg<=0.6, Na<=0.9) [RHS<=3]` | #11816, #12247, #12336 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12271 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | #11817, #11866, #11878, #12295, #12485 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12094 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=3]` | #11820, #12192, #12493 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11821 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.2, Na<=0.9, Si<=0.9) [RHS<=3]` | #12193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12283 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=1) [RHS<=3]` | #11825, #12265 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12204 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.1, Si<=0.8, Type<=3) [RHS<=3]` | #11827, #11851, #12151, #12154, #12156, #12329 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11877 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #11828, #11864, #12200, #12285, #12341 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830, #11867, #11869 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12201 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.5, Type<=3) [RHS<=3]` | #11831, #12494 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #11858, #11870, #12017, #12099, #12346 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12292 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #11838 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11839 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #12106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11840 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #12105, #12107 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11843 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=3]` | #12344 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12384 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11844, #12197 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12394 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.2, Type<=3) [RHS<=3]` | #11846, #12101, #12294 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12330 `Ca <- (Al<=0.6, Ba<=1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=3) [RHS<=3]` | #11849, #11850, #12333 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11859, #12045, #12343, #12348 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11876 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #11872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12326 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #11873 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #12216, #12280, #12491 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11960, #11979, #12047, #12221, #12441, #12442, #12443, #12490 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12351 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #11888, #11889, #12239, #12240, #12353 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12249 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11896 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #11895, #12254 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11897, #11902, #11906, #11981, #11992, #12245, #12262, #12373, #12436, #12440 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11898, #11899, #11903, #11907, #12255, #12263, #12437, #12446 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #11900 `Ca <- (Al<=0.3, Ba<=2, Mg<=0, Na<=1.2, Type<=4) [RHS<=3]` | #12090, #12438 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12355 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #11901, #12439 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11904, #11966, #12434 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12258 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=3]` | #11910, #11911, #12257, #12259 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11912, #11980, #12445 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #11913, #11973, #12260, #12435, #12447 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11915 `Ca <- (Al<=0.6, Ba<=1, Mg<=0.3, Na<=1.2, Type<=2) [RHS<=3]` | #12261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11929, #12031 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11931 `Ca <- (Al<=0, Na<=1, Si<=1, Type<=0) [RHS<=3]` | #11934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #12077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12066 `Ca <- (ID<=12, K<=0.5, Si<=0) [RHS<=3]` | #11956, #12181, #12188, #12211, #12406, #12425, #12426, #12476 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11961 `Ca <- (Ba<=0, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12226 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=3]` | #11963, #11985, #11991, #12444 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11988, #12354 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #12088, #12089 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12422 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12004 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12411 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=0.7) [RHS<=3]` | #12010, #12415 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12104 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12018 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #12020, #12227, #12276, #12278 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12032 `Ca <- (Na<=0.4, Si<=0.2, Type<=0) [RHS<=3]` | #12141 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12039 `Ca <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12497 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #12457 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12430 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #12043, #12196 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12495 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Si<=0.6, Type<=3) [RHS<=3]` | #12044, #12492 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #12300, #12409 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12060 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #12061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12064 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #12325 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12419 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #12184 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #12455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12087 `Ca <- (Al<=1.2, Ba<=2, Mg<=0, Na<=0.7, Si<=1.2) [RHS<=3]` | #12264, #12448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12281 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #12097, #12103 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12145 `Ca <- (K<=0.1, Na<=0.5, Si<=0, Type<=3) [RHS<=3]` | #12381, #12386, #12400, #12463 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #12486 `Ca <- (Al<=0.5, K<=0.5, Mg<=1.2, Si<=1.1, Type<=1) [RHS<=3]` | #12152, #12198, #12334 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12163, #12308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12159 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #12311, #12315 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12165 `Ca <- (Al<=0.9, ID<=12, K<=0.1, Na<=0.8) [RHS<=3]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12479 `Ca <- (ID<=12, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #12167 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12304 `Ca <- (Al<=1.2, ID<=12, Mg<=0.9, Na<=1.2, Type<=0) [RHS<=3]` | #12168 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12218 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #12169, #12202 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12180 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #12405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12185 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #12423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12379 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #12189, #12203, #12482 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #12410 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12219 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.2, Type<=2) [RHS<=3]` | #12252 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #12250 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12225 `Ca <- (K<=0.2, Mg<=1.2, Na<=1, Type<=2) [RHS<=3]` | #12243, #12251 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12244 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=3]` | #12372 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12340 `Ca <- (Al<=1.1, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #12347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12481 `Ca <- (ID<=7, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #12404 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12416 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Si<=0.5) [RHS<=3]` | #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12449 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=3]` | #12458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12450 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #12456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12460 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=1.2) [RHS<=3]` | #12461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12504 `Ca <- (Al<=0.1, ID<=2, Na<=1.2) [RHS<=2]` | #13611, #13725 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13639 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #12853, #13102, #13876, #13961 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12506 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=1.1, Type<=1) [RHS<=2]` | #12642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13869 `Ca <- (ID<=10, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #12507, #12630, #12834, #13649 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13970 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #12511 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12514 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #13559 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #13560 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12524, #12838, #13303 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12548, #12835, #13304, #13942 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12528 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #12529, #13314, #13389 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12532, #13214, #13783 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12533 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=2]` | #13317, #13898 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #12710, #12726, #13213, #13379, #13401, #13638 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #13201, #13925, #14003 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12537 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12690, #13219, #13336, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12538 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #12745, #13520 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12539 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12727, #13006, #13212, #13222, #13325, #13397, #13637, #13785, #13792, #13907 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12546, #12831, #13285, #13286, #13296, #13888 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12547, #12832, #13981, #14095 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12549, #12836 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12550 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.2, Si<=0.1) [RHS<=2]` | #12837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13949 `Ca <- (Al<=0.2, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12551, #12845, #13953 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12552, #12839, #13287 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12555 `Ca <- (ID<=12, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #12553, #12560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13436 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #12554, #13437, #13446, #13448, #13552, #13556, #13687, #13707, #13744 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12556 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=2]` | #13625, #13815 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12557 `Ca <- (ID<=12, K<=1.1, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #12558, #13807 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12564 `Ca <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #12559, #13812 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #12561 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #12628, #12638, #12646, #13110, #13605, #13648, #13654, #13690, #13713, #13754 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12563 `Ca <- (ID<=12, K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12593 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #12565, #13555, #13710, #13811 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12566, #13546, #13695, #13697, #13700 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12570, #12571, #12760, #12761, #12829, #13564 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12573 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #12574, #13236 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13066 `Ca <- (Ba<=0, Fe<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575, #13254 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578, #12632, #12633, #13349, #14054 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581, #12812, #13305, #13363, #13538, #13887, #14057 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13251 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #12583, #13561, #13619 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12585 `Ca <- (ID<=12, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12586, #12589 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12588 `Ca <- (ID<=12, K<=0.3, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13810 `Ca <- (Al<=0.5, ID<=10, Mg<=0.8, Na<=0.7, Type<=0) [RHS<=2]` | #12591 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776, #13366 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12612 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12867, #13591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13242 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.2, Si<=0) [RHS<=2]` | #12613, #12615, #12775, #12868, #12929, #12931, #12932, #12963, #12968, #12969, #13005, #13079, #13143, #13180, #13181, #13571, #13594, #13661, #13668, #13672, #13797, #13940, #14041, #14088 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13247 `Ca <- (Al<=0, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12614, #12621, #12917, #12957, #13517, #14090 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #13665, #14074 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13250 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=2]` | #12617, #12622, #13528, #13666, #13933 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #13662 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12619 `Ca <- (Al<=0.1, Ba<=0, K<=0.5, Mg<=0.9, Si<=1.2) [RHS<=2]` | #13485, #13588 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #12625, #12936, #13370, #13423, #13453, #13468, #13486, #13531, #14087, #14091 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13870 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #12634, #13656 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12650 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #12635, #12637, #12648, #13652, #13653, #13655 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12636 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13651 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12644 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #13657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12649 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Na<=0.5, Si<=0.5) [RHS<=2]` | #13264 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #12728, #13051, #13052 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12656, #12658, #12666, #13038, #13043, #13490, #13817, #13853 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12733 `Ca <- (Ba<=0, K<=0.4, Mg<=1.2, Na<=0.9, Si<=0.7) [RHS<=2]` | #12657, #13504 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13825 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.2, Si<=0.5, Type<=4) [RHS<=2]` | #12659 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12660, #12684, #12716, #12717, #12730, #13019, #13020, #13047, #13471, #13513, #13823, #13824, #13826, #13827, #13828, #13829, #13830, #13833, #13834 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #12755 `Ca <- (Ba<=0, K<=1.2, Mg<=0.5, Na<=0.8, Si<=0.9) [RHS<=2]` | #12661, #12662, #12663, #12725, #13462 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12715 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.2) [RHS<=2]` | #12664, #13018 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #12665, #12703, #12708, #13058, #13062, #13402, #13404, #13820, #13861 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13141 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #12668 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13521 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #12669, #12869, #12918, #13022, #13463 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13845 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12670, #13136 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13848 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12671 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13046 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=1.2) [RHS<=2]` | #12672, #13049 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13488 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=2]` | #12674 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12675, #12731, #12732, #12743, #12749, #13031, #13050, #13055, #13056, #13500, #13501, #13503, #13508, #13856, #13857 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12676 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12707, #12954, #12977, #12978, #13077 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #12677 `Ca <- (Ba<=1, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12953, #13074, #13115 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13088 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #12678, #13073, #13075, #13076, #13089, #13114, #13116, #13117, #13118, #13152, #13162, #13191, #13192, #13390, #13849, #13867 | condizione ridondante × 11; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #12899, #13396 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12873 `Ca <- (Al<=1.1, K<=1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #12680, #12712, #13142, #13144, #13496 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13987 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12693, #12971, #12972, #13196, #13932, #14082 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13630 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #12682, #13063, #13519, #13831, #13832, #13916, #13917, #13922 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12700 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #12685, #12989 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #12686, #13099, #13190, #13733, #13778, #13790 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12687 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.7, Type<=5) [RHS<=2]` | #12722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #12689, #13221, #13472 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12691, #12751, #12942, #13394, #13860 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12697, #13090, #13095 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13033, #13122, #13173, #13487, #13507 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13906 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #12699 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12704, #12974, #13083, #13931, #13985 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13491 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.3, Si<=1) [RHS<=2]` | #12705, #12734, #12735, #12736, #12753, #12757, #12905, #12907, #12908, #13189, #13493 | sbilanciata × 10; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12706 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.2, Si<=1.2, Type<=3) [RHS<=2]` | #12754, #13858 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13091 `Ca <- (K<=0.4, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12709, #12990, #13097 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12711 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=1.1) [RHS<=2]` | #13134, #13393, #13859 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13054, #13912, #13913 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12912 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12714, #12913, #13127 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #12718, #12874, #13847 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12719 `Ca <- (Ba<=1, K<=1.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #12933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14047 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12723 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12921, #12926, #13169, #13395 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12729, #12910, #13125, #13126, #13128, #13376, #13484 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12909 `Ca <- (Al<=0.9, K<=0.4, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=2]` | #12737, #13013, #13035, #13124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12738 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.2) [RHS<=2]` | #13017, #13028, #13059, #13839 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #12923, #12940, #12943, #13057, #13170, #13176, #13187, #13499, #13502 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12746 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0, Si<=0.8) [RHS<=2]` | #12898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13380 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #12752, #12993, #12994, #13391 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12756 `Ca <- (Ba<=0, K<=0.9, Mg<=0.3, Na<=0.5, Si<=1.2) [RHS<=2]` | #12890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12758, #12864 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12772 `Ca <- (Al<=1.2, K<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=2]` | #13624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12779, #13786 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12781 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #13618, #13620 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13315 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12783 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #12791, #13577, #13603 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12796 `Ca <- (Al<=0, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=2]` | #13606, #13610, #14015, #14016, #14021, #14024 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #12821, #12848, #13641, #13683, #13726, #13955, #13974, #13979 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12814, #13301, #13536, #13548, #13684, #13739 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13537, #13685 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #13696, #13945 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13549, #13550, #13701, #13702, #13703, #13704, #13706, #13753 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13809 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #13547, #13553, #13708 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12807 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #13554, #13698, #13709, #13711 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13813 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13544, #13715, #13716, #13814 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12818, #13983, #14065 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12854 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #12820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #12823, #13890, #13891 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13300 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=2]` | #12825, #12827, #13297, #13889 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13298 `Ca <- (Ba<=0, ID<=10, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12826, #13693, #13705 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13429 `Ca <- (ID<=1, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12849, #12850, #13282, #13294, #13535, #13738, #13980, #14092, #14093, #14094 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12851 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #13361, #13647, #13960 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12856, #13479 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12857, #13203, #13204, #13451, #13452, #13454, #13464, #13465, #13466 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13007 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13274 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #12862, #13316, #13329 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12925 `Ca <- (Al<=0.6, K<=1, Mg<=1.2, Na<=0.9, Si<=0.3) [RHS<=2]` | #12870, #12924, #13042, #13675 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12897 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #12872, #12915, #12916, #13012, #13131, #13146, #13593, #13598, #14067 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12985 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.8, Type<=4) [RHS<=2]` | #12875, #13024, #13048, #13840, #13866 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12877 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #13475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12878 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #13476, #13515 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12885, #13478, #13481 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12881 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #12882, #13480, #13482 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12883 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13138, #13147 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12888 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #12889, #13135, #13457 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13321 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #12892 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12893, #12894, #13139, #13140, #13473, #13512 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12900 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #12902, #12903, #13121, #13157, #13171, #13172, #13174, #13175 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030, #13851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12906 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.3, Si<=1.2) [RHS<=2]` | #13036, #13492, #13863 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13822 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13137, #13846 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #13044 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #12999, #13000, #14048 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12930 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.6, Na<=0, Si<=1.1) [RHS<=2]` | #13004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12935 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.2) [RHS<=2]` | #13133, #13159 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12938 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #12941, #13120 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #13014, #13015, #13188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #14031 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.2) [RHS<=2]` | #12946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12955 `Ca <- (Al<=0.5, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #12959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13934 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=2]` | #12958, #12966, #13029 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13228 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #12962 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13988 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13194, #13195, #13425, #13426, #13937, #13939, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12991 `Ca <- (Al<=0.5, Mg<=0.6, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12975, #13149, #13151, #13158, #13177 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12980, #13150, #13821 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12988 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12987 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13798 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13592 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=2]` | #13010, #13599 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13663 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #13023, #13129, #13182, #13183, #13184, #13185, #13186, #13676, #14072 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13674 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13027 `Ca <- (Al<=1.1, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #13844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13495 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=2]` | #13034, #13819 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13065, #13069, #13071, #13255, #13256, #13406, #13533, #14051 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #13081 `Ca <- (K<=0.5, Mg<=1.2, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #13082, #13084, #13087, #13119 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13092 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #13085, #13093, #13098, #13154, #13160, #13161, #13163, #13400, #13855, #13862 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13086 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=2]` | #13781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13094 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #13770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13100, #13882, #13963 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13875 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #13101, #13340, #13342, #13348 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13103 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #13107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13105 `Ca <- (ID<=10, K<=1.2, Na<=0.2, Si<=0.3, Type<=1) [RHS<=2]` | #13283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13106 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13132 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #13148, #13518 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13153 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #13178, #13179, #13850 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13164 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=5) [RHS<=2]` | #13852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13168 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #13854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13216 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #13197, #14011 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13199, #13755, #13773, #13774, #13791 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14002 `Ca <- (Al<=0.4, Ba<=1, K<=1, Mg<=0.3, Na<=0.9) [RHS<=2]` | #13200, #13202, #13927, #13997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13205, #13220, #13378 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13207, #13208, #13919 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13775, #13789 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13736, #13776, #13788 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13211, #13326, #13900, #14004 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13217, #13459, #13901, #14012, #14032 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13218, #13628 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13418 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0) [RHS<=2]` | #13225, #13226, #14038 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13722 `Ca <- (Al<=0.5, ID<=12, Si<=0) [RHS<=2]` | #13229, #13267, #13268, #13358, #13580, #13878, #14055, #14061 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #13231, #13578, #13596, #13667, #13670, #13795, #13936, #14035, #14066, #14089 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13237 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #13243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #14070 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13244 `Ca <- (Al<=0.2, K<=0.4, Mg<=1, Si<=0.2) [RHS<=2]` | #14075, #14084 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13260 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=0.8, Si<=1, Type<=1) [RHS<=2]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #14013, #14026 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13271, #13768, #13992, #13993, #13994 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13631, #13914, #13915, #13918, #13995, #13999, #14000 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #13273, #13629, #13633, #13765, #13767, #14006 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13275 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #14001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13276 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13281 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13278, #13280, #13288 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13557 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.6, Na<=0.3) [RHS<=2]` | #13299, #13545, #13694, #13699, #13749, #13750 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13439 `Ca <- (ID<=10, K<=1.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #13926, #14008 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13320 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=0) [RHS<=2]` | #13903, #14043 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13322, #13634, #13636, #13758, #13759, #13762, #13772, #13777 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13760, #13761 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13341 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #13343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13356 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #13345 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13353 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13721 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #13354, #13362 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #13367, #13430, #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #14060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13372 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13794, #14027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13514 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13399, #13403 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #14046 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13428 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13541 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13443 `Ca <- (ID<=3, K<=0.6, Mg<=1.2, Na<=1) [RHS<=2]` | #13435, #13542 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13438, #13714, #13748 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13445, #13551, #13751 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13470 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #13483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13477 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #13516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14028 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13498 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13509 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13923, #13924 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13510 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=2]` | #13842 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13682 `Ca <- (Al<=1.2, ID<=12, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13540, #13543, #13691, #13692, #13741, #13742, #13747 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #13752 `Ca <- (Ba<=0, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13558, #13712 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13645 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #13586, #13587, #14079, #14080 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13590 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #13597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13601, #13673, #13680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #13616, #13873 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13635 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #13756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13689 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13780 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13779 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.7, Na<=1, Type<=0) [RHS<=2]` | #13763, #13782 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13905 `Ca <- (Al<=0, Mg<=1, Na<=1.2, Type<=0) [RHS<=2]` | #13764 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13899 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #13769 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13835 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.9, Si<=0.3, Type<=3) [RHS<=2]` | #13838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13874 `Ca <- (ID<=2, K<=0.3, Na<=1.2, Si<=0.2) [RHS<=2]` | #13959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13920, #13921, #13996 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13982 `Ca <- (Ba<=1, ID<=7, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #14062, #14063 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13990 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #13991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14071 `Ca <- (Al<=0.8, K<=0, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15515 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #14099, #14375, #14398, #15426, #15557, #15758, #15766 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15520 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #14105, #14269, #14397, #14399, #14680, #15274, #15771, #15778, #15780, #15781, #15785 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14690 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14109, #14128, #14144, #14561, #14701, #14702 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14225 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14115, #14243, #14247, #14614, #14677 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14117 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14139 `Ca <- (Al<=0.6, ID<=11, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #14118, #14136, #14248, #14586, #14592, #14616, #15273 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #14129, #14137, #15191, #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14121 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14122, #14145, #14260 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14133, #14228, #14276, #14505, #14531, #15187, #15233, #15254, #15259, #15304, #15343, #15350, #15434, #15670, #15672, #15850 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #15213, #15240, #15267 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14596, #15241, #15248, #15249 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14140 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14147, #14149, #14150, #15271 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14645, #15210, #15243, #15246 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14143 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #15174, #15190 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15310 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #14146 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15706, #15816 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15814 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14165 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14166, #14189, #15606 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #14168, #14188, #14646, #14665, #14674, #14681 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14169 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #14171, #14174, #14659 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14660 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=0.6, Si<=1.2) [RHS<=1]` | #14170, #14662 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14172 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #14173, #14217, #14245, #14568, #14663, #14664, #14666 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #15607, #15610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #14698, #14699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15505 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14183, #14411, #14539, #14706, #15222, #15270, #15663, #15755, #15772, #15782, #15913 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14241, #14244, #14611, #14684, #15212, #15265, #15752, #15914 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14185 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15754 `Ca <- (Ba<=0, ID<=1, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #14190, #14537, #14669, #14722, #14723, #14724, #15910, #15911, #15912 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14191 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #14202, #14281, #15545, #15551, #15613, #15614, #15616, #15738 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14194 `Ca <- (ID<=12, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #14286, #14287, #14292, #14300, #14301, #14313, #14498, #14521 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #15175, #15182, #15341, #15342 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14199 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #14297, #14517 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15242, #15345 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14201, #15500 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14410 `Ca <- (Al<=0.7, ID<=1, K<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14204, #14993, #14994, #15030, #15166, #15167, #15168, #15171, #15321, #15322, #15423, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14205 `Ca <- (Al<=0.5, Ba<=1, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14230, #14239, #14552, #14607, #14644 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14210 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14208, #14213, #14216 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14211, #14214, #15617 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14212 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.2) [RHS<=1]` | #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14218 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #14222, #15028, #15199 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15189 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14223, #14238, #14606, #15176, #15188, #15256, #15257 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14224 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #14585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15192 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14226, #14250, #14583, #14598, #14622 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14232, #14234, #14235, #14589, #14597, #14599, #14602, #15205, #15258, #15261 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15223 `Ca <- (ID<=6, K<=1.2, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233, #15262 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14242 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=1]` | #14240, #14249, #14608, #14612 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14252 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14630, #15327, #15736 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14253 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14254 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14255 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14256 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15561 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #14257, #14637 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15206 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #14258, #14600 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14609 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14259, #14613 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14263, #15699, #15701, #15803 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14273 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14271, #14408, #15309, #15669, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14277 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14499, #14507, #15748 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14278 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14508, #15749 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14279, #14280, #14509, #15325, #15750 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14519 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.8, Si<=0.4, Type<=0) [RHS<=1]` | #14282, #14283, #14285, #14510 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14289 `Ca <- (ID<=9, K<=1.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15252 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=1]` | #14290, #14315 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14570 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14291, #15328, #15725 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14294 `Ca <- (ID<=7, K<=1.1, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14295 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.2, Si<=1, Type<=0) [RHS<=1]` | #14299, #14511, #14516, #15163, #15330 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14308 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=0.3, Si<=0.5, Type<=0) [RHS<=1]` | #14312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14314 `Ca <- (Al<=0.7, ID<=12, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #14503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14334 `Ca <- (Al<=0, Ba<=1, K<=0.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14358, #14895, #14919, #14985, #15372, #15475, #15635 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14335 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14338, #14465, #14802, #14824, #14957, #14978, #15406 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15160 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #14336, #14341, #14359, #14746, #14748, #14765, #14767, #14773, #14797, #14827, #14833, #14846, #14863, #14872, #15161, #15466, #15533, #15589, #15592, #15709, #15831, #15859, #15876, #15893, #15901 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14735, #14889, #14890, #14893, #14894 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14343, #14344, #14363, #14852, #14857, #15051, #15471, #15472, #15473, #15694, #15695 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15148 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #14345, #14361, #14766, #14774, #14775, #14776, #14777, #14786, #14791, #14839, #15033, #15060, #15061, #15062, #15354, #15487, #15488, #15527, #15821, #15866 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14346 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14356, #15379, #15800 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900, #15385, #15469 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14351 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14443, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14353 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15895 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Si<=0.1, Type<=1) [RHS<=1]` | #14360, #14772, #15117 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14374 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14377, #14407, #15431, #15432 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14379 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14558, #15230 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14412, #14737, #14745, #14828, #15862 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414, #14939, #14959 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14924, #14958 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14925 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14417, #14418, #14441, #14912, #14931, #14970 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14932 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #14419 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14422 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.5, Na<=0.7, Si<=0.8, Type<=1) [RHS<=1]` | #14435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14949 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #14424, #14968 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14945 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #14425 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14427 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14429 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14436 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=1) [RHS<=1]` | #14440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15622 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.5, Si<=1.2, Type<=4) [RHS<=1]` | #14437 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15378 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=1]` | #14438, #15705 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15380 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2, Si<=1.1) [RHS<=1]` | #14439 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14763 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14442, #14758, #14760, #14906, #14907, #15038, #15040 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14848 `Ca <- (Al<=0.2, K<=0.8, Mg<=0.7, Na<=1.2, Si<=0.2) [RHS<=1]` | #14444, #14847, #14991, #15032, #15114, #15123, #15125 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14445, #14446, #14855, #14982, #15066, #15390 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14988, #14990, #15478, #15645 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14856, #14878 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15011, #15086, #15648 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #14999, #15024 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15590 `Ca <- (K<=0, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=1]` | #14459, #15320 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14460 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=1]` | #14974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14462 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0, Si<=0.6) [RHS<=1]` | #14734, #14916, #14943, #15704 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14464 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=1]` | #15412, #15808 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15599 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15348, #15438 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14535 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #15335, #15433, #15435, #15436, #15564, #15565, #15577 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14540 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #14725, #14726, #15757, #15915 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14716, #14717, #14719, #14720, #15509, #15510, #15511, #15753, #15907 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14546 `Ca <- (ID<=5, K<=1.2, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #14547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15756 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14548, #15909 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14550 `Ca <- (ID<=3, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #14694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15547 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14559 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14560 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Mg<=1.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14565 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.6, Na<=0.8, Si<=1.2) [RHS<=1]` | #14564, #14566, #14567, #14648 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #15721 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14573 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15732 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14617 `Ca <- (Al<=1.2, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #14574, #14575, #15718, #15726, #15730 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15186 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14579, #15678 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14629 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #14581, #15680, #15684 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14582 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15200 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #14588 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15204 `Ca <- (ID<=9, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #14593 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #14601, #15685 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14615 `Ca <- (Al<=1.2, ID<=10, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.5) [RHS<=1]` | #15714, #15741 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14619, #14621, #15218, #15689, #15692 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14620 `Ca <- (Al<=1.2, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #15719, #15720 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14627 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14639, #14641, #15674, #15693 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14628, #14635 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15226 `Ca <- (ID<=10, K<=0.4, Mg<=0.4, Na<=0.2, Si<=0.4) [RHS<=1]` | #14640 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14657 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14691 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #15201, #15609, #15686 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14713 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14715, #15508 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14714 `Ca <- (Al<=0.1, ID<=12, K<=1.2, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #15507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14718 `Ca <- (Al<=1, ID<=12, K<=0.5, Mg<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #15908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793, #15409 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14729 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #15421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15825 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14730, #15865 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14733 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14971 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750, #14753, #14986, #15162, #15490, #15861 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #15790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14739 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #14743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14740 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14781 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14741, #15031, #15065 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14742 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.6, Na<=0, Si<=0.6) [RHS<=1]` | #15801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14790 `Ca <- (Al<=0.4, K<=1, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #14752, #14770, #14771, #14832, #15075, #15118, #15119 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14780 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14783, #14920, #15064, #15067 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14756 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14755, #14823, #14928, #15039, #15411 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14813, #14844, #14904, #15408 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14762, #14795, #14830 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14761 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14764, #14834, #14908, #14914, #14927 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15063, #15386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15826 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #14788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14796 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14946 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14798 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #14815, #15891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14902, #14903 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14801 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14806, #15405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15642 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14809 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #15894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #15404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14811, #14987 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14816 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14817 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15115, #15654, #15657 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14835 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #14942 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14840 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15418, #15655 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14851 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #14866, #15397, #15639 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14867 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.5, Type<=3) [RHS<=1]` | #14884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14868 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #14885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #14901, #15464, #15491 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15881 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #14897, #14935, #15474, #15476, #15477, #15882 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14898 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #14921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14929 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #14905, #14911, #14973 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14934, #14936, #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14910 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=1]` | #15481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14913, #15468, #15470, #15489, #15636 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #14915 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=1]` | #14977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14918, #15482 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14933 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=1.2, Na<=0.2, Si<=0.8) [RHS<=1]` | #14955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14944 `Ca <- (Al<=0.5, Ba<=0, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=1]` | #14951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #15484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15806 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14952 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14953 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #14954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15807 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14964 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14965 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=1]` | #14975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15376 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.8) [RHS<=1]` | #14967, #15486 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15367 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14979, #14980, #15382, #15419, #15653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15483 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15361 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #14989, #15811 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14995 `Ca <- (K<=0, Mg<=1.1, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14998, #15006, #15122, #15579 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15005 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14996, #15102, #15106 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14997 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15110, #15120 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15000, #15001, #15583 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15121 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15003 `Ca <- (K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15013, #15023 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15128 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15020, #15099, #15103 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15100, #15101, #15105 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15027, #15904 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15034 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15076, #15081, #15641 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15113 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.1, Na<=1.2, Si<=0.7, Type<=0) [RHS<=1]` | #15036, #15052, #15647 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15037 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15058, #15082, #15634, #15646 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15041, #15585, #15623 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #15042, #15044, #15045, #15046, #15624, #15626, #15627, #15879 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15043 `Ca <- (Al<=0, K<=1.2, Mg<=0.9, Na<=0.8, Si<=1.2, Type<=0) [RHS<=1]` | #15625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15530 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #15047, #15628, #15878 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15540 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15048, #15536, #15629, #15883, #15884, #15889 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15870 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #15049, #15073, #15534, #15587, #15877, #15880 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15134 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #15050, #15529, #15586, #15869 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15055 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #15056, #15631 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15057 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.9, Na<=0.7, Si<=0.2, Type<=0) [RHS<=1]` | #15059, #15087, #15633, #15649 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15069 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15094, #15621 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15077 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15091 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15899 `Ca <- (Al<=0.5, K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15112 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15402 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #15116, #15644 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #15124, #15389, #15528, #15541, #15867 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15132 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #15144, #15383, #15417, #15835, #15838 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #15896, #15900, #15905 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15177 `Ca <- (ID<=9, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #15197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15179 `Ca <- (ID<=7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15203, #15688, #15691 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15185 `Ca <- (ID<=10, K<=1.2, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #15255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15202 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #15215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15224 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #15266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15225 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #15263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #15253, #15428, #15562, #15576 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15269 `Ca <- (Ba<=1, ID<=6, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15312 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #15277 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15306 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #15307, #15308, #15316, #15667, #15852, #15855 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #15347, #15558 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15365 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #15815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #15384, #15618 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15371 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.1, Si<=1.2) [RHS<=1]` | #15392, #15415, #15620 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15381 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Na<=0.8, Si<=0.1) [RHS<=1]` | #15387, #15388, #15414 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #15399, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15425 `Ca <- (Al<=0, Ba<=0, ID<=12, Mg<=0.6, Na<=1.2) [RHS<=1]` | #15544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15479 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #15480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #15779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15611 `Ca <- (Al<=0.5, Ba<=1, ID<=12, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #15512, #15612 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #15787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15521 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #15788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15531 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15537 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.1, Si<=0.7, Type<=0) [RHS<=1]` | #15890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15538 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #15875, #15886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #15742, #15747, #15751 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15676 `Ca <- (Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=0.3, Si<=0.6) [RHS<=1]` | #15677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15723 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #15724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15728 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6) [RHS<=1]` | #15729, #15734 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15733 `Ca <- (Al<=0.5, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #15740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15797 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #15805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15798 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #15799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15873 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16148, #16162, #16426 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16414 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16152, #16355, #16364, #16432 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16227 `Ca <- (Al<=0.1, ID<=2, K<=0.4, Mg<=0.1, Si<=1) [RHS<=0]` | #16154 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16160 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #16349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16163, #16352, #16429 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16188 `Ca <- (Al<=0.3, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16191, #16360, #16383, #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 3 | #16498 `Ba <- (Ca<=12) [RHS<=3]` | #16496, #16499, #16500, #16501, #16502, #16504 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16507, #16545, #16619, #16670, #16779, #16815 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16844 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #16508, #16528 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16845 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #16509, #16547, #16638, #16774, #16826 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669, #16834 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16520, #16521, #16523, #16593, #16636, #16644, #16645, #16678, #16684, #16719, #16720, #16746, #16756, #16764, #16767, #16769, #16791, #16792, #16798, #16809, #16810, #16830 | condizione ridondante × 16; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #16517 `Ba <- (ID<=4, Na<=0.4) [RHS<=2]` | #16518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16598 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #16519, #16659, #16790, #16851 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16738 `Ba <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=2]` | #16522, #16571, #16573, #16717, #16747 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16525, #16612, #16643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16682, #16766, #16789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16529 `Ba <- (Al<=0, Na<=1.2, Type<=4) [RHS<=2]` | #16599, #16679, #16793, #16829 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16603 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16533 `Ba <- (Al<=0, Si<=1.2, Type<=1) [RHS<=2]` | #16657 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16646 `Ba <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=2]` | #16535, #16754, #16808 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16608, #16637, #16752, #16753, #16755, #16781, #16784, #16786, #16787, #16788, #16852 | condizione ridondante × 12 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16639, #16665, #16713 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16538, #16541, #16550, #16575, #16627, #16642, #16647, #16710, #16749, #16782, #16807, #16811 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16543, #16544, #16607, #16618, #16750, #16751, #16785 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16548 `Ba <- (Al<=0.5, K<=1.2, Na<=1, Si<=0.5, Type<=3) [RHS<=2]` | #16628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16620, #16721, #16724 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16655 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16664, #16680, #16707, #16709 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16623 `Ba <- (Al<=0.6, Ca<=2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16563 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16778 `Ba <- (Al<=0.2, Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16555, #16581, #16621, #16654, #16722, #16763, #16825, #16831 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16686 `Ba <- (Al<=0.3, K<=1.2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16559, #16584, #16610, #16629 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16561 `Ba <- (Al<=0.4, K<=0.8, Na<=1.2, Si<=1.2, Type<=3) [RHS<=2]` | #16560, #16583 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16772 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #16564, #16570, #16624, #16661, #16698, #16699 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16566, #16625, #16697 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16587, #16611, #16626, #16634, #16701 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16569 `Ba <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.2, Type<=5) [RHS<=2]` | #16631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16580 `Ba <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=2]` | #16572, #16716 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16765 `Ba <- (K<=0.1, Mg<=1.2, Type<=2) [RHS<=2]` | #16574, #16591, #16739, #16796 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16576, #16635 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16577, #16730 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708, #16817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16672 `Ba <- (Ca<=3, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16605, #16714, #16733, #16818 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16586 `Ba <- (Al<=0.2, Ca<=2, Na<=1, Si<=0.2) [RHS<=2]` | #16687, #16690 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16696 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #16589, #16693, #16695 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16651 `Ba <- (Al<=1, K<=0.7, Si<=1.2, Type<=1) [RHS<=2]` | #16594 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16597 `Ba <- (Ca<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16595, #16663, #16681, #16741, #16837 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16728 `Ba <- (K<=1.2, Si<=0.2, Type<=1) [RHS<=2]` | #16600 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16819 `Ba <- (K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16601, #16606, #16731, #16820 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16602, #16804, #16816 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16715 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16617 `Ba <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #16839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16770 `Ba <- (Al<=0.2, Ca<=2, K<=0.1) [RHS<=2]` | #16632, #16658, #16685, #16689, #16757, #16762 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16706 `Ba <- (K<=1.2, Na<=0.9, Si<=1.2, Type<=3) [RHS<=2]` | #16633, #16656, #16705, #16712 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16640 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.2, Si<=0.3) [RHS<=2]` | #16806, #16824 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16660 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #16702, #16776 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16768 `Ba <- (Al<=0.1, Ca<=4, K<=0.1) [RHS<=2]` | #16662, #16801 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16676, #16683, #16691, #16692, #16761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16797 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #16677, #16703, #16760 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16783 `Ba <- (Ca<=3, ID<=12, K<=0.1) [RHS<=2]` | #16745, #16758 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16794, #16795 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16840 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16847 `Ba <- (K<=0.1, Si<=1.2) [RHS<=2]` | #16849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16854 `Ba <- (Al<=0.7, ID<=12, Na<=0) [RHS<=1]` | #16893, #16946, #17335, #17424, #17456, #17574 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17577 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #16858, #17280, #17299, #17428, #17576 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045, #17051, #17108, #17493 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16860, #16883, #16899, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417, #17464 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916, #17077 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16862 `Ba <- (Al<=1.2, Ca<=1, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=1]` | #17399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #16863, #16955, #17052, #17229, #17232, #17234, #17240, #17454 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #16866, #16952, #16960, #17053, #17058, #17235, #17237, #17247, #17543, #17544, #17546 | condizione ridondante × 7; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16865, #16879, #16934, #16968, #17060, #17073, #17250, #17281, #17298, #17341, #17395, #17484 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #16868 `Ba <- (Al<=0.7, ID<=12, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #16867, #16869, #17479 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #16875, #17091, #17109, #17153, #17154, #17155, #17313, #17333, #17334, #17386, #17422, #17510, #17565 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17156, #17332, #17423, #17569 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17203 `Ba <- (Al<=0, ID<=12) [RHS<=1]` | #16877, #16894, #17023, #17147, #17206, #17207, #17290, #17294, #17309, #17319, #17322, #17353, #17413, #17440, #17441, #17442, #17460, #17494, #17496, #17508, #17517, #17564 | condizione ridondante × 22 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #16880, #17072, #17285 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16881 `Ba <- (Ca<=1, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16882, #17069, #17284, #17303, #17338, #17396, #17487, #17545 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16885, #16886, #16887, #16907, #16972, #17032, #17037, #17039, #17042, #17118, #17121, #17127, #17129, #17131, #17133, #17138, #17159, #17161, #17163, #17166, #17168, #17176, #17180, #17194, #17198, #17267, #17268, #17278, #17301, #17324, #17358, #17360, #17363, #17365, #17367, #17369, #17372, #17378, #17444, #17446, #17450, #17466, #17467, #17497, #17516 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17273 `Ba <- (Al<=0.2, ID<=12, K<=0.1, Type<=0) [RHS<=1]` | #16888, #17531 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16897 `Ba <- (Al<=1.2, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #17083, #17329, #17347, #17419 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17453 `Ba <- (K<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16898, #16948, #17014, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16900, #16987, #16994, #17275, #17389, #17536, #17537 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #16901, #17193, #17485 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16902 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16920 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #16903, #17271, #17471 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16905 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=1]` | #17205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #17004, #17183, #17462 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #16908, #17010, #17017, #17019, #17316 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #16909, #16914, #17209, #17357, #17490 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17079, #17082, #17084, #17085, #17090, #17098, #17114, #17218, #17331, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #17212 `Ba <- (Al<=0.3, K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16912, #17046, #17047, #17499, #17504, #17506, #17507 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16915 `Ba <- (Al<=0.8, Ca<=3, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #17589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17006, #17011, #17314, #17320 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #16922, #17269, #17311 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17469 `Ba <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=1]` | #16924, #16941, #16943, #17135, #17270, #17315, #17381, #17468 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17345 `Ba <- (Ca<=0, Mg<=1.2, Na<=0.6) [RHS<=1]` | #16927, #17029, #17034, #17038, #17041, #17043, #17120, #17122, #17128, #17130, #17132, #17137, #17139, #17160, #17162, #17164, #17167, #17173, #17178, #17181, #17196, #17266, #17300, #17302, #17359, #17362, #17364, #17366, #17368, #17371, #17375, #17379, #17420, #17421, #17445, #17449, #17452, #17457, #17458, #17459, #17465, #17472, #17560 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #16929, #17188, #17274, #17283, #17286, #17340, #17384, #17391, #17392, #17394, #17526, #17547, #17548 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #16930, #17055, #17538 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #16978, #16979, #16980, #16982, #16984, #16985, #16986, #17191, #17192, #17388, #17535, #17539, #17541 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16935, #17239 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988, #17532 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17586 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17080, #17087, #17100, #17101, #17102, #17581, #17587, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17003, #17008, #17481 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17317 `Ba <- (Al<=1.2, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #16944, #16973, #17018, #17213 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17578 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #16953, #16990, #17068, #17224, #17226, #17228, #17233, #17425 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16956 `Ba <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=1]` | #16967, #17059, #17230, #17455 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16957, #17245 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17243, #17337 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16962, #17246, #17339 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #16963 `Ba <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #17252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #16969, #17348, #17398 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17488 `Ba <- (ID<=9, K<=1.2, Na<=0.8, Si<=0.9) [RHS<=1]` | #16976, #17189, #17489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17065 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16981, #17305 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #16991, #17254 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17096 `Ba <- (Ca<=0, ID<=5, Si<=1.2) [RHS<=1]` | #16992, #17074, #17075, #17076, #17477 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16993 `Ba <- (Ca<=2, ID<=10, K<=0.4, Si<=1.2) [RHS<=1]` | #17542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17262 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #16995, #17351 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #16996, #16998, #17063, #17480 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #16997, #17249, #17525 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16999 `Ba <- (Al<=0.1, ID<=12, Si<=1.2, Type<=0) [RHS<=1]` | #17528, #17533, #17551 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17000, #17148, #17210, #17220, #17272, #17501 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17343 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17418 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17020 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #17022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17215 `Ba <- (Al<=0.4, K<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #17021, #17145, #17318 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17325 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #17024, #17025, #17027, #17028, #17030, #17031, #17033, #17035, #17040, #17116, #17117, #17119, #17123, #17124, #17125, #17126, #17134, #17165, #17169, #17170, #17171, #17174, #17175, #17177, #17179, #17182, #17195, #17199, #17201, #17327, #17361, #17370, #17373, #17374, #17376, #17377, #17380, #17439, #17447, #17448, #17451, #17470, #17474, #17520, #17561, #17562 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #17044 `Ba <- (Al<=0.6, Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #17140, #17185 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049, #17050, #17505 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #17054, #17150, #17152, #17306 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17061 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5, Si<=1.2) [RHS<=1]` | #17549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17264 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #17062, #17513 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17064 `Ba <- (Ca<=2, ID<=2, Na<=0.8, Si<=1.2) [RHS<=1]` | #17511, #17521 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17112 `Ba <- (Ca<=1, K<=0.4, Mg<=0.7, Si<=0.9) [RHS<=1]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #17149, #17219, #17527 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17393 `Ba <- (Al<=1.2, ID<=12, K<=1.2, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17186, #17390 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17429 `Ba <- (ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #17187, #17211, #17282, #17342, #17530 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17308 `Ba <- (Al<=0.4, K<=1.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #17197 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #17221, #17256, #17402, #17524 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17222 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #17231, #17253 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17255, #17522 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17242 `Ba <- (Al<=0.4, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #17248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17307 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #17553, #17554 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17409 `Ba <- (Al<=0.7, ID<=1, Si<=1.2) [RHS<=1]` | #17486 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17410 `Ba <- (ID<=8, K<=0.1, Mg<=1.2) [RHS<=1]` | #17475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17478 `Ba <- (Ca<=4, ID<=8, K<=0) [RHS<=1]` | #17534 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #17552 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17611, #17614, #17637, #17638, #17645, #17650, #17659, #17660, #17661, #17662, #17673, #17674, #17675, #17676, #17677, #17698, #17699, #17701, #17703, #17704, #17737, #17738, #17739, #17740, #17744, #17746, #17747, #17755, #17759, #17775, #17776, #17790, #17791, #17792, #17793, #17794, #17799, #17800, #17801, #17811, #17812, #17813, #17814, #17815, #17845, #17846, #17847, #17848, #17850, #17851, #17878, #17879, #17880, #17884, #17885, #17888 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17868 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17596, #17597, #17612, #17690, #17693, #17805 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17598, #17667, #17668, #17672, #17689, #17692, #17695, #17732, #17733, #17734, #17787, #17855, #17863, #17869 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17870 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #17599, #17665, #17666, #17670, #17694, #17730, #17731, #17735, #17786, #17856 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17619, #17632, #17644, #17760, #17761, #17834, #17841, #17858, #17874 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17652 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #17797 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17687, #17688, #17707, #17783, #17833, #17852, #17853, #17854 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17810 `Ba <- (Al<=0.3, ID<=2, K<=1.2, Si<=0.1) [RHS<=0]` | #17696, #17788, #17883 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17705 `Ba <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #17822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17711 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #17718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17750, #17866, #17873 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17871 `Ba <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17795, #17881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17898 `Fe <- (Ba<=12) [RHS<=1]` | #17892, #17894, #17896, #17897, #17900 | sbilanciata × 5 |
| RHS=Fe, soglia 1 | #17893 `Fe <- (Na<=1.2) [RHS<=1]` | #17895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18016 `Fe <- (Al<=0.2, ID<=12, K<=0.6) [RHS<=0]` | #17902, #17982, #18015, #18139, #18141 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #17906, #18028, #18165 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17908 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #18037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17999 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17996 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #18152 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17916 `Fe <- (ID<=3, Si<=0) [RHS<=0]` | #18076 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18140 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #17917, #18090, #18113 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17980, #18004 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18131 `Fe <- (Ca<=2, Si<=0.1, Type<=1) [RHS<=0]` | #17919, #17930, #17942, #17947 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #18132 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #17920, #17929 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17925 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #17921, #18005, #18019, #18020, #18021 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17922 `Fe <- (ID<=9, Mg<=1.2, Na<=1.2, Type<=0) [RHS<=0]` | #18127, #18172 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17927 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #17940, #17945, #18043 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17941 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #17928, #17946 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17986 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18067 `Fe <- (K<=0, Mg<=1.2, Na<=1.2) [RHS<=0]` | #17936, #18135 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17943, #17974, #18041, #18054, #18104 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17948, #17988, #18059, #18069, #18138 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17949 `Fe <- (Al<=0.4, ID<=9, Mg<=1.2, Na<=1.2) [RHS<=0]` | #17968, #18025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17950, #17958, #17969, #18047, #18084, #18093, #18095 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #18057 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17952 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #18017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17953, #18018 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17954 `Fe <- (Ca<=2, K<=0.7, Si<=0.4, Type<=1) [RHS<=0]` | #17962, #17978, #18003, #18022, #18031, #18107, #18115, #18147 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18038 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #17955, #17977, #18006, #18105, #18111, #18155 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #18051 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #17956, #17957, #17971, #18049, #18086, #18124, #18143 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17972, #17973, #18046 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18036 `Fe <- (Na<=0, Si<=1.2, Type<=1) [RHS<=0]` | #17967 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17970 `Fe <- (Ca<=2, ID<=9, Na<=1.1, Si<=0.5) [RHS<=0]` | #18045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18075, #18083 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17976, #17987, #18130, #18133, #18134, #18148, #18149 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17989 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=1.2) [RHS<=0]` | #18013, #18097, #18108 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17992 `Fe <- (Al<=0.4, ID<=6, Mg<=1.2) [RHS<=0]` | #18101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18026, #18145 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #18014, #18112 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18011 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #18055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18023 `Fe <- (Al<=0.5, ID<=12, Na<=1.2, Si<=0.4) [RHS<=0]` | #18142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18024 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #18144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18063 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #18027, #18163 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18100 `Fe <- (Al<=0.2, Ca<=0, ID<=12) [RHS<=0]` | #18029 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18072 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18044, #18052, #18157 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #18136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18118, #18120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18089 `Fe <- (Al<=0, Mg<=1.2) [RHS<=0]` | #18159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18126 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #18103, #18122, #18123, #18128, #18173 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18119 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #18121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #18179 `Type <- (Ca<=12) [RHS<=6]` | #18177, #18178, #18180, #18181, #18182, #18183, #18184 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #18188 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #18186, #18195, #18197 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194, #18201 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #18196 `Type <- (Ca<=2, Na<=0, Si<=0.3) [RHS<=5]` | #18199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #18209 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #18203, #18205, #18208, #18212, #18214, #18215, #18217, #18219, #18221 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18213, #18216 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 3 | #18226 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #18222 | condizione ridondante × 1 |
| RHS=Type, soglia 3 | #18223 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #18225, #18227 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18231 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #18228, #18229, #18247, #18265, #18267, #18268, #18300, #18301 | condizione ridondante × 8 |
| RHS=Type, soglia 2 | #18299 `Type <- (Al<=0, Mg<=0.9, Si<=0) [RHS<=2]` | #18230, #18240, #18249, #18257, #18258, #18261, #18283, #18294 | condizione ridondante × 8 |
| RHS=Type, soglia 2 | #18256 `Type <- (Ca<=1, Mg<=0, Na<=0) [RHS<=2]` | #18232, #18233, #18234, #18236, #18237, #18239, #18241, #18243, #18246, #18252, #18259, #18260, #18266, #18270, #18271, #18272, #18273, #18274, #18275, #18278, #18279, #18281, #18282, #18284, #18292, #18295, #18302, #18304, #18305 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18262 `Type <- (Al<=0, K<=0.5, Mg<=0.5, Si<=0.1) [RHS<=2]` | #18235, #18264, #18280, #18288 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18244 `Type <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=2]` | #18238, #18251, #18290, #18291 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18297 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #18248, #18298 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #18254 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #18285 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18263 `Type <- (Al<=0, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=2]` | #18286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18348, #18350 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18308 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #18335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18309 `Type <- (Al<=1, ID<=3, Na<=1.2) [RHS<=1]` | #18346, #18409 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18329 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #18310, #18344, #18431, #18443, #18455 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18311 `Type <- (Al<=1.2, ID<=8, Na<=0.3) [RHS<=1]` | #18330, #18345, #18432, #18446 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18340 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #18313, #18328, #18343, #18383, #18404, #18421, #18425, #18430 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18314, #18324, #18327, #18332, #18352, #18357, #18434, #18454 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18347, #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18414, #18417, #18440, #18442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18441 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18320 `Type <- (Al<=0, ID<=7, Na<=1.2) [RHS<=1]` | #18372 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18459 `Type <- (K<=0, Mg<=0, Na<=0, Si<=0.3) [RHS<=1]` | #18323 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18358, #18370, #18435 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18371 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18375, #18378 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18449 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #18337, #18354, #18368, #18394, #18410, #18426, #18439 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18433 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #18339, #18361 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18364 `Type <- (Ca<=2, ID<=1) [RHS<=1]` | #18341, #18385, #18406, #18420 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18351, #18381, #18428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411, #18412 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18391, #18393, #18396 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18359 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18360, #18429, #18437, #18445 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18450 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #18366 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18373 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #18392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18377 `Type <- (Al<=0.1, ID<=12, K<=0, Na<=1.2) [RHS<=1]` | #18388, #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18395 `Type <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.6) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18402 `Type <- (Al<=0.4, ID<=12, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #18399, #18401, #18403 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18626 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #18460, #18496, #18579, #18610, #18629, #18634, #18638, #18648, #18656, #18694, #18704, #18712, #18723, #18738 | condizione ridondante × 7; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18633 `Type <- (ID<=2, K<=1.2, Na<=0.2) [RHS<=0]` | #18461, #18466, #18611, #18613, #18639, #18717, #18743 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18462 `Type <- (Al<=0, ID<=10, Na<=0) [RHS<=0]` | #18469, #18472, #18474, #18479, #18489, #18507, #18509, #18514, #18515, #18516, #18517, #18518, #18519, #18523, #18524, #18531, #18532, #18535, #18543, #18545, #18546, #18551, #18552, #18553, #18558, #18559, #18560, #18562, #18563, #18565, #18566, #18568, #18570, #18571, #18572, #18578, #18584, #18585, #18590, #18591, #18592, #18608, #18609, #18614, #18617, #18618, #18619, #18620, #18623, #18632, #18640, #18641, #18642, #18643, #18644, #18645, #18646, #18653, #18654, #18655, #18658, #18662, #18666, #18667, #18670, #18678, #18680, #18681, #18682, #18684, #18685, #18686, #18687, #18688, #18692, #18696, #18699, #18703, #18709, #18711, #18719, #18720, #18725, #18734, #18735, #18737, #18742 | condizione ridondante × 84; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18714 `Type <- (ID<=3, Na<=0.2, Si<=1) [RHS<=0]` | #18463, #18478, #18486, #18504, #18600, #18630, #18740 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18464, #18631, #18715, #18718, #18741 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #18706 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #18465, #18511, #18512, #18513, #18521, #18529, #18695, #18697, #18705, #18730 | condizione ridondante × 10 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18526 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #18468, #18607, #18622, #18691 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18484 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #18471 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18599 `Type <- (Al<=0.6, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18475, #18483, #18500, #18597 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18501, #18594 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18502 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.2) [RHS<=0]` | #18477, #18582 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18485 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #18491, #18625, #18693 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18729 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #18492, #18503, #18508, #18732 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18587 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #18493 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18494 `Type <- (ID<=7, K<=0, Mg<=0, Na<=1.2) [RHS<=0]` | #18495, #18510, #18530, #18538, #18539, #18540, #18541, #18542, #18544, #18547, #18548, #18549, #18550, #18561, #18577, #18604, #18605, #18606, #18615, #18616, #18665, #18677, #18679, #18683, #18721, #18722 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18497, #18498, #18499, #18534, #18536, #18555, #18564, #18569, #18580, #18581, #18621, #18635, #18647, #18657, #18660, #18701, #18710, #18726, #18727, #18728, #18731 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18525 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #18624, #18689, #18690 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18528 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #18533 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18724 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #18554, #18556, #18557 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18573 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #18663, #18713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18598 `Type <- (Al<=0.3, ID<=5, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18593, #18596 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #18595 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #18602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18628 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #18739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18716 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #18650, #18659 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 18176 | `Type <- (Mg<=1.2) [RHS<=6]` | 1617 |
| 18179 | `Type <- (Ca<=12) [RHS<=6]` | 2730 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 60.29%; il minimo è 60.29%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 11600 regole riduce il termine quadratico di circa **2.6 volte** ((18747/11600)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7996 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_2/soglia_12/rfd_potate_glass_64_2_soglia_12.csv`
