# Potatura semantica delle RFD — glass_86_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_86_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 8511 |
| RFD rimosse | 10236 |
| Riduzione | 54.6% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 8511 |
| Cluster con più di una RFD | 2496 |
| Cluster da una sola RFD | 6015 |
| RFD con donor set vuoto (non fuse) | 4745 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.85x |

## Lettura del risultato

La riduzione è 54.6% (10236 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2496 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 21 regole; rappresentante scelta: #12703 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12703 | `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | 5 | 616 | 1.6668 | 0.0000 | **rappresentante** |
| 12708 | `Ca <- (Ba<=0, Mg<=0.5, Na<=0.8, Si<=1, Type<=2) [RHS<=2]` | 5 | 612 | 1.7368 | 0.0422 | sbilanciata (somma distanze 1.7368 contro 1.6668) |
| 13402 | `Ca <- (Ba<=0, K<=1.1, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | 6 | 515 | 1.6410 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #13402 ha 6 attributi LHS contro 5 di #12703, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 24 regole; rappresentante scelta: #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 15150 | `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | 4 | 4 | 1.2000 | 0.0000 | **rappresentante** |
| 15160 | `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | 4 | 4 | 1.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 15362 | `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | 4 | 5 | 3.6000 | 0.2000 | sbilanciata (somma distanze 3.6000 contro 1.2000) |
| 15364 | `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | 4 | 5 | 3.6000 | 0.2000 | sbilanciata (somma distanze 3.6000 contro 1.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #15150 ha la somma di distanze minima (1.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #15362 (3.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43, #229 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #14 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #52 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #49 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #16 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #29, #51, #127, #170, #177, #201, #202, #207, #212 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #62 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #28, #61, #79, #106, #208 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #141, #206, #225, #260, #281, #282 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #234 `Na <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1.2]` | #33, #42, #46, #129, #277 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130, #235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #45, #94, #121, #133, #236, #242, #258 | condizione ridondante × 8 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #134 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #37, #64, #116, #246 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #38, #55, #117, #245 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #244 `Na <- (Al<=0.7, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.2]` | #41, #47, #56, #113, #122, #241, #278 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #97 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #48, #219 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #58 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #80 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #293 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #72 `Na <- (Al<=0.5, Ca<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #73, #88, #89, #102, #103 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #124, #253 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #230, #233, #237 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #276, #290 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #107, #109, #110, #119, #232, #240, #256 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #126, #200, #209, #210, #214 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #193, #269 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #165 `Na <- (Al<=0, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=1.2]` | #168, #273, #285, #286 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #169 `Na <- (Al<=0, Mg<=0.1, Si<=0.6, Type<=1) [RHS<=1.2]` | #270, #284, #288, #289 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #218 `Na <- (Al<=0.2, ID<=12, Mg<=0, Si<=0.4) [RHS<=1.2]` | #203 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #259, #280 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #294 `Na <- (ID<=12, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #297, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #373 `Na <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.1]` | #295, #299, #340, #344, #356, #381 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #296, #345 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #298, #300, #341, #374, #380, #383, #384 | condizione ridondante × 7 |
| RHS=Na, soglia 1.1 | #302 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #337, #394 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #305, #376, #377 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #316 `Na <- (ID<=12, K<=0.4, Si<=0) [RHS<=1.1]` | #321, #402 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #332 `Na <- (Ca<=1, ID<=12, Mg<=1.2, Si<=0) [RHS<=1.1]` | #362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #342 `Na <- (ID<=5, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #352 `Na <- (Ca<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #392, #406 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #379 `Na <- (Al<=0.3, ID<=11, K<=0.4, Si<=0.1) [RHS<=1.1]` | #354, #355, #399 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #368, #371, #403, #404, #405 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #456 `Na <- (Ca<=0, K<=0.2, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #409, #457 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #453 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #448 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #430 `Na <- (ID<=7, K<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #414, #417, #421, #435, #447 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #420, #424, #431, #437, #450, #451, #454 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1 | #425 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #439 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #438 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #492 `Na <- (Al<=0.1, Ca<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #459, #460, #461, #462, #507, #509, #511 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #474 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #494, #496, #497 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.9 | #498 `Na <- (Al<=0.1, ID<=11, K<=0.4, Si<=0.1) [RHS<=0.9]` | #478, #495 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 0.9 | #500 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #484 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #501 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #485 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #520 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=0.8]` | #521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #552 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #522 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #524 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #534, #549 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.7 | #586 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #569 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #622 `Na <- (Al<=0.1, ID<=4, K<=0, Si<=0.1) [RHS<=0.6]` | #605, #606 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #617 `Na <- (Al<=0.1, Ca<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #637 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #649 `Na <- (Al<=0.1, ID<=11, K<=1.2, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #706 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1.2]` | #759 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #726 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1) [RHS<=1.2]` | #712, #746, #756, #757, #801, #802 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #713 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.3, Na<=0.7) [RHS<=1.2]` | #714, #728, #730, #789, #790, #791, #794, #807 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #717 `Mg <- (Ca<=1, K<=0, Na<=0.3, Si<=0) [RHS<=1.2]` | #719, #720, #721, #722, #736, #737, #740, #743, #762, #763, #770, #771, #782, #806, #808 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #732 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #723, #749, #776, #784, #787 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #793 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #729 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.2]` | #731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #739 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #792 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #766, #767, #768, #769, #773, #778 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.2 | #774 `Mg <- (Al<=0.8, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=0) [RHS<=1.2]` | #777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #804 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #786 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #798 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.2, Na<=0.5, Si<=0.4) [RHS<=1.2]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #810 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.2, Si<=0.8, Type<=2) [RHS<=1.1]` | #815, #873, #874 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #824 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #811, #836, #839 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #813 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1.1]` | #814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #828 `Mg <- (Al<=0.3, Ca<=0, ID<=4, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #849, #850, #870, #896 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #867, #918 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #834 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, ID<=12, Na<=0.7, Si<=1.1) [RHS<=1.1]` | #835, #872, #895 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #892 `Mg <- (Al<=0.7, ID<=2, Si<=0.1) [RHS<=1.1]` | #840, #876 | sbilanciata × 2 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860, #906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1067 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #957, #998, #1014, #1095 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #922 `Mg <- (Al<=0.8, Ba<=0, Ca<=1, Na<=1, Si<=0, Type<=0) [RHS<=1]` | #923, #1072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #990 `Mg <- (Al<=0.5, Ca<=0, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #924, #925, #1062 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #963 `Mg <- (Al<=0, Na<=0.2, Si<=0.1, Type<=1) [RHS<=1]` | #929, #945, #1030 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #930 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #937, #955, #1054, #1056, #1108 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #954 `Mg <- (Al<=0.8, Ca<=0, ID<=12, Na<=0.6, Si<=0.6) [RHS<=1]` | #956, #958, #1041, #1068, #1069, #1120 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #967 `Mg <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.4, Si<=0.7) [RHS<=1]` | #1055, #1078 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #986, #991 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #994 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #996, #1066 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1064 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1000 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1013, #1015 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1116 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #1016, #1017, #1018, #1021, #1024, #1070, #1080, #1087 | condizione ridondante × 8 |
| RHS=Mg, soglia 1 | #1079 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=1]` | #1025 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1035 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1133 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #1126, #1169, #1233, #1241, #1244, #1381 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1182 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1141 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.9]` | #1142, #1143 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1159 `Mg <- (Al<=0.5, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2, Type<=0) [RHS<=0.9]` | #1144, #1228, #1229, #1230 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1350 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #1145, #1248, #1249, #1250 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1357 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1148, #1259, #1266, #1373 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1184, #1192, #1203, #1231, #1234 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1187 `Mg <- (Al<=0.5, Ca<=0, ID<=12, K<=0.1, Na<=0.5) [RHS<=0.9]` | #1170, #1171, #1172, #1173, #1225, #1226, #1227, #1291, #1292, #1293, #1294, #1295, #1299, #1327, #1328, #1329, #1435 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.9 | #1186 `Mg <- (Al<=0.2, Ca<=0, ID<=12, K<=0.3, Na<=0.6) [RHS<=0.9]` | #1175, #1264, #1265, #1297, #1330, #1349, #1374, #1430 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #1206 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1178 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1193 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1204 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1209 `Mg <- (Al<=0.2, ID<=12, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1311 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1216 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1398 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1217, #1319, #1423 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1339 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1219, #1220, #1316, #1317, #1324 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1223 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1236 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1237 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1270, #1271, #1309, #1314 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1413 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1590 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1444, #1518, #1566, #1596, #1653, #1654, #1655 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1595, #1630, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #1464 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #1466, #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1506 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1467, #1623 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1486 `Mg <- (Al<=0.5, Ca<=0, ID<=9, K<=0.1, Na<=0.5) [RHS<=0.8]` | #1468, #1469, #1471, #1472, #1473, #1475, #1476, #1477, #1478, #1481, #1497, #1523, #1524, #1525, #1526, #1528, #1529, #1563, #1564, #1578, #1579, #1580, #1582, #1585 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #1485 `Mg <- (Al<=0.1, Ca<=0, ID<=12, K<=0.3, Na<=1) [RHS<=0.8]` | #1480, #1527, #1559, #1583 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1493 `Mg <- (Al<=0.3, Ca<=1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #1516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1591 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #1511, #1512 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1599 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #1517, #1532, #1624, #1652 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1520 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #1542, #1635, #1658 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1576 `Mg <- (Ca<=0, ID<=7, Na<=0.6, Si<=0.2) [RHS<=0.8]` | #1556, #1581, #1584, #1586, #1588 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.8 | #1569 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #1626, #1639, #1642, #1643 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1597 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1600, #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1685 `Mg <- (Al<=0.5, Ca<=0, ID<=2, K<=0.1, Si<=0.8) [RHS<=0.7]` | #1666, #1688 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1755 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1668, #1779 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1703 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1748 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1793 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #1677, #1679, #1681, #1689, #1718, #1722, #1723, #1733, #1734, #1737, #1749, #1750, #1751, #1752, #1753, #1754 | condizione ridondante × 16 |
| RHS=Mg, soglia 0.7 | #1687 `Mg <- (Al<=0.1, Ca<=0, ID<=12, K<=0.1, Si<=0.8) [RHS<=0.7]` | #1678, #1682, #1692, #1693, #1694, #1695, #1735, #1739, #1764 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Mg, soglia 0.7 | #1710 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1769, #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1713 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #1775 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1717 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #1787 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1740 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1772 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #1790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1781 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1784 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1785, #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #1806 `Mg <- (Al<=0.8, Ca<=0, ID<=12, K<=0.3, Na<=0.6, Si<=0.5) [RHS<=0.6]` | #1831, #1834, #1835 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.6 | #1882 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #1807, #1814, #1815, #1819, #1823, #1824, #1825, #1827, #1838, #1846, #1857, #1869, #1870 | condizione ridondante × 13 |
| RHS=Mg, soglia 0.6 | #1887 `Mg <- (Ca<=0, ID<=7, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #1810, #1832 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1894 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #2044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2034 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #1895, #1936, #2015, #2023, #2026 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #1900 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #1903, #1905 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1967 `Mg <- (ID<=5, K<=0.1, Na<=0) [RHS<=0.5]` | #1904 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #2039 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.6) [RHS<=0.5]` | #1906, #1907, #1910, #1911, #1922, #1927, #1929, #1930, #1933, #1937, #1939, #1940, #1963, #1970, #1973, #1974, #1975, #1982, #1986, #2019, #2040, #2045 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1985 `Mg <- (Al<=0.8, Ca<=0, ID<=5, Na<=0.6, Si<=0.5) [RHS<=0.5]` | #1916, #1952, #1953, #1956, #1957, #1958, #1988, #2006, #2007, #2008, #2009, #2010 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2061 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #1923, #1954, #1969, #1996, #1999, #2001, #2002, #2004, #2011, #2012, #2013, #2028, #2033, #2038, #2046, #2047, #2067 | condizione ridondante × 17 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1934, #1946 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1944 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #1945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1948 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.7, Si<=0.5) [RHS<=0.5]` | #1951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2050 `Mg <- (ID<=5, Na<=0, Si<=0.1) [RHS<=0.5]` | #2041, #2043, #2052, #2054 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.4 | #2082 `Mg <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.3) [RHS<=0.4]` | #2070, #2072, #2083, #2122 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2105 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #2120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2164 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #2130, #2149, #2161, #2165, #2210 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.3 | #2148 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #2131, #2138, #2150, #2175, #2176, #2226, #2228 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2204 `Mg <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0.3]` | #2132, #2154, #2191 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2202, #2203, #2213, #2214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2196 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2158 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #2197 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2170 `Mg <- (Al<=0.1, Ca<=1, ID<=5, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2198, #2208 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2200 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2207 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #2217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2233, #2234 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #2267 `Mg <- (Al<=0.2, ID<=2, K<=0.3, Na<=0) [RHS<=0.2]` | #2235, #2242, #2249, #2259, #2268, #2287, #2288, #2300, #2304, #2310 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.2 | #2254 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #2248 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2264 `Mg <- (ID<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2297 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2291 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #2277, #2278, #2290, #2294, #2316 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #2302 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #2299, #2308 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.1 | #2320 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #2321, #2365, #2376, #2377, #2378, #2384, #2385, #2387, #2388, #2390 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #2381 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #2383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2517 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #2412 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2419 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #2453 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487, #2499, #2509 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2502 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2504 `Al <- (Ca<=3, ID<=4, Na<=0.3, Type<=1) [RHS<=1.2]` | #2422, #2470 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2464, #2469, #2503, #2514 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2427 `Al <- (Ba<=0, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2471, #2473, #2515 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444, #2445, #2457, #2459, #2489 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2434 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.2]` | #2440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2533 `Al <- (Na<=0.1, Si<=1.2, Type<=0) [RHS<=1.2]` | #2437, #2468, #2480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2462, #2490 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2448 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #2447, #2531 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2486, #2524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2474, #2484, #2532 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2485, #2518 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2527 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2512 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #2508, #2510 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2647 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2534, #2536, #2648 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546, #2733, #2735 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2702 `Al <- (Ba<=0, Ca<=0, Si<=0.6, Type<=0) [RHS<=1.1]` | #2537 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2538, #2544, #2604, #2684 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2717 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #2543 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2570 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2548, #2550, #2571 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2555 `Al <- (ID<=8, Si<=0.1) [RHS<=1.1]` | #2680 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2556 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2580, #2631, #2632, #2668, #2669, #2690, #2699 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2568, #2628, #2673, #2692, #2700, #2703, #2710 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2724 `Al <- (ID<=7, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2651 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #2561, #2726 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2671 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.6) [RHS<=1.1]` | #2562, #2579, #2588, #2607, #2653, #2655, #2657, #2670, #2719 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2627, #2663, #2666, #2694, #2696 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2565 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2616, #2630, #2645, #2708 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2650, #2709, #2727 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2646, #2683, #2728 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2634 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2659, #2661, #2737 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2576 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #2578, #2611, #2613 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2697 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2698 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #2582, #2621 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2589 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #2597, #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2596, #2720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2682, #2695 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2617, #2618, #2677, #2678, #2679 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2612 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2640, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2629 `Al <- (Ba<=0, ID<=12, K<=1.2, Mg<=0, Na<=0.3) [RHS<=1.1]` | #2706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2730 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2739 `Al <- (Ba<=1, ID<=6, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2840, #2853, #2958, #3000, #3009, #3010 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1 | #2740 `Al <- (Ba<=1, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2794, #2861, #2967, #2984, #3001 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2838 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2868, #2927, #2941, #3006 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2836, #2859, #2867, #2882, #2997 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2745, #2797, #2884, #2890 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2805, #2807, #2845, #2851, #2852, #2858, #2947, #2948, #2949 | condizione ridondante × 10 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2809, #2830, #2846, #2848, #2901, #2902, #2910, #2933 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2824 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #2750, #2751, #2771, #2826, #2863, #2872, #2929, #2930, #2983, #2999 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2752, #2803, #2810, #2849, #2850, #2903, #2956, #2957, #2978, #2981, #2998, #3017 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2800, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2756 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2936 `Al <- (ID<=8, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2757, #2969, #3022, #3026 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2758, #2760, #2883, #2885, #2937 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2982 `Al <- (Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #2768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2873, #2990 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2777 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2829 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #2779, #2911 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2799, #2857, #2865, #2866, #2922 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792, #2915 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2793 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2831, #2833, #2893, #2952, #2959, #2963, #2968, #2985 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2795, #2855, #2897, #2919, #2950, #2972 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2804 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2973, #2974 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2822 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #2844 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2961 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2962, #2965 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2954, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2917, #2970 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2986 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2894 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2896 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #2898, #2920 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #3007 `Al <- (Ba<=0, ID<=8, Na<=0.4, Si<=0.6) [RHS<=1]` | #2924 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2925, #2926, #2939, #2940 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2938, #3005 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3023 `Al <- (Ca<=2, ID<=4, Na<=0.3) [RHS<=1]` | #2945, #3004 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2971 `Al <- (Ca<=1, ID<=12, Si<=0.1, Type<=1) [RHS<=1]` | #2987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3002 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #3003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3188, #3253, #3396 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3029 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3194 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3242, #3340 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3033 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3446 `Al <- (ID<=12, Mg<=0.1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3034, #3448 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3181 `Al <- (Ca<=1, ID<=12, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3035, #3113, #3178, #3204, #3371 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3038, #3193, #3243, #3338 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3422 `Al <- (ID<=4, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3089, #3297 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3414, #3416 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3045, #3046, #3121, #3122, #3278, #3304, #3307, #3317 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3060, #3275 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3075, #3086, #3109, #3207, #3283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3069, #3080, #3106, #3110, #3281 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3161 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #3051, #3085, #3342, #3370 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3428 `Al <- (ID<=10, Na<=0, Si<=1.2) [RHS<=0.9]` | #3053, #3445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3312 `Al <- (Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3058, #3314 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3264 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #3061, #3315 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3250 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #3063, #3164 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3064 `Al <- (ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=0.9]` | #3166, #3172 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3120, #3123 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3403 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3066, #3171, #3175, #3270, #3272, #3379 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3248 `Al <- (ID<=8, K<=0.3, Si<=0) [RHS<=0.9]` | #3067, #3291, #3329, #3376, #3402, #3405 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3081 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #3082, #3090, #3107, #3221, #3439 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3119, #3156, #3209, #3341, #3368, #3391 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3261 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3092, #3094, #3273, #3303 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3093 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3219, #3324 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3098 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3135, #3136, #3137, #3138, #3229, #3382, #3386 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #3105 `Al <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0, Si<=0.5) [RHS<=0.9]` | #3220 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3277 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #3112 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3421 `Al <- (ID<=2, Na<=0.2, Si<=1.2) [RHS<=0.9]` | #3126, #3344, #3347, #3408 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202, #3203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3131 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3358, #3360, #3418 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3134 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3139, #3140, #3288, #3319, #3387 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3144, #3292 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213, #3357 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3151, #3282 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3159 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #3365 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3168 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3165, #3167 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3170, #3290, #3295 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3173, #3239, #3332 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3267, #3268 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3263 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3179, #3183, #3185, #3191, #3265, #3337, #3339 | sbilanciata × 7 |
| RHS=Al, soglia 0.9 | #3184 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3189 `Al <- (Ba<=0, ID<=9, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3336 `Al <- (Ba<=0, ID<=10, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3190, #3333 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3192 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.9]` | #3335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3198 `Al <- (Ba<=0, ID<=8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3372, #3374 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3212 `Al <- (Ca<=1, ID<=10, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3216 `Al <- (Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #3279, #3350, #3351 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3226 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #3240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3328 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3231, #3327, #3420 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3233 `Al <- (ID<=9, Mg<=0.2, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3366 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3308, #3447 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3276 `Al <- (Ca<=1, ID<=8, Mg<=0.3, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3299 `Al <- (Ca<=1, ID<=12, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3309 `Al <- (K<=0.4, Si<=0, Type<=0) [RHS<=0.9]` | #3406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3430, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3345 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3356 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3359, #3426 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3378 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3450, #3451, #3453, #3535, #3558, #3572, #3576, #3587, #3588, #3589, #3602, #3719 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #3694 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #3452, #3506, #3507, #3565, #3600, #3645 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3543, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3456 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #3545, #3546, #3689, #3692 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3655 `Al <- (ID<=9, K<=0.3, Na<=0.1, Si<=1) [RHS<=0.8]` | #3457, #3471 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3712, #3713 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3459 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #3584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3469 `Al <- (ID<=9, K<=0, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #3460, #3462, #3463, #3473, #3657, #3714 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3493, #3599, #3711, #3726 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3465 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3472, #3521, #3583 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3476, #3618, #3684 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3478, #3699, #3701, #3710, #3720, #3721 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3498, #3499, #3501, #3512, #3528, #3696, #3731 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3511, #3527 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3497, #3509, #3515, #3525, #3531, #3591, #3595 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3489, #3490, #3510, #3513, #3526, #3560, #3592, #3593 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3516, #3532, #3533, #3562, #3596 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3514, #3530, #3594 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3500 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3704, #3708, #3709 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3502, #3541, #3598, #3617, #3669, #3732, #3747 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3518 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #3517, #3520, #3566, #3569, #3642, #3746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3597 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3519, #3568, #3625, #3745 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3524 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #3700, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3538 `Al <- (ID<=1, K<=1.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3539 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3653, #3654, #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3563, #3621, #3627, #3658, #3664, #3734, #3748 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3656 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #3564 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3571 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #3604, #3717, #3718 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3605 `Al <- (Ba<=0, Ca<=2, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.8]` | #3729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3611, #3635, #3641, #3651, #3652, #3682 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3629, #3637, #3662, #3666, #3736, #3737 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3636 `Al <- (ID<=12, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #3754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3665 `Al <- (ID<=1, K<=1.2, Na<=1.2, Si<=0.1) [RHS<=0.8]` | #3735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3667 `Al <- (ID<=12, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3723 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3672, #3730 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3727 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #3707, #3728 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3755 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #3756, #3770, #3776, #3779, #4073 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3777, #3869, #3870, #3899, #4059, #4080 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4035 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3760, #3801, #3843, #3939, #3949, #3950, #3987, #3999 | condizione ridondante × 8 |
| RHS=Al, soglia 0.7 | #3761 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3838, #3956 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3960 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #3766, #3774 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #3814, #4077, #4099 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3772 `Al <- (ID<=12, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #4002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3785, #3806, #3855, #3901, #3929, #3946, #3947, #3951, #3986, #4007, #4011, #4014 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3786 `Al <- (Ca<=1, K<=0, Na<=0, Si<=0.1) [RHS<=0.7]` | #3849, #3981, #3982 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3792, #3805, #3860, #3862, #3865, #3922, #4058 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3918 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3793, #3809, #3821, #3857, #3866, #3892, #3919, #3969, #3972 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3861 `Al <- (Ba<=0, Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.7]` | #3795, #3807, #3808, #3820, #3859 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3798 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #3839, #3900, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3813, #3882 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3989, #4050 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3980, #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3878, #4046, #4049, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3833 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3827, #3995, #4040, #4044, #4048, #4088, #4091 | sbilanciata × 5; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3988 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #3832, #3941, #4034, #4037, #4038, #4053, #4085 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3837 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #3888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4031 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3883, #3938, #4039 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4042 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3844, #3884, #4041 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3852 `Al <- (Ba<=0, ID<=12, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #3853, #3872, #3873, #3928 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3894 `Al <- (ID<=8, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3856, #3903, #3904, #3925, #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3874 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #3959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3953 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3876, #3955, #4033 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3880, #3897 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4071 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #3881, #3895, #3907, #3908, #3964, #4075 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3905 `Al <- (Ba<=1, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3885, #3886, #3890, #3970, #3975 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3891 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #3971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4074 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #3893, #3923, #4078 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3916 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3921, #3924 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #3944, #3948, #4098 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3990 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #3952, #3994, #4003 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3957 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #3992, #4060 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3993 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3996 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #4057 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4089 `Al <- (Ba<=0, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3997, #4056 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4100, #4101, #4102, #4103, #4106, #4107, #4109, #4110, #4163, #4180, #4246, #4307, #4308, #4309, #4334, #4342, #4345, #4346, #4382, #4393, #4457 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #4112 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #4170, #4273, #4274, #4320, #4321, #4395, #4397, #4471 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #4115 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #4407, #4419, #4430, #4431, #4433, #4442 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4290 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4116, #4117, #4179, #4188, #4189, #4193, #4196, #4200, #4201, #4214, #4215, #4299, #4402 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4125 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #4130, #4157, #4194, #4399, #4469 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4127 `Al <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.2) [RHS<=0.6]` | #4129, #4133, #4159, #4317 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4138, #4139, #4198, #4199, #4202, #4213, #4244, #4289, #4291, #4306, #4381, #4405, #4406, #4429 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4158 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #4436 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4164 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=2) [RHS<=0.6]` | #4468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4167 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #4396, #4441, #4470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4169, #4427, #4446, #4447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4181, #4184, #4234, #4240, #4305, #4316, #4339, #4343 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #4187 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #4183, #4335, #4337, #4338 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4217 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4185, #4230, #4231, #4235, #4241, #4245, #4250, #4311, #4314, #4336, #4341, #4348, #4349, #4350, #4353, #4354, #4358, #4359, #4365, #4422, #4462 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4186, #4237, #4266, #4344, #4366, #4367, #4440 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4190 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=1.2, Si<=0.4) [RHS<=0.6]` | #4197, #4322, #4439 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4232, #4238, #4362, #4370 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4426 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4233, #4239, #4247, #4267, #4268, #4363, #4428 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4352, #4458, #4460 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4296 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4297, #4473 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4303 `Al <- (Ba<=0, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4437 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #4304, #4315 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4372 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4418, #4420 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4551 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #4485, #4488, #4493, #4494, #4561, #4562, #4575, #4577, #4580, #4588, #4597, #4616, #4644, #4645, #4648, #4649, #4653, #4656, #4658, #4667, #4668, #4675, #4676, #4678, #4689, #4690, #4714, #4716, #4720, #4768, #4769, #4777 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4510, #4511, #4553, #4665, #4680, #4684, #4731 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4636 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4515, #4578, #4581, #4639, #4659, #4681, #4764, #4765 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4708, #4730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4531 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4541 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #4703, #4752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4592 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #4607, #4611, #4612, #4615, #4617, #4625, #4672, #4673, #4688, #4744, #4767, #4771 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4742 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #4610, #4670, #4693, #4733 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.5 | #4613 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #4702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4741, #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4786 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4760 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=1, Si<=0.1) [RHS<=0.5]` | #4789 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4906, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4846 `Al <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.1) [RHS<=0.4]` | #4889, #4891, #4898, #4914, #4916, #4917, #4955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4945 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #4946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5123 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #5124, #5164, #5166, #5196, #5203, #5204, #5205, #5229, #5294, #5420 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5125 `Si <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.2, Type<=3) [RHS<=1.2]` | #5228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227, #5405, #5407 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5335 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #5129, #5381 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5130 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5303 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5131, #5340, #5470, #5518 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5201 `Si <- (Al<=1.1, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5134, #5304 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5135 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5197, #5301, #5305, #5360, #5391, #5397, #5526 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5395 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5138, #5142, #5146, #5156, #5169, #5181, #5334, #5374, #5376, #5383, #5429, #5458, #5491 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5401, #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5194 `Si <- (Ca<=4, ID<=1, K<=0, Mg<=0.4) [RHS<=1.2]` | #5147, #5149, #5150, #5159, #5341, #5358 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5359, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5287, #5446, #5448, #5463 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5152 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #5363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5361 `Si <- (Al<=0.2, ID<=12, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5154 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531, #5533 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5158 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #5165 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5209 `Si <- (Ca<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #5161, #5427, #5428, #5494, #5506 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5163, #5520 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5171, #5436, #5476, #5519 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5371 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.2]` | #5174, #5377 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5179 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #5378, #5456 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5180 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5431 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #5184 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5190 `Si <- (Ca<=3, ID<=2, K<=0, Mg<=0.4) [RHS<=1.2]` | #5308, #5367, #5517 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5193 `Si <- (Ca<=0, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5243 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5365 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5199 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5437 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511, #5516 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5393, #5400 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5211, #5212, #5266, #5270, #5386 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5313 `Si <- (Al<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=1.2]` | #5217, #5221, #5222, #5223, #5224 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5259 `Si <- (Al<=0.4, K<=0.3, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5318 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5236 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5392 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5237, #5449 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5398 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5239, #5438, #5440 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5468 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5247 `Si <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5337, #5469 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5302 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5248, #5296 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5540 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #5250, #5276, #5338, #5347, #5375, #5379, #5454, #5465, #5486, #5527 | condizione ridondante × 10 |
| RHS=Si, soglia 1.2 | #5264 `Si <- (Al<=1.1, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5257, #5265 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5258 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5412 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5262, #5268 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5267 `Si <- (Al<=0.5, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5415 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5355 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5271 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5534 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5489 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #5286, #5447, #5464 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5325, #5388, #5450, #5471 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307, #5349 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5317 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5462 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5524 `Si <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5385 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5336, #5411, #5499 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5339 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5344, #5416 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5345 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445, #5461 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5475 `Si <- (Al<=0.7, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1.2]` | #5408 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5544 `Si <- (Al<=0, ID<=3, Na<=1.2) [RHS<=1.1]` | #5563, #5621, #5622, #5623, #5628, #5730, #5738, #5739, #5806 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5634 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #5553, #5638, #5696, #5715, #5716, #5807 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725, #5761 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5639, #5847 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5640 `Si <- (Ca<=1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5562, #5706, #5846 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5565 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #5570 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5625 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5569, #5588, #5690 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5595, #5743 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5856 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #5573, #5576, #5583, #5585, #5586, #5613, #5632, #5633, #5647, #5662, #5666, #5694, #5697, #5700, #5701, #5702, #5751, #5752, #5783, #5784, #5792, #5809, #5822, #5825, #5827, #5834, #5835 | condizione ridondante × 27 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5658, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5601, #5737 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597, #5657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736, #5854 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5594, #5598, #5688, #5733, #5741, #5748, #5838 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5589 `Si <- (ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.1]` | #5683, #5828 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830, #5842 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5616 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #5619, #5652, #5653, #5687 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.1 | #5620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #5808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5626 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5629 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5817 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #5642, #5775, #5829 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5643 `Si <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=0, Type<=3) [RHS<=1.1]` | #5644, #5703 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5852 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5670, #5708, #5710, #5721, #5726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5758 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5711 `Si <- (K<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #5705, #5750 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5718 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719, #5762 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5745 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5777, #5796, #5797, #5826, #5836 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5799 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5815 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5857 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #5879, #5880, #5949, #5951, #6004, #6099, #6100, #6106, #6107, #6111, #6116, #6117, #6121, #6124, #6166, #6219 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6103, #6108, #6119, #6168, #6169, #6280 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5941 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #5859, #5866, #5937, #5988, #5989, #5990, #5995, #6013, #6038, #6079, #6134, #6153, #6188, #6194, #6195, #6196, #6223 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5860 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #6135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6282 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #5861, #5871, #5875, #5877, #5890, #5892, #5896, #5930, #5938, #5972, #5973, #5982, #5993, #5996, #5998, #6024, #6025, #6028, #6032, #6033, #6049, #6069, #6070, #6072, #6073, #6074, #6084, #6087, #6089, #6093, #6147, #6149, #6175, #6177, #6186, #6197, #6206, #6207, #6210, #6228, #6232, #6233, #6239, #6242, #6243, #6244, #6245, #6247, #6248, #6249, #6250, #6259, #6264 | condizione ridondante × 53 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5867 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #6014 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #5874, #5907, #5909, #6238, #6246 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5878, #5910, #5918, #5919, #5924, #6018, #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5882 `Si <- (ID<=7, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6006, #6184 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6097 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #5884, #6005, #6183 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6096 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #5885, #5886, #5888, #5920, #6008, #6182 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911, #6101 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #5952, #6112, #6113 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5898 `Si <- (Ca<=1, ID<=6, Mg<=0.8, Na<=0.2) [RHS<=1]` | #6017 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122, #6279 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5912, #6077, #6082, #6137 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5917 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6253 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5939 `Si <- (Al<=0, Ca<=2, K<=0.1, Na<=0.2, Type<=3) [RHS<=1]` | #6160 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5942 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #5974, #6059, #6061 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5943 `Si <- (Al<=0.2, Ca<=3, ID<=4, K<=0, Mg<=0) [RHS<=1]` | #5944, #5985, #6026, #6058, #6063, #6066 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #5950, #5955 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5947, #6080, #6090, #6092 | sbilanciata × 4 |
| RHS=Si, soglia 1 | #5953 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=1.1) [RHS<=1]` | #5954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6114 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #5956 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5983 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6217 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6007 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6056 `Si <- (Al<=0.1, ID<=12, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #6060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6057 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6064, #6189 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6098 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #6065 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6086 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6254 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6115 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #6185 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6130 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #6146 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6167 `Si <- (ID<=1, Mg<=1.2, Na<=0.1) [RHS<=1]` | #6218, #6222 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6236 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1]` | #6237, #6252 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6262 `Si <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #6278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6293 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #6292, #6363, #6370, #6472, #6476, #6477, #6479, #6480, #6508, #6520, #6523 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6294 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #6303, #6312, #6313, #6373, #6469, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6295 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #6310, #6316 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6560 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #6296, #6394, #6446, #6447, #6494, #6533, #6537, #6538 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311, #6385, #6452 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302, #6425, #6483, #6561 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #6306 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #6301, #6307, #6318, #6470 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6304 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6314, #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6305 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6319, #6481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6308 `Si <- (ID<=12, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6510 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #6315, #6329, #6330, #6377, #6390, #6393, #6395, #6427, #6431, #6482 | condizione ridondante × 10 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317, #6471, #6478 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6417, #6418, #6435 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6419 `Si <- (Al<=0.2, ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.9]` | #6355 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6362 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #6436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6413 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6364 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6368 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6398, #6399, #6521, #6524, #6528, #6529 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6369 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #6522 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6386 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #6420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6410 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6456 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6411, #6468, #6499, #6505 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6563 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #6426 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6449 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6440 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6489 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6450, #6454, #6555 | sbilanciata × 3 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6595 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6576 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6731 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6589, #6651, #6778 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6590 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6599, #6602, #6852 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6688 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6600 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6623, #6667, #6668, #6699, #6702, #6707, #6708, #6744, #6874, #6877 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #6639 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #6624, #6631, #6632, #6635, #6647, #6650, #6730, #6733, #6737, #6738, #6739, #6740, #6741, #6743, #6746, #6747, #6749, #6750 | condizione ridondante × 18 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6625, #6633, #6691, #6723, #6729, #6835 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6626, #6694, #6721 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6634 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #6628, #6630, #6770, #6796, #6839 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6629 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #6797 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6851 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6649 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6748 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.9) [RHS<=0.8]` | #6659, #6672, #6706 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6669 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6671 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #6703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6678 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6751, #6856 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6692 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #6727, #6798, #6836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6728 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6789 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6742 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6868, #6872 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6804 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6886 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #6887, #6892, #6915, #6967, #6971, #6972, #6973, #6974 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6888 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6890, #6895 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6926 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6928 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #6940, #6946, #6948, #6949 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.7 | #6936 `Si <- (Al<=0.3, ID<=12, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6970 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #6938 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #6979 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #6980, #6982, #6987, #6991, #7001, #7012, #7015, #7016, #7041, #7043 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #6981 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #6988, #6996 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7044 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #7045, #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #7061 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #7074, #7075, #7076, #7077, #7078, #7091, #7142, #7144, #7145, #7146 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7102, #7108, #7143 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7089 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #7100, #7112, #7118, #7120, #7125, #7129 | condizione ridondante × 6 |
| RHS=Si, soglia 0.5 | #7096 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.2, Na<=0.3) [RHS<=0.5]` | #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7110 `Si <- (Al<=0.2, ID<=12, K<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #7116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #7179 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #7166, #7189, #7190, #7191, #7192, #7193, #7194, #7195, #7196, #7197, #7198, #7199 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Si, soglia 0.3 | #7214 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #7215, #7225, #7226, #7227, #7228, #7234, #7235, #7236, #7237, #7238, #7239, #7240, #7241 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #7246 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #7248 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7303 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7304 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7251, #7270, #7276, #7279, #7282 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7259, #7260, #7264, #7275, #7290, #7294, #7297 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7262 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #7263, #7281, #7293, #7296 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7277 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7265 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7266 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #7280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7267 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=1.2]` | #7268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7269 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7299 `K <- (Al<=0.8, Ca<=3, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7273, #7286 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7288 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7367 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7306, #7352, #7381, #7382 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7431 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #7308, #7315, #7317, #7318, #7319, #7327, #7337, #7338, #7373 | condizione ridondante × 9 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7310 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #7329, #7427 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7417 `K <- (Ca<=1, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392, #7413 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7313, #7409 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7396 `K <- (Al<=0.8, Ba<=2, Ca<=1, Na<=0.1) [RHS<=1.1]` | #7314, #7395 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7414 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #7320 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7321, #7326, #7345, #7390, #7415 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7322, #7323, #7324, #7325, #7342, #7366, #7369, #7370, #7376, #7389 | condizione ridondante × 10 |
| RHS=K, soglia 1.1 | #7365 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1) [RHS<=1.1]` | #7328, #7377, #7385 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7330, #7420, #7423 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7368, #7421 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7333, #7335, #7344, #7379 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7336 `K <- (Al<=0.5, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7404, #7425, #7429 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7349 `K <- (Al<=0.4, Ca<=3, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7348, #7350, #7398, #7399, #7400 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7424 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #7354, #7419 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7363 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #7402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7372 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7378 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.6) [RHS<=1.1]` | #7391 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7380 `K <- (Ba<=0, Mg<=1.2, Si<=0.1) [RHS<=1.1]` | #7387, #7416 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7433 `K <- (Ba<=0, ID<=12, Mg<=0.7, Si<=1.2) [RHS<=1]` | #7434, #7498, #7500, #7548, #7565, #7568 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #7490 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=1]` | #7435, #7550, #7553, #7554, #7569 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7436 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Type<=0) [RHS<=1]` | #7463 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7437, #7440 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7466, #7556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7465, #7491 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7443, #7444, #7464, #7470, #7482, #7483, #7484, #7494, #7537, #7561, #7563, #7575 | condizione ridondante × 12 |
| RHS=K, soglia 1 | #7445 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #7453, #7504, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7454, #7520, #7529, #7530, #7532, #7546 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7448 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.2) [RHS<=1]` | #7473, #7501 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7450 `K <- (Al<=1.2, Ca<=2, Si<=0) [RHS<=1]` | #7590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7592 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7455 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #7531, #7534 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460, #7544 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7486, #7487, #7555, #7557 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7472 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.2) [RHS<=1]` | #7566, #7567 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7474 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=1.2) [RHS<=1]` | #7515, #7516 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7476 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #7499, #7514, #7517 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7521, #7541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7479 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.6) [RHS<=1]` | #7480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7526, #7573, #7574, #7595 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7488 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | #7489, #7551, #7552 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7576 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7503, #7518 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510, #7584 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7564 `K <- (Al<=0.3, Ca<=1, Si<=1.2, Type<=4) [RHS<=1]` | #7522, #7571, #7572 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7528, #7585, #7587 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7540 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=1]` | #7542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7558 `K <- (Ca<=0, Na<=1.2, Type<=2) [RHS<=1]` | #7559, #7581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #7582 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #7577 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7583 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #7578 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7579, #7580, #7588 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7596, #7630, #7634, #7635, #7643, #7645, #7646, #7648, #7652, #7653, #7668, #7672, #7680, #7696, #7726, #7742 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7617 `K <- (Al<=0.8, Ca<=1, Mg<=1.2, Si<=0.9, Type<=1) [RHS<=0.9]` | #7597, #7644 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7642 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #7598, #7639, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7720 `K <- (Al<=0.4, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.9]` | #7600, #7663, #7691, #7709 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7743 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #7602, #7608 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7607, #7610, #7612, #7614, #7615, #7624, #7628, #7636, #7637, #7638, #7654, #7655, #7686, #7687, #7688, #7713, #7714, #7715, #7717, #7736, #7737, #7739, #7744, #7755, #7756 | condizione ridondante × 24; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7609, #7740 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7619, #7620, #7625, #7626, #7627, #7676, #7690, #7747, #7750, #7751 | condizione ridondante × 11 |
| RHS=K, soglia 0.9 | #7712 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #7613, #7640, #7657, #7718, #7727, #7738, #7741 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7616 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7618 `K <- (Al<=0.5, Ca<=0, Si<=1.2) [RHS<=0.9]` | #7622, #7623, #7661, #7662, #7685, #7692, #7700, #7707, #7734, #7735, #7746 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.9 | #7632 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7641, #7721 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7729 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1) [RHS<=0.9]` | #7647, #7656, #7665, #7670, #7681, #7719, #7731 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7703, #7705 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7754 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7664 `K <- (Al<=0.5, Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7710 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7682, #7697, #7702 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7723 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #7669, #7711, #7732 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7673 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #7671, #7678, #7698, #7699, #7701 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7683 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.6) [RHS<=0.9]` | #7704 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7689 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #7748, #7752 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7722 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7724 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7725 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #7749, #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #8142 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #7760, #7761, #7762, #7787, #7800, #7829, #7888, #7893, #7935, #7957, #7958, #7969, #7996 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #8030 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #7763, #8099 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #8078 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7880 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=0.5, Type<=3) [RHS<=0.8]` | #7766, #7794, #7894, #8003 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7874 `K <- (Al<=1.1, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.8]` | #7767, #7869, #7870, #7890, #8004 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7786, #7974 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7830, #7889, #7931 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7879 `K <- (Ca<=1, ID<=7, Si<=1.2) [RHS<=0.8]` | #7772, #7840, #7912, #7918, #7985, #8045, #8065, #8091, #8157 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7773, #7779, #7781, #7987, #7989, #8044, #8115, #8116, #8118 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7774, #7780, #7837, #7865, #7904, #7913, #7914, #7919, #7920, #7986, #8046, #8051, #8063, #8092, #8093, #8097, #8098, #8119 | condizione ridondante × 18 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #7775, #7936 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8137 `K <- (Ba<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #7777, #8038 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7806 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #7778, #7876, #7877, #7927, #7940, #7941, #7942, #8019, #8042, #8054, #8057, #8058, #8064, #8076, #8107, #8108, #8112, #8117, #8127, #8130, #8132, #8154 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7785, #7792, #7955, #8083, #8100 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7788 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #8074 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7789, #7856, #7871, #8090 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7790 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=0.8]` | #7900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7795, #8080, #8109 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7793, #7858, #7956 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7934 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=0.8]` | #7798, #7881, #7960, #7966, #8000, #8072 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7828, #7967, #7975, #7978, #7994, #8001, #8017 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7802 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.8]` | #8037, #8150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7982 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7905 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7807, #8021, #8104, #8105, #8143, #8144 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7809, #7882, #7887, #7895, #7961, #8014 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7810 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.9, Type<=1) [RHS<=0.8]` | #8040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7811, #7988, #7990 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7915 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #7812, #7843, #8131 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7813 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=1.2) [RHS<=0.8]` | #7846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #8036 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8075 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #7820, #7821, #7835, #7995 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8139 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8136 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7825, #7827, #7992, #8024 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7826 `K <- (Ba<=0, Mg<=0.2, Na<=1.2, Si<=1, Type<=2) [RHS<=0.8]` | #7963, #7993, #8015, #8070 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8025 `K <- (Ca<=1, Mg<=0.2, Si<=1.2, Type<=0) [RHS<=0.8]` | #7831, #7832, #7833, #7875, #8138 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7878 `K <- (Ca<=1, ID<=12, Si<=0.5) [RHS<=0.8]` | #7838, #8062 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8158 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #7839, #7841, #7847, #7852, #7853, #8095, #8096 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7929 `K <- (Al<=0.5, Ca<=1, ID<=12, Na<=0.9) [RHS<=0.8]` | #7842, #8049 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8066 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #7850 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7965 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.9) [RHS<=0.8]` | #7854, #7885, #7964, #7968, #8002, #8067 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7860 `K <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=4) [RHS<=0.8]` | #8035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7937 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.2) [RHS<=0.8]` | #7861, #8060 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7928 `K <- (Al<=0.4, Ca<=1, ID<=12, Na<=1) [RHS<=0.8]` | #7862, #7939, #8043, #8133 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #8094 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7898 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7886, #8069 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7891 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #7970, #8005 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7892 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Type<=4) [RHS<=0.8]` | #7959, #8006 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7896 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #8010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7897, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8081 `K <- (Ca<=2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7901, #7909 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7910 `K <- (Ba<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7902, #7911 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7916 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #7945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7922, #8153 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7925 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=1.1) [RHS<=0.8]` | #8048 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #8126 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7981 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7984 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8124 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #7943, #8123 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8050 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=12, Na<=1) [RHS<=0.8]` | #7944, #8061 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #7946, #7953, #8077, #8102 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8085, #8103 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8122 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #7949, #8008 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8121 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=1) [RHS<=0.8]` | #7950, #8120 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7979 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.2) [RHS<=0.8]` | #8016 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7980 `K <- (Ba<=0, Ca<=8, Mg<=0.4, Na<=1.2, Si<=0.3) [RHS<=0.8]` | #7983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8007 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #8009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8011 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #8073 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #8106, #8145 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8026 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Si<=1.2, Type<=3) [RHS<=0.8]` | #8027, #8033 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8041 `K <- (Ba<=0, Na<=1.1, Si<=0) [RHS<=0.8]` | #8082, #8086, #8087 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8055 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #8128 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8059 `K <- (Al<=0.7, Ca<=1, ID<=3) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #8110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8147 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8146 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8159 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8234, #8556 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8161, #8165, #8235, #8574 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8162, #8166, #8236 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8555 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8440 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8167 `K <- (Al<=1, Ca<=1, Fe<=0, ID<=6, Si<=1.2) [RHS<=0.7]` | #8381, #8557 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8168, #8171, #8172, #8173, #8198, #8201, #8202, #8204, #8205, #8206, #8207, #8208, #8218, #8219, #8237, #8247, #8251, #8262, #8280, #8283, #8288, #8300, #8305, #8306, #8312, #8313, #8322, #8334, #8341, #8342, #8343, #8351, #8352, #8390, #8412, #8413, #8414, #8437, #8441, #8443, #8448, #8489, #8504, #8506, #8510, #8516, #8519, #8521, #8528, #8559, #8571, #8575, #8576, #8577, #8579, #8580, #8581, #8583, #8608, #8611, #8622, #8627, #8638, #8666, #8693, #8695, #8714, #8717, #8721, #8722, #8726, #8730, #8731, #8732, #8742, #8750, #8759, #8760, #8761 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.7 | #8169 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.2) [RHS<=0.7]` | #8558 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8346, #8452, #8469, #8476, #8659 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8176 `K <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8386 `K <- (Ca<=1, ID<=12, Si<=0.1) [RHS<=0.7]` | #8178, #8186, #8261, #8347, #8357, #8451, #8468, #8477, #8561, #8593, #8660 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8179 `K <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370, #8373, #8424 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8479, #8716 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8336, #8355, #8362, #8459, #8460, #8566, #8618, #8658, #8668, #8694, #8718, #8734 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8239, #8360, #8667, #8733 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8696 `K <- (Ca<=1, ID<=4, Si<=1.2, Type<=0) [RHS<=0.7]` | #8185, #8264, #8416, #8438, #8520, #8664, #8669, #8713, #8719, #8735 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8187, #8189, #8213, #8417, #8461, #8560 | sbilanciata × 6 |
| RHS=K, soglia 0.7 | #8508 `K <- (Al<=0.3, Ca<=1, ID<=12, Si<=0.4) [RHS<=0.7]` | #8188, #8624 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8191, #8238, #8356, #8415, #8467, #8661, #8663 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8282 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8645 `K <- (Al<=0.2, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8194, #8229, #8584, #8636 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8196, #8368, #8371, #8372, #8398, #8401, #8423, #8425, #8444, #8539, #8547, #8572, #8598, #8720, #8767, #8768 | condizione ridondante × 16 |
| RHS=K, soglia 0.7 | #8335 `K <- (Al<=0.5, Ca<=1, ID<=12, Na<=1.2, Si<=0.4) [RHS<=0.7]` | #8197, #8367 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8203, #8455, #8617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8209 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8210 `K <- (Al<=1, Ba<=0, ID<=8, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8290 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #8211, #8212, #8296 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8297 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8214 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8687 `K <- (Al<=0.6, Ba<=2, Ca<=1, Si<=0.1) [RHS<=0.7]` | #8216, #8634 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8600 `K <- (Al<=1, Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.7]` | #8217, #8257, #8281, #8597, #8604 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8592 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #8222 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8751 `K <- (Ba<=0, ID<=2, Na<=1.1, Si<=1.2) [RHS<=0.7]` | #8223, #8458, #8565 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8225 `K <- (Al<=0.9, Ba<=0, ID<=4, Na<=1.1, Si<=1.2) [RHS<=0.7]` | #8224, #8475 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228, #8233 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8240 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #8407, #8495 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8578 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #8241, #8701, #8704 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8242 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #8243, #8628, #8629, #8702, #8703, #8707 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8244 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #8630, #8708 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8245 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #8268, #8270, #8271, #8320, #8323, #8359, #8490, #8491, #8527, #8536, #8740, #8762 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8246 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #8321, #8404, #8428, #8483, #8512, #8635, #8642, #8653, #8677, #8692, #8712, #8764 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8450, #8639, #8709 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8522, #8748 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8256, #8449, #8553, #8749 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8258, #8523, #8526, #8607, #8697, #8698, #8746 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8253, #8640, #8710 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8509 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #8259, #8497, #8530, #8620, #8652, #8727 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8626 `K <- (Ba<=0, Ca<=4, ID<=1) [RHS<=0.7]` | #8260, #8408 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8263 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #8294, #8439 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8265 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8389, #8392, #8393, #8728 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8318, #8319, #8378, #8610, #8643, #8683, #8688 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311, #8689 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8544 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.7]` | #8272, #8543, #8573 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8273 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=2) [RHS<=0.7]` | #8524, #8541, #8552 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8651 `K <- (Al<=1.1, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8286, #8596, #8649 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8276 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8277, #8285, #8349, #8484, #8533, #8601, #8662, #8725, #8737, #8766 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8699, #8700 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8619 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #8279, #8631, #8705 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8292 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #8293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8295, #8338, #8340, #8514, #8517 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8298, #8309, #8350, #8442 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8301 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=1.2) [RHS<=0.7]` | #8385, #8472, #8655 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8302 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.7]` | #8550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8303, #8382 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8304 `K <- (Al<=1, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #8383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395, #8474, #8493, #8498 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8310 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #8396 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8644 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #8314, #8369, #8374, #8633, #8684, #8765 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8315 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8554 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8316, #8317, #8744 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8445 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8324, #8376, #8422, #8535, #8540, #8548, #8670 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8328, #8379, #8405, #8591 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8426 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8337 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8364, #8365, #8614 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8339 `K <- (Al<=0.1, Ca<=1, ID<=12, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8515, #8615 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8345 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8353 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8456, #8656 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8657 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8463, #8464, #8465, #8466, #8569 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8363, #8616, #8625 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8685 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #8375, #8446, #8545, #8595, #8646 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8387 `K <- (Ca<=1, ID<=1, Si<=1.2) [RHS<=0.7]` | #8621, #8758 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8648 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #8409, #8427, #8675 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8421 `K <- (Al<=0.8, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8411 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8431 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=1.2, Type<=0) [RHS<=0.7]` | #8564, #8612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8756 `K <- (Al<=0, Si<=0) [RHS<=0.7]` | #8432, #8487, #8529, #8715 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8447, #8587, #8590, #8647, #8679, #8686 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8462 `K <- (Ba<=0, ID<=7, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8585 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8755 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #8478 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8481, #8546, #8551 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8488 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8753 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8492 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8499 `K <- (Ba<=0, ID<=2, Si<=1.2, Type<=0) [RHS<=0.7]` | #8494 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8503 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=1.2) [RHS<=0.7]` | #8623 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8671, #8672 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8563 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.2, Na<=1.1) [RHS<=0.7]` | #8567, #8665 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8586 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8606 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #8637, #8650, #8676, #8691, #8711, #8724, #8745 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8673 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=3) [RHS<=0.7]` | #8769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8770, #8809, #8877, #8881, #9036, #9101, #9104, #9168 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9318, #9319, #9529 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9695 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8774 `K <- (Al<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #8905, #8991, #8996, #9345, #9512 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9026, #9692 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872, #9025 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8816, #8907, #8912, #8915, #8918, #8923, #8953, #8954, #8960, #8961, #8970, #8975, #8976, #8977, #8980, #8981, #9033, #9039, #9043, #9127, #9136, #9139, #9173, #9184, #9186, #9188, #9191, #9192, #9195, #9267, #9276, #9277, #9280, #9282, #9287, #9290, #9291, #9417, #9418, #9419, #9420, #9421, #9425, #9426, #9443, #9448, #9488, #9490, #9492, #9495, #9497, #9498, #9499, #9501, #9502, #9558, #9568, #9570, #9572, #9574, #9586, #9598, #9602, #9617, #9620, #9622, #9623, #9624, #9655, #9656, #9670, #9676, #9682 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=K, soglia 0.6 | #8925 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #8778, #8785, #8822, #8863, #8878, #8884, #8892, #8904, #8906, #8911, #8944, #8945, #8946, #8947, #8950, #8985, #9262, #9264, #9298, #9300, #9337, #9339, #9352, #9387, #9404, #9405, #9406, #9431, #9445, #9446, #9475, #9521, #9537, #9662, #9671, #9684, #9691, #9696 | condizione ridondante × 38 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8969, #9035, #9037, #9128, #9189, #9659 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9107, #9108, #9429, #9510, #9665 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9683 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8782 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #9297, #9351 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8784 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9661 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #8786, #8788, #9065, #9245 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8787, #8793, #9056, #9255, #9364, #9694 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8789 `K <- (Al<=0.2, ID<=8, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8790, #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8792 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8791, #9472 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8900, #9055, #9057, #9471 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8795 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8802, #8862, #8901, #9012, #9058 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #8796 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8797, #8823, #8875, #8937, #9027, #9029, #9031, #9095, #9115, #9227, #9236, #9240, #9244, #9293, #9346, #9447, #9479, #9585, #9699 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9259 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8798 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8818 `K <- (Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #8799 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9096 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8902, #9063 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9544 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9, Type<=0) [RHS<=0.6]` | #8804, #8928, #8955, #9122, #9481, #9485, #9525, #9527, #9546 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8973 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #8805, #8927, #8933, #9117, #9118, #9438, #9482, #9483, #9484, #9524, #9545 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9392 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #8806, #8841, #8843, #8844, #8848, #8851, #8852, #8855, #8868, #8869, #8870, #8909, #8910, #8936, #8941, #8942, #8943, #8972, #8993, #9021, #9022, #9077, #9083, #9116, #9288, #9289, #9294, #9295, #9363, #9396, #9402, #9409, #9565, #9575, #9576, #9584, #9587, #9591, #9603, #9604, #9613, #9701, #9702, #9704, #9706 | condizione ridondante × 45 |
| RHS=K, soglia 0.6 | #8807 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.2) [RHS<=0.6]` | #8873, #8874, #9032, #9100, #9344, #9407, #9588, #9589, #9668 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8810 `K <- (Al<=0, Ba<=0, Mg<=1.2, Na<=0.5) [RHS<=0.6]` | #8837, #9543 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9395 `K <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8811, #8882, #8885, #9099, #9511, #9535, #9536, #9657 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313, #9594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8813, #8886, #9273 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #8814, #8820, #8824, #8938, #9390, #9457, #9559 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8815, #8835, #9076, #9213, #9519, #9522, #9542, #9581, #9621 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8940, #8994, #9577, #9605 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8821, #9088, #9360, #9516 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9358 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #8825, #8860, #9155, #9204, #9206, #9356, #9401 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9163, #9226 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9612 `K <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0.2) [RHS<=0.6]` | #8827, #9001, #9154 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9372 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #8828, #8857, #9009, #9152, #9203, #9285, #9355, #9371, #9374, #9383, #9398, #9560, #9629 | sbilanciata × 9; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9357 `K <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #8829, #8992, #9153, #9162, #9205 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9628 `K <- (Al<=0.7, Ca<=1, ID<=6, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #8830, #8832, #9156, #9158, #9160, #9378, #9379 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #8831, #9157, #9229, #9562 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9075 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8833, #9050, #9159, #9209, #9210, #9359, #9370, #9381, #9465, #9467, #9514, #9520, #9579, #9625 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9580 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #8834, #9202 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8836, #8995, #9000, #9002 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9120 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9593 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8840, #9124, #9125, #9310, #9393, #9411, #9442 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8842 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #8883, #9707 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9007 `K <- (Ba<=0, Ca<=4, ID<=1, Na<=0.8) [RHS<=0.6]` | #8845, #8898, #9456 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9004 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #8846, #8847, #8849, #9084, #9207, #9208, #9222, #9389, #9454, #9455, #9458, #9474 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #8856, #9003, #9080, #9091 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #9006, #9085, #9089, #9254, #9459, #9693 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9263 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8854, #9251, #9700 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9399 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #8858, #9010, #9286 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8859 `K <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Na<=1.1, Si<=1.2) [RHS<=0.6]` | #9011, #9400 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9053 `K <- (Al<=0.5, Ca<=1, ID<=5, Na<=1.2, Si<=0.4) [RHS<=0.6]` | #8861 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8908 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #8864, #8865 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8958 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8932, #9435, #9556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9432 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #8871 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #8880, #9069, #9103 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9507 `K <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=0.6]` | #8887, #9269 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8889 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #8890, #9687 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8891, #9200 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #8894, #9690 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9243, #9257 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8897 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #9375 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8913 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #9268, #9348, #9547, #9639 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8916 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #9270, #9316, #9394 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #9196, #9197, #9347, #9349, #9350, #9638 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9038, #9177, #9503 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8920 `K <- (Ca<=2, Mg<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #9334, #9669 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8921 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9281, #9333 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9555 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9557 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9299 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.4) [RHS<=0.6]` | #8926, #9444, #9630 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9303 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.9) [RHS<=0.6]` | #8930, #9018, #9441, #9634 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8957 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8931, #9434, #9523 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9016 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #8934, #9304 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8935 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.9, Type<=1) [RHS<=0.6]` | #8967, #9019, #9311, #9312, #9450, #9548 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8939 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #9161, #9563, #9566, #9578 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #8974, #9114, #9403, #9408, #9606, #9611 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959, #9414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9176, #9179, #9265, #9551, #9554 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8963, #8968, #8983, #9072, #9552 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8964, #9182, #9489, #9491, #9526, #9567, #9569, #9571, #9573, #9615, #9619 | condizione ridondante × 11 |
| RHS=K, soglia 0.6 | #8965 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #9150, #9534 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9170 `K <- (Al<=0.8, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #8971, #9145, #9146, #9550 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9175, #9415, #9422 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9292 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #8979, #9024, #9343, #9427, #9451, #9496, #9596 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9112 `K <- (Ca<=2, ID<=12, Si<=0) [RHS<=0.6]` | #8986, #9005, #9028, #9030, #9081, #9087, #9098, #9167, #9181, #9187, #9230, #9231, #9234, #9239, #9241, #9249, #9342, #9354, #9413, #9462, #9504, #9595 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9217, #9219, #9220, #9221 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9201 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9013, #9014, #9015, #9508 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9132 `K <- (Al<=0.1, Na<=0.1, Si<=0.6, Type<=3) [RHS<=0.6]` | #9042, #9675 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9047 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9493, #9494 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9211, #9361, #9382, #9386, #9468, #9515, #9626 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #9215 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #9052, #9097, #9362, #9376, #9377, #9469 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9060 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9686 `K <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9061, #9247 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9068 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #9640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9666 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9074, #9650 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9086, #9224, #9517 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9685 `K <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9092, #9093, #9698 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9113 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #9094, #9225, #9235, #9518 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9106, #9140, #9322, #9528 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9119, #9437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9123, #9309, #9440, #9592 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9131 `K <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=4) [RHS<=0.6]` | #9538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9674 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9133, #9335, #9652 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9178 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #9141, #9323 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9172 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #9142, #9320, #9324 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9143, #9169, #9530, #9549, #9553 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9144 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.5, Si<=0.1, Type<=5) [RHS<=0.6]` | #9531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9436 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Si<=0.1, Type<=3) [RHS<=0.6]` | #9147 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9148, #9149, #9330, #9532, #9533, #9648 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9452 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #9151, #9190, #9238, #9242, #9412, #9433, #9460, #9461, #9463, #9464, #9476, #9480, #9486, #9541, #9564 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9637 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9212, #9627 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9368, #9470 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9583 `K <- (Ca<=1, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #9218, #9369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9223 `K <- (Ba<=1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9228 `K <- (Al<=0.5, Ca<=1, ID<=3, Si<=1.2) [RHS<=0.6]` | #9614 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9232 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #9689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9353 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #9258, #9260, #9341, #9653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9597 `K <- (Ca<=2, Si<=0, Type<=1) [RHS<=0.6]` | #9271, #9599, #9610, #9618, #9631, #9663, #9672, #9677 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9284 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9600 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #9296, #9373, #9380, #9384, #9466 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9636 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #9301, #9306, #9632 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9302 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.1) [RHS<=0.6]` | #9307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9326 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9329, #9644, #9645, #9647 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9391 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #9473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9423 `K <- (Al<=0.8, Ba<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #9428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9539 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9430 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9478 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #9601, #9607 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9673 `K <- (Al<=0.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9709, #9768, #9927, #9953, #9954 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9712 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #9710, #9770, #9803, #9820, #9944, #9963 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9728 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #9713, #9714, #9715, #9716, #9720, #9726, #9727, #9729, #9732, #9740, #9747, #9760, #9767, #9771, #9776, #9784, #9785, #9787, #9795, #9805, #9812, #9816, #9823, #9826, #9836, #9846, #9852, #9860, #9865, #9867, #9873, #9884, #9898, #9926, #9929, #9932, #9933, #9934, #9937, #9952, #9957, #9958, #9961, #9965, #9966, #9967, #9968 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9964 `K <- (Al<=0.1, ID<=8, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #9717, #9815, #9838, #9842, #9909 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9719, #9755, #9834, #9902, #9912, #9943, #9960 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9962 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9721, #9745, #9754, #9840, #9900, #9905, #9913 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9925, #9928, #9936, #9955 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9793 `K <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0.5]` | #9724, #9802, #9810, #9814, #9818, #9825, #9835, #9839, #9851, #9859, #9869, #9880, #9906, #9945, #9946, #9947, #9948, #9949, #9950, #9951, #9973, #9974, #9975 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9762 `K <- (Ca<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9725, #9734, #9735, #9736, #9739, #9741, #9748, #9752, #9753, #9764, #9765, #9775, #9780, #9781, #9783, #9797, #9798, #9799, #9809, #9819, #9821, #9822, #9829, #9830, #9831, #9841, #9853, #9854, #9857, #9861, #9870, #9871, #9876, #9877, #9881, #9882, #9883, #9890, #9891, #9892, #9893, #9897, #9901, #9910, #9911, #9914, #9970, #9971 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9730 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #9737, #9743, #9759, #9766, #9782, #9790, #9791, #9794, #9796, #9827, #9828, #9862, #9866, #9872, #9874, #9885, #9886, #9887, #9895, #9903, #9904, #9907, #9915, #9921, #9923, #9942 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9731 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #9779, #9792, #9868, #9888, #9896, #9918, #9919, #9922, #9939, #9940 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9733 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9758, #9811, #9832, #9848, #9849 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9744, #9807, #9899 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9761 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #9742, #9774, #9786, #9788, #9806, #9813, #9817, #9824, #9833, #9837, #9847, #9855, #9864, #9875, #9894, #9908 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9878 `K <- (Al<=0.1, Ba<=0, ID<=1) [RHS<=0.5]` | #9749, #9750, #9773, #9804 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #9801 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9751, #9757, #9808 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9763 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #9756, #9777, #9789, #9879 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9769 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #9772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9800 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0) [RHS<=0.5]` | #9889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9858 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9843, #9924, #9931, #9935, #9959 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9972 `K <- (Ca<=0, ID<=4, Na<=0.3) [RHS<=0.5]` | #9920, #9938 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #9977 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #9978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9979 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #9980, #9982, #9983, #9988, #9989, #9993, #9994, #10000, #10001, #10002, #10003, #10004, #10005, #10008, #10009, #10010, #10011, #10020, #10021, #10022, #10023, #10025, #10030, #10035, #10036, #10044, #10045, #10053, #10054, #10056, #10057, #10060, #10070, #10071, #10077, #10078, #10081, #10082, #10083, #10084, #10086, #10087, #10101, #10104, #10105, #10109, #10110, #10111, #10114, #10115, #10125, #10126, #10127, #10140, #10143, #10144, #10146, #10147, #10150, #10152, #10153, #10154, #10155, #10156, #10157, #10158, #10166, #10169, #10170, #10172, #10173 | condizione ridondante × 66; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #10050 `K <- (Al<=0, Ca<=0, Si<=0) [RHS<=0.4]` | #9981, #9985, #9986, #9990, #10015, #10017, #10034, #10039, #10041, #10046, #10048, #10052, #10059, #10065, #10068, #10069, #10073, #10075, #10079, #10091, #10093, #10095, #10098, #10100, #10113, #10116, #10117, #10118, #10119, #10120, #10121, #10122, #10123, #10124, #10128, #10129, #10130, #10131, #10132, #10133, #10134, #10135, #10137, #10139, #10159, #10160, #10161, #10162, #10163, #10165, #10167, #10168, #10175 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10014, #10016, #10037, #10040, #10042, #10047, #10049, #10051, #10063, #10066, #10072, #10074, #10076, #10089, #10092, #10094, #10096, #10099, #10102, #10103, #10106, #10107, #10108 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.4 | #9997 `K <- (Ca<=0, ID<=12, Mg<=0, Na<=0.3) [RHS<=0.4]` | #9991, #10012, #10019, #10027, #10031, #10043, #10058, #10064, #10090, #10136, #10151, #10177 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10171 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #9992 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10174 `K <- (Ca<=0, ID<=3, Na<=0.2) [RHS<=0.4]` | #9995, #9996, #9998, #9999, #10006, #10007, #10013, #10018, #10024, #10026, #10028, #10029, #10032, #10033, #10055, #10061, #10062, #10067, #10097, #10112, #10138, #10176, #10178 | condizione ridondante × 23 |
| RHS=K, soglia 0.4 | #10038 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #10141, #10145, #10148 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #10142 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.4]` | #10085, #10088 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #10149 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #10164 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10297 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #10179, #10219, #10240, #10253, #10321 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #10197 `K <- (Al<=0, Na<=0, Si<=0.2) [RHS<=0.3]` | #10181, #10182, #10184, #10188, #10191, #10194, #10195, #10196, #10203, #10205, #10206, #10212, #10214, #10220, #10224, #10227, #10229, #10232, #10233, #10234, #10236, #10237, #10238, #10239, #10242, #10245, #10248, #10252, #10255, #10258, #10262, #10265, #10267, #10269, #10276, #10279, #10291, #10292, #10301, #10303, #10304, #10320, #10322 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.3 | #10257 `K <- (Al<=0, Ca<=0, Na<=0.4, Si<=0) [RHS<=0.3]` | #10183, #10198, #10204, #10210, #10211, #10218, #10221, #10225, #10230, #10235, #10244, #10247, #10250, #10254, #10261, #10264, #10266, #10268, #10270, #10275, #10280, #10281, #10282, #10283, #10284, #10285, #10288, #10290, #10294, #10302, #10305, #10312, #10313, #10315, #10316, #10317, #10325 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10186, #10187, #10223, #10278 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #10201 `K <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.1) [RHS<=0.3]` | #10189, #10215, #10260, #10308 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10199 `K <- (Ca<=0, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.3]` | #10190, #10200, #10208, #10226, #10241, #10272, #10273, #10274, #10299, #10309 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.3 | #10228 `K <- (Ca<=0, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10192, #10193, #10207, #10213, #10216, #10222, #10231, #10243, #10246, #10249, #10256, #10259, #10263, #10271, #10277, #10286, #10287, #10289, #10293, #10295, #10296, #10307, #10319 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.3 | #10323 `K <- (Ca<=0, ID<=1, Na<=0.1) [RHS<=0.3]` | #10202, #10209, #10217 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10251 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10306 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10298, #10300, #10314, #10324 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10326 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #10347, #10427, #10432, #10433, #10548, #10556 | condizione ridondante × 6 |
| RHS=K, soglia 0.2 | #10327 `K <- (Al<=0.1, ID<=4, Na<=0) [RHS<=0.2]` | #10328, #10329, #10330, #10331, #10332, #10333, #10334, #10335, #10337, #10339, #10341, #10342, #10343, #10345, #10348, #10349, #10350, #10351, #10352, #10353, #10354, #10355, #10356, #10357, #10362, #10366, #10367, #10369, #10371, #10372, #10374, #10376, #10378, #10380, #10384, #10385, #10386, #10388, #10389, #10390, #10391, #10393, #10395, #10397, #10401, #10402, #10406, #10409, #10411, #10412, #10414, #10416, #10418, #10419, #10424, #10426, #10428, #10429, #10430, #10431, #10436, #10438, #10440, #10442, #10444, #10446, #10448, #10450, #10452, #10454, #10456, #10458, #10460, #10462, #10464, #10466, #10468, #10470, #10472, #10474, #10476, #10478, #10479, #10482, #10484, #10486, #10489, #10491, #10493, #10495, #10497, #10499, #10501, #10502, #10504, #10505, #10506, #10507, #10508, #10509, #10511, #10512, #10513, #10514, #10515, #10517, #10519, #10520, #10521, #10523, #10524, #10526, #10527, #10530, #10534, #10536, #10538, #10539, #10540, #10541, #10542, #10544, #10545, #10546, #10547, #10549, #10551, #10552, #10553, #10554, #10555, #10558, #10560, #10562 | condizione ridondante × 127; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.2 | #10358 `K <- (Ca<=0, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10338, #10344, #10346, #10359, #10361, #10381, #10394, #10403, #10405, #10408, #10434, #10481, #10516, #10532 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #10360 `K <- (Ca<=1, ID<=12, Mg<=0, Na<=0) [RHS<=0.2]` | #10340, #10363, #10373, #10375, #10377, #10379, #10382, #10392, #10396, #10399, #10404, #10407, #10410, #10413, #10415, #10417, #10423, #10435, #10437, #10439, #10441, #10445, #10447, #10449, #10451, #10453, #10455, #10457, #10459, #10461, #10463, #10465, #10467, #10469, #10471, #10473, #10475, #10477, #10480, #10483, #10485, #10488, #10490, #10492, #10494, #10496, #10498, #10500, #10503, #10518, #10525, #10529, #10533, #10537, #10543, #10550, #10557, #10559, #10561, #10563 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=K, soglia 0.2 | #10383 `K <- (Ca<=2, ID<=8, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #10364, #10365, #10368, #10370, #10387, #10398, #10400, #10420, #10421, #10422, #10425, #10443, #10487, #10522 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #10567 `K <- (Ca<=0, ID<=8, Na<=0) [RHS<=0.2]` | #10510, #10528, #10531, #10535, #10564, #10565, #10566, #10568, #10569, #10570 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #10571 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #10573, #10574, #10575, #10576, #10577, #10578, #10579, #10580, #10581, #10582, #10583, #10584, #10585, #10586, #10587, #10588, #10589, #10590, #10591, #10593, #10596, #10597, #10598, #10599, #10600, #10601, #10602, #10603, #10604, #10605, #10606, #10607, #10608, #10609, #10610, #10611, #10612, #10613, #10614, #10615, #10616, #10617, #10618, #10619, #10620, #10621, #10622, #10623, #10624, #10625, #10626, #10628, #10629, #10630, #10631, #10632, #10633, #10634, #10635, #10636, #10637, #10638, #10639, #10640, #10641, #10642, #10643, #10644, #10645, #10646, #10647, #10648, #10649, #10650, #10651, #10652, #10653, #10654, #10655, #10656, #10657, #10658, #10659, #10660, #10661, #10662, #10663, #10664, #10665, #10666, #10667, #10668, #10669, #10670, #10671, #10672, #10673, #10674, #10675, #10676, #10677, #10678, #10679, #10680, #10681, #10682, #10683, #10685, #10687 | condizione ridondante × 105; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.1 | #10595 `K <- (Ca<=1, ID<=4, Mg<=0, Na<=0) [RHS<=0.1]` | #10592, #10686, #10688, #10689, #10690 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #10594 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10627, #10684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #10691 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #10693, #10694, #10695, #10696, #10697, #10698, #10699, #10700, #10701, #10702, #10704, #10705, #10706, #10707, #10708, #10710, #10712, #10713, #10714, #10715, #10717, #10719, #10720, #10721, #10722, #10724, #10725, #10726, #10729, #10732, #10733, #10734, #10735, #10736, #10737, #10738, #10739, #10740, #10741, #10743 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #10692 `K <- (Al<=0.8, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #10723, #10727 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #10716 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #10703, #10709, #10711, #10718, #10728, #10730, #10731, #10742, #10745, #10746, #10747 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #10752 `Ca <- (Type<=12) [RHS<=11]` | #10748, #10749, #10750, #10751 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10758 `Ca <- (Type<=4) [RHS<=10]` | #10753, #10757 | sbilanciata × 2 |
| RHS=Ca, soglia 10 | #10755 `Ca <- (Si<=1.2) [RHS<=10]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10761, #10764, #10768 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10762 `Ca <- (Na<=1.2) [RHS<=9]` | #10769 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10773 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10788 `Ca <- (Al<=1, Na<=1.2) [RHS<=8]` | #10774, #10778, #10781, #10785, #10787 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10776, #10782, #10786 | condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10821 `Ca <- (ID<=12, K<=0.3) [RHS<=7]` | #10793, #10837, #10840 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10852 `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10795, #10796, #10800, #10824, #10830, #10842, #10843, #10844, #10851, #10863 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10798 `Ca <- (Mg<=1.2, Na<=0.6) [RHS<=7]` | #10828, #10829, #10864 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10825 `Ca <- (K<=1.2, Na<=0) [RHS<=7]` | #10799, #10833 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10822 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #10801, #10803, #10806, #10808, #10819, #10820 | sbilanciata × 6 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10804, #10823, #10845 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10812 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #10838, #10839 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10813, #10831, #10855, #10861 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10858 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #10818 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10827 `Ca <- (K<=0.2, Na<=0.7) [RHS<=7]` | #10848, #10849 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10905 `Ca <- (Al<=0.1, Si<=1.1, Type<=4) [RHS<=6]` | #10866, #10958 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10867 `Ca <- (Al<=0.8, Na<=1.2, Si<=0.5) [RHS<=6]` | #10932, #10956, #10965, #11004 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975, #11006 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10894, #10910, #10962, #10967 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10871, #10895 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10906, #10942, #10968, #10991 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10873, #10959 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10875 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #10874, #10880, #10931 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10882, #10897, #10900, #10923, #10940, #10982, #10984, #11000 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10883, #10884, #10916, #10934, #10935, #10938, #10941, #10943, #10950, #10964, #10979, #10981, #10986 | condizione ridondante × 13 |
| RHS=Ca, soglia 6 | #10914 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #10885, #10903, #10960 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886, #10887, #10888, #10889, #10890, #10892, #10936, #10947, #10948, #10972 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10946 `Ca <- (Al<=0.8, Ba<=0, Na<=0.5, Si<=1.2) [RHS<=6]` | #10891, #10953 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10994 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10899, #10988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10933 `Ca <- (Al<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10901, #10921, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10963 `Ca <- (Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=6]` | #10915, #10920, #10952, #10976, #11007 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10926, #10928 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10944, #10945, #10951, #10980 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #10973 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #10954, #10955, #10966 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10969, #10970, #10987, #10997, #10998 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11012, #11157, #11259, #11260 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11013, #11158, #11283 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11014, #11086 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11017 `Ca <- (Al<=0.5, ID<=12, Na<=0) [RHS<=5]` | #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11021, #11028, #11029, #11056, #11130, #11133, #11184, #11195, #11227, #11228, #11289 | condizione ridondante × 11 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11022, #11026, #11042, #11043, #11054, #11104, #11135 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11109 `Ca <- (K<=0.4, Na<=0) [RHS<=5]` | #11025, #11078, #11097, #11203, #11242 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11027, #11100, #11204 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11032 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11177, #11239 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11094, #11145, #11147, #11171, #11175, #11240, #11267, #11285, #11286, #11287 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11036, #11051, #11052, #11053, #11095, #11144, #11152, #11178, #11220, #11222 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11154 `Ca <- (Al<=0.3, K<=0, Mg<=1.2) [RHS<=5]` | #11044, #11076, #11207 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11143 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #11046, #11151, #11179, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11211 `Ca <- (Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=5]` | #11047, #11067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11048, #11128, #11275 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11050 `Ca <- (ID<=12, K<=0.3, Si<=1.2) [RHS<=5]` | #11080, #11119, #11120, #11137, #11174, #11271 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183, #11193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11058 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #11057, #11065, #11181, #11191 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11059, #11068, #11073, #11074 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11060, #11070, #11180, #11190 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11182, #11192 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11236 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #11063, #11071, #11072, #11075, #11077, #11161, #11233, #11235 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11186 `Ca <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=1.2) [RHS<=5]` | #11064, #11197 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11232 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #11066, #11187, #11198 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11069, #11188, #11189, #11224 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11081 `Ca <- (K<=0.5, Na<=1.2, Si<=0, Type<=0) [RHS<=5]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082, #11093 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11085, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11262, #11274 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11091, #11092 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139, #11255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11132, #11213, #11225, #11291 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11112, #11165, #11253 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11221, #11268, #11284 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11249 `Ca <- (Al<=0.3, K<=0.2, Si<=1.2, Type<=0) [RHS<=5]` | #11121, #11194 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11134, #11292 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11217 `Ca <- (Al<=1.2, ID<=10, Mg<=1.2) [RHS<=5]` | #11136, #11138, #11140, #11168, #11218, #11265, #11270 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11150 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11146, #11202, #11219, #11223, #11263, #11266 | sbilanciata × 6 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11176 `Ca <- (Al<=1.2, Mg<=1.2, Type<=0) [RHS<=5]` | #11162, #11163, #11164, #11169 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11199, #11200 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11212 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=5]` | #11230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11214 `Ca <- (Mg<=0.4, Na<=0.4, Si<=1.2) [RHS<=5]` | #11238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11248 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11244, #11246, #11247 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11273 `Ca <- (Al<=0.3, ID<=12, Na<=0.6, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | #11293, #11308, #11310, #11323, #11324, #11332, #11334, #11352, #11380, #11383, #11385, #11386, #11413, #11414, #11444, #11446, #11447, #11449, #11468, #11473, #11474, #11482, #11484, #11510, #11512, #11544, #11594, #11595, #11597 | condizione ridondante × 18; sbilanciata × 11 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11307 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0) [RHS<=4]` | #11296, #11321, #11363, #11472, #11518 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11407, #11523, #11602 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11409, #11506, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11520 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11410, #11605 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11303 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #11367 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586, #11589 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11333, #11338, #11381, #11451, #11469, #11485, #11528, #11530, #11552, #11596 | condizione ridondante × 11 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11331, #11379, #11382 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11411 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #11317, #11339, #11375, #11408, #11445, #11486, #11517, #11522, #11529, #11553, #11554 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11326, #11327, #11400 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11328, #11336, #11398 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11593 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11329, #11590 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11335 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #11330, #11337, #11384, #11387 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11341 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11346, #11369, #11416, #11499 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11342, #11344 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11502 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #11345, #11415, #11423 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11489 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #11347 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11477 `Ca <- (ID<=12, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=4]` | #11351, #11370, #11551, #11559 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11426, #11427, #11428, #11429, #11430, #11431, #11500 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11354 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #11359, #11527 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11393 `Ca <- (K<=0, Mg<=0.2, Na<=1.2) [RHS<=4]` | #11361, #11432 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11362 `Ca <- (K<=0.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=4]` | #11424 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11464 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Type<=0) [RHS<=4]` | #11364, #11365, #11376, #11575 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11371 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11372 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #11388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11434 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | #11373, #11433, #11435, #11443, #11481, #11492, #11496 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11437 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #11374, #11438 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11378 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11535 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=1) [RHS<=4]` | #11395, #11465 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11584 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=4]` | #11399, #11402 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11450 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=4]` | #11401, #11555, #11588 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11404 `Ca <- (Al<=0.8, ID<=12, Si<=0) [RHS<=4]` | #11580, #11582 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11405 `Ca <- (Al<=0, ID<=10, Si<=1.2) [RHS<=4]` | #11538 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11412 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #11509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11494 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #11436, #11479, #11532, #11534, #11546, #11563, #11569 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11549, #11558, #11560, #11561, #11567 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11493 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=4]` | #11448, #11533, #11550, #11556, #11565, #11566, #11568 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455, #11600 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11516 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #11454 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11475 `Ca <- (ID<=12, K<=0.3, Na<=1.1, Si<=1.2) [RHS<=4]` | #11476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515, #11599 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11514 `Ca <- (Al<=0.9, K<=0.5, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11531 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #11545, #11583, #11585 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11536 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.2) [RHS<=4]` | #11578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11608 `Ca <- (Na<=1, Si<=0, Type<=0) [RHS<=4]` | #11573 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11612, #11628, #11796, #11799, #12013, #12160, #12212 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11613, #11616, #11622, #11909, #12246, #12256 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11675, #11676, #11681, #11905, #11936, #11937, #11967, #11982, #12073, #12074, #12199, #12352, #12359, #12382, #12433, #12487, #12488 | condizione ridondante × 19 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #11846, #11988, #12026, #12041, #12101, #12294, #12354, #12360, #12394, #12399, #12459, #12460, #12461 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12217 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #11619, #11620, #11624, #11908, #11914, #11962, #11984, #11986, #12022, #12096, #12097, #12102, #12103, #12222, #12248, #12253, #12281 | sbilanciata × 8; condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12207 `Ca <- (K<=1.2, Mg<=1.2, Na<=0) [RHS<=3]` | #11621, #11729, #12040, #12366, #12457 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12361 `Ca <- (Al<=1.1, Mg<=1.2, Na<=0, Type<=4) [RHS<=3]` | #11623, #12098, #12362, #12396 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12227 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=3]` | #11625, #11989, #12018, #12276 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11626 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629, #12161 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12115, #12168, #12238 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11633 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #11798, #12181, #12406, #12476 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11635, #11686, #11845, #11881, #12387, #12392, #12393 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #11636, #11759, #11761, #11944, #12376, #12381, #12383, #12386, #12400, #12451, #12462, #12463 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11673 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #11639, #11926, #11994 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11927 `Ca <- (Al<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=3]` | #11641, #12176 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12177 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #11642 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12322 `Ca <- (ID<=12, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=3]` | #11643, #12012 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11644, #11707, #11708, #11709, #11874, #12005, #12326 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11645, #11646, #11873, #12002, #12007, #12228, #12467 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #11647, #11648, #11649, #11803, #12185, #12418, #12421, #12423 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11650, #11653, #11712, #11804, #12008, #12069, #12186, #12309, #12318, #12470 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12316 `Ca <- (ID<=10, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=3]` | #11651, #11655, #11656, #12006, #12317, #12471, #12472 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11652 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #12299 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12324 `Ca <- (ID<=12, K<=1.2, Na<=0.5, Si<=0.3) [RHS<=3]` | #11657, #12469 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12070 `Ca <- (ID<=3, K<=1.2, Si<=0.3) [RHS<=3]` | #11658, #11685, #11954, #12323, #12473 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11663 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #11665, #11667, #11728, #11753, #12128 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11664 `Ca <- (Al<=0, K<=0.2, Na<=1, Type<=0) [RHS<=3]` | #11931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11671, #11786, #11792, #11793, #11964, #12049, #12054, #12055, #12057, #12058, #12235, #12237, #12304, #12479 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #11670 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Si<=0.9) [RHS<=3]` | #12480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11677, #11682, #12123, #12489 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11678, #12077 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12016 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11679, #11700, #11702, #11882, #11941, #12078 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11949 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=3]` | #11680, #12075, #12080, #12455 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12062 `Ca <- (ID<=4, K<=1.2, Si<=0.2) [RHS<=3]` | #11684, #11953 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764, #11768, #11778, #11860, #11861, #12279 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11880 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #11688, #11695, #11696, #11810, #11812, #11822, #11826, #11836, #11849, #11850, #11872, #11886, #11887, #12194, #12330, #12337, #12338, #12339 | condizione ridondante × 18 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11691, #11692, #11775, #11834, #11890, #11892, #12100 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12284 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #11693, #11699, #11771, #11773, #11813, #11835, #11848, #11856, #11865, #12021, #12272, #12273, #12290 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12076, #12432 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11697, #11833, #11858, #11870, #12017, #12099, #12346 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11698, #11830, #11859, #11867, #11869, #12045, #12343, #12348, #12429 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11945 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11704, #11811, #11871, #11885, #11943, #12291, #12403 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703, #11957, #12130 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11705, #11912, #11980, #11985, #12226, #12444, #12445 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11706, #11829, #11862, #11863, #12342 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11710, #11711, #12003, #12004, #12312, #12419 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11713 `Ca <- (Al<=0.5, ID<=12, K<=0.2, Na<=0.8, Si<=1.2) [RHS<=3]` | #11875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11717 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11743 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=1, Type<=0) [RHS<=3]` | #11718, #11744 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11720 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11722 `Ca <- (Al<=0.3, K<=0.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11725, #12368, #12397 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12388 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #11726, #11742, #12203 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11727, #11737, #12142 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #11730, #11732, #12216, #12280, #12296, #12491 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12120 `Ca <- (Al<=0.1, K<=0, Na<=1.2, Si<=0.5) [RHS<=3]` | #11733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11735, #11736 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12137 `Ca <- (K<=0.3, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11921, #11928, #12140, #12147 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11746 `Ca <- (Al<=0.2, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12148 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11917, #11932 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11755, #11756, #12139 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #12389, #12452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11948, #12385 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11763, #11769, #11770, #11772, #11777, #11847, #11852, #11853, #11854, #11855, #11879, #12033, #12091, #12095, #12267, #12268, #12427, #12431 | condizione ridondante × 13; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11876 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #11766, #11818, #12043, #12153, #12195, #12196, #12428, #12430 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12215 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Type<=1) [RHS<=3]` | #11767, #12019, #12083, #12085, #12086, #12087, #12264, #12277, #12448 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11832 `Ca <- (Al<=1.2, K<=1.1, Mg<=1.2, Na<=1, Si<=0.4) [RHS<=3]` | #11774, #12345, #12349 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #12025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12229 `Ca <- (ID<=1, Mg<=1.2, Si<=1.1) [RHS<=3]` | #11780, #12052 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11784 `Ca <- (Al<=1.2, ID<=2, Mg<=1, Na<=1.2) [RHS<=3]` | #12056, #12109, #12236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #11787, #12111 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790, #12404, #12481 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794, #12112, #12114, #12167 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12405 `Ca <- (Al<=0.3, ID<=11, K<=1.2, Si<=0.3) [RHS<=3]` | #11797, #12180 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12415 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=0.7) [RHS<=3]` | #11800, #12182 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12416 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Si<=0.5) [RHS<=3]` | #11801, #12183, #12417 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11802, #12184 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11805 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #12187, #12424 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12066 `Ca <- (ID<=12, K<=0.5, Si<=0) [RHS<=3]` | #11806, #12188, #12211, #12233, #12425, #12426 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #11807, #12305 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12365 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #11809, #11819, #11844, #11901, #11970, #11977, #12093, #12150, #12197, #12355, #12363, #12364, #12384, #12439, #12466 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11814, #11815, #11821, #11898, #11899, #11903, #11907, #12155, #12205, #12242, #12255, #12263 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11816, #11897, #11902, #11906, #11978, #11981, #11992, #12245, #12247, #12262, #12336, #12373, #12436, #12440 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11878 `Ca <- (K<=0.2, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=3]` | #11817, #11823, #11841, #11866, #11895, #11896, #12152, #12198, #12225, #12243, #12244, #12251, #12254, #12271, #12295, #12327, #12328, #12329, #12333, #12334, #12372, #12485, #12486 | condizione ridondante × 20; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12493 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Si<=0.6, Type<=3) [RHS<=3]` | #11820, #11824, #11831, #12094, #12192, #12201, #12494 | sbilanciata × 7 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #11842, #12283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11827 `Ca <- (Al<=0.7, K<=1, Mg<=1.2, Na<=1, Si<=0.8) [RHS<=3]` | #11851, #12044, #12151, #12154, #12156, #12204 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12285 `Ca <- (K<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=3]` | #11828, #11843, #11864, #11877, #12200, #12341, #12344, #12484, #12492, #12495 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12105 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12292 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #11838 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11839, #11868, #12106 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11840 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #12107, #12340 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11973, #12047, #12202, #12441, #12442, #12443, #12447, #12490 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12351 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #11888, #11889, #12189, #12239, #12240, #12353, #12379, #12380, #12482 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #11913, #11971, #12169, #12218, #12249, #12260, #12435 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12219 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.2, Type<=2) [RHS<=3]` | #11893, #11910, #11911, #11915, #12241, #12252, #12257, #12258, #12259, #12261, #12331 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11894, #11904, #11966, #11968, #12193, #12332, #12335, #12434, #12437, #12446 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12090, #12438 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12027 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #11916, #11923, #11955, #12126 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11920 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #11956, #12129, #12395 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11929 `Ca <- (Al<=0.5, Na<=0, Si<=0.5, Type<=1) [RHS<=3]` | #12134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12269 `Ca <- (K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11935, #11946, #11947 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #12116 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12221 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=3]` | #11960, #11979 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11990 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11961, #11965 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11991 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11963, #11983 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #12084, #12088, #12089, #12092 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11997 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #11999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12010 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #12411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356, #12453 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #12300, #12409 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12061 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #12060, #12164 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12063 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #12478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12064 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #12214, #12325 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12422 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079, #12082, #12190 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12391 `Ca <- (Mg<=1.2, Na<=0.4, Si<=1, Type<=0) [RHS<=3]` | #12135, #12350 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12145 `Ca <- (K<=0.1, Na<=0.5, Si<=0, Type<=3) [RHS<=3]` | #12464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12163, #12308, #12320, #12414 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12298 `Ca <- (ID<=12, Mg<=0.2, Na<=0.2) [RHS<=3]` | #12159, #12311, #12315 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12165 `Ca <- (Al<=0.9, ID<=12, K<=0.1, Na<=0.8) [RHS<=3]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12206 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=3]` | #12449, #12458 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #12250 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12301 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #12468 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12477 `Ca <- (ID<=12, Na<=0, Si<=0.5) [RHS<=3]` | #12314 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12496 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #12497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #12509, #12512, #12513, #12641, #12643, #12796, #13261, #13262, #13602, #13606, #13607, #13608, #13610, #13718, #13958, #13965, #14015, #14016, #14021, #14024 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12501 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #12594, #12847 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12502 `Ca <- (Al<=0.1, ID<=12, Na<=0) [RHS<=2]` | #12580, #12817, #13306, #13539 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #13362 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12853 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #13102, #13639, #13876, #13961 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12506, #12510, #12642, #14017 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #12630, #13649, #13869 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13972 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #12508, #12562, #12628, #12840, #13648, #13650, #13654, #13686, #13713, #13743, #13754, #13973 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13970 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #12511 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13432 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #12515, #12792, #12793, #13279, #13284 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12516, #13295, #13534, #13681, #13740 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12818, #12831, #12834, #13285, #13296, #13888, #13983, #14063, #14065 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12519, #12588, #12589, #12590, #12592, #12593, #12823, #12824, #13688, #13890, #13891 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #12811, #13560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #12523, #13303 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12548, #12835, #12838, #13304, #13942, #13982, #14062 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13314 `Ca <- (Al<=0.8, K<=1.2, Mg<=0, Na<=0.2) [RHS<=2]` | #12528, #12529, #13389 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #12947, #13335 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12532, #13214, #13635, #13756, #13783 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13416 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #12533, #13317, #13898 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #12538, #12710, #12726, #12745, #12746, #12898, #12904, #13213, #13379, #13401, #13511, #13520, #13638 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12535, #12618, #12619, #13201, #13485, #13588, #13662, #13925, #14003 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12536, #12961, #13211, #13270, #13276, #13326, #13330, #13331, #13472, #13900, #14004, #14013, #14026 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #12690, #13219, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13325 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #12727, #12752, #12992, #12993, #12994, #13006, #13212, #13222, #13391, #13397, #13637, #13785, #13792, #13907 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12540 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0) [RHS<=2]` | #12544, #12545, #12607 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #13946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12542 `Ca <- (Ba<=1, ID<=12, Mg<=0, Si<=0.3) [RHS<=2]` | #12609, #12610, #13910 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12547, #12832, #13981, #14095 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12549, #12836 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12550, #12552, #12837, #12839, #13100, #13287, #13343, #13868, #13950, #13963, #14064 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12551, #12845 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12553, #12555, #12560, #13428, #13540, #13543, #13682, #13691, #13692, #13741, #13742, #13747 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13448 `Ca <- (ID<=7, K<=0.6, Mg<=1.2, Na<=0.7) [RHS<=2]` | #12554, #12805, #13436, #13437, #13446, #13552, #13556, #13687, #13707, #13744, #13809 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12556, #12814, #13301, #13536, #13548, #13625, #13684, #13739, #13815 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13694 `Ca <- (Al<=1.2, ID<=12, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12557, #12558, #13299, #13545, #13557, #13699, #13749, #13750, #13807 | sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13549 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=2]` | #12559, #13550, #13558, #13701, #13702, #13712, #13752 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #12561, #12591, #12807, #13693, #13708, #13711, #13810 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #12563, #12564, #13703, #13704, #13706, #13746, #13753, #13812 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #12565, #13555, #13710, #13811 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12566, #13546, #13695, #13697, #13700, #13808 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12567 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #13388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13224 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #12568, #12569, #12763, #12950, #12951, #13227, #13233, #13266, #13805, #13806, #14014 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12760 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #12570, #12571, #12863 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12572, #12780, #12830 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12574 `Ca <- (Ba<=1, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #12573, #13236 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13254 `Ca <- (Fe<=0, ID<=9, K<=1.2, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575, #13066 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12626 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #12576, #12949, #13068, #13070, #13072, #13111, #13112, #13113, #13223, #13257, #13258, #13259, #13292, #13346, #13350, #13358, #13360, #13405, #13407, #13408, #13409, #13449, #13450, #13617, #13626, #13627, #13717, #13722, #13816, #13878, #13879, #14055, #14061 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13875 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #12577, #12633, #13342 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12578, #12632, #13101, #13340, #13348, #13349, #14054 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #12582, #13069, #13533 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #13561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13930 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #12584, #13562 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13300 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=2]` | #12585, #12587, #12825, #12827, #12828, #13297, #13889 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13281 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.2, Si<=1.2) [RHS<=2]` | #12586, #12826, #13280, #13288, #13290, #13298 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12595 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #12602 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12596 `Ca <- (Al<=0, K<=1.2, Na<=0.2, Type<=0) [RHS<=2]` | #12777 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769, #13764, #13905 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12599 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #13583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12601, #12766, #13418 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12612, #12668, #12669, #12867, #12869, #12893, #12894, #12918, #13022, #13138, #13139, #13140, #13141, #13463, #13473, #13512, #13521, #13591, #13837 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13242 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.2, Si<=0) [RHS<=2]` | #12613, #12623, #13245, #13458, #13526, #13594, #13956, #14025 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13247 `Ca <- (Al<=0, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12614, #12617, #12621, #12622, #12917, #12957, #13250, #13517, #13528, #13666, #13933, #14040, #14090 | condizione ridondante × 9; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13371 `Ca <- (Ba<=0, Mg<=0.5, Na<=1.2, Si<=0) [RHS<=2]` | #12615, #12620, #12750, #12868, #12927, #12928, #12931, #12932, #12963, #12967, #12968, #12969, #12970, #13143, #13165, #13180, #13181, #13385, #13422, #13427, #13505, #13506, #13527, #13596, #13667, #13668, #13669, #13670, #13671, #13672, #13677, #13986, #14066, #14089 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #12680, #12712, #12873, #12887, #13142, #13144, #13496, #13665, #13679, #14074 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #12625, #12936, #13370, #13423, #13531, #13989 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13645 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #12629, #12638, #12646, #12841, #13108, #13110, #13605, #13690, #13971 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13652 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #12634, #13653, #13656 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12637 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #12635, #13103, #13260, #13410 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12636 `Ca <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #12645, #14020 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13651 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12644 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #13657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12648 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #12650, #13107, #13655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12649 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Na<=0.5, Si<=0.5) [RHS<=2]` | #13263 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13105 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13872 `Ca <- (ID<=6, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #12652, #12819, #13109, #13660 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #12728, #13037, #13051, #13052, #13053 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12656, #12658, #12666, #12674, #12732, #12902, #13031, #13038, #13043, #13121, #13123, #13488, #13490, #13817, #13853 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12900 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #12657, #12667, #12731, #12733, #12903, #13034, #13157, #13171, #13172, #13174, #13175, #13495, #13504, #13818, #13819 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13825 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.2, Si<=0.5, Type<=4) [RHS<=2]` | #12659 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13471 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=1.2, Si<=0.7) [RHS<=2]` | #12660, #13047, #13216, #14011 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12703 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #12661, #12662, #12663, #12665, #12708, #12725, #12755, #13028, #13058, #13062, #13399, #13402, #13403, #13404, #13462, #13467, #13514, #13820, #13839, #13861 | condizione ridondante × 14; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12935 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.2) [RHS<=2]` | #12664, #12715, #12738, #12890, #12910, #13017, #13018, #13059, #13125, #13126, #13128, #13133, #13159, #13398 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12670, #12881, #12883, #13136, #13147, #13530, #13845 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12671, #13243, #13848 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #12672, #13046, #13911, #13914, #13918, #13995, #14007 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12675, #12743, #12749, #13050, #13055, #13056, #13500, #13501, #13503, #13508, #13856, #13857 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13077 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12676, #12954 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13727 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12677, #13074 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13085 `Ca <- (K<=0.5, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12678, #13073, #13075, #13076, #13088, #13098, #13114, #13116, #13117, #13118, #13152, #13154, #13160, #13161, #13162, #13191, #13192, #13390, #13400, #13849, #13855, #13862, #13867 | condizione ridondante × 17; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13196 `Ca <- (K<=1.2, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12693, #12971, #12972, #13932, #13987, #14082 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13630 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #12682, #13063, #13205, #13207, #13208, #13519, #13632, #13831, #13832, #13916, #13917, #13919, #13920, #13921, #13922, #13996, #13998, #14009 | sbilanciata × 9; condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12684, #12716, #12717, #12730, #13019, #13020, #13513, #13833, #13834 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12700 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #12685, #12989 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13733 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #12686, #13099, #13190, #13732, #13778, #13790 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #12722, #12856, #13479 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12718 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12688, #12874 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #12689, #13221 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12691, #12706, #12711, #12751, #12754, #12942, #13386, #13393, #13394, #13629, #13767, #13858, #13859, #13860, #14006 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #12692, #12701, #12891, #12929, #13005, #13079, #13096, #13374, #13795, #13799, #13800, #14041, #14045 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #13931 `Ca <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13193, #13985 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13737 `Ca <- (K<=1.2, Mg<=1.2, Na<=0, Type<=0) [RHS<=2]` | #12695, #13206, #13904 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13095 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #12696, #12697, #13090 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13033, #13040, #13122, #13173, #13487, #13507 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13906 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #12699, #13736 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12705, #12734, #12735, #12736, #12737, #12753, #12757, #12905, #12906, #12907, #12908, #12909, #12938, #13013, #13035, #13036, #13120, #13124, #13148, #13189, #13491, #13492, #13493, #13518, #13863 | condizione ridondante × 25 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #12707, #12977, #12978, #13198, #13787, #13895 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13097 `Ca <- (K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12709, #12990, #13091 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12862, #13010, #13011, #13054, #13064 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12714, #12912, #12913, #13127, #13759 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12723 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12719, #12877, #12921, #12926, #12933, #13169, #13395, #13475 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #12720, #13137, #13164, #13166, #13846, #13852 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14047 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #12995, #14039 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12729, #13324, #13334, #13376, #13377, #13484, #13634, #13757, #13758, #13760, #13761, #13762, #13772 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #12923, #12940, #12941, #12943, #13057, #13170, #13176, #13187, #13499, #13502 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #13636 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #12756, #13777 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12758, #12761, #12864, #12866, #14071, #14077 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13225 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #12762, #13226, #13582, #13622 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13646 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #12764, #12768, #13313, #13579, #13952 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13566 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #12767, #13623 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14042 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.8, Si<=0) [RHS<=2]` | #12770 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13569 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #12772, #13570, #13624 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13793 `Ca <- (K<=1.2, Mg<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #12775 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12781 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #12779, #13620 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13421 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #12782, #12930, #13004, #13277, #13320, #13417, #13903, #14038, #14043, #14046 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13572 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #12783, #12785, #13315 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #12788, #12789, #13086, #13094, #13587, #13770, #14079, #14080 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12791 `Ca <- (ID<=12, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #13307, #13577, #13603 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13955 `Ca <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1.1) [RHS<=2]` | #12797, #12848, #12849, #12850, #13282, #13294, #13429, #13535, #13683, #13738, #13980, #14092, #14093, #14094 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #13696, #13945 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12809 `Ca <- (Al<=0.5, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=2]` | #12815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13544, #13715, #13716, #13814 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12854 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #12820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13726 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #12821, #13367, #13430, #13641, #13803, #13974, #13979 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12829, #13564 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13960 `Ca <- (Al<=0.1, ID<=4, K<=1.2, Si<=0.5) [RHS<=2]` | #12851, #13361, #13647 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12857, #13204, #13452, #13454 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13007, #13009 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008, #13027, #13844 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12860, #13926, #14008 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12861, #13786 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12916 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.1, Si<=0.3) [RHS<=2]` | #12870, #12872, #12897, #12915, #12924, #12925, #13012, #13023, #13042, #13129, #13131, #13146, #13182, #13183, #13184, #13185, #13186, #13593, #13598, #13663, #13675, #13676, #13835, #13838, #14067, #14072 | condizione ridondante × 15; sbilanciata × 11 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12985 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.8, Type<=4) [RHS<=2]` | #12875, #13024, #13048, #13840, #13866 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12878 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #12888, #12889, #13135, #13457, #13476, #13515 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #13478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #12882, #12937, #13480, #13482 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13481, #13847 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12885 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #12886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13321 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #12892, #12944, #13014, #13015, #13188 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13273 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12899, #13134, #13633, #13765, #13843 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030, #13851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13822 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #13044, #13167 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #12939, #13271, #13993 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12946, #14031 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13585 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #12952, #13796 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13893 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12953, #13115 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13081 `Ca <- (K<=0.5, Mg<=1.2, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #12955, #12959, #13082, #13084, #13087, #13119 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12956, #12983 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13248 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13237, #13934 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13902 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #12964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13939 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13194, #13195, #13425, #13426, #13937, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13093 `Ca <- (K<=0.3, Mg<=1.2, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #12975, #12991, #13089, #13092, #13149, #13151, #13153, #13158, #13163, #13177, #13178, #13179, #13763, #13779, #13782 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12979 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12987 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12999 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=2]` | #13000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13794 `Ca <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080, #13372, #13798, #14027 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595, #13674 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13049 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #13060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13061, #13220, #13378, #13771 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13065 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #13071, #13255, #13256, #13406, #14051 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13106 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13494 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13132, #13841 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #13145, #14070 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13899 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #13155, #13769 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13168 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #13854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13197 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #13823, #13824, #13826, #13827, #13828, #13829, #13830 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13199, #13755, #13773, #13774, #13791 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14002 `Ca <- (Al<=0.4, Ba<=1, K<=1, Mg<=0.3, Na<=0.9) [RHS<=2]` | #13200, #13202, #13509, #13510, #13842, #13923, #13924, #13927, #13997 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13203 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #13464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13775, #13789 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13776, #13788 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13217, #13459, #13461, #13901, #14012, #14032 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13218, #13628 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13231 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #13268, #13578 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13246 `Ca <- (Al<=0.8, K<=0, Mg<=1.2, Si<=0.1) [RHS<=2]` | #13619 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13962 `Ca <- (Al<=0, ID<=9, K<=0.2, Si<=0.7) [RHS<=2]` | #13265, #14019, #14022 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13766, #13915, #13999, #14000 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13316 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13274, #13275, #13329, #13592, #13599, #13912, #13913, #13990, #13991, #14001 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #13278, #13698, #13705 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #14078 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13310 `Ca <- (Al<=0, K<=0, Si<=1.2, Type<=0) [RHS<=2]` | #13565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #13339, #14059 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13882 `Ca <- (ID<=12, K<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #13341 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #13344 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13353 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13355, #13874, #13959 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13363 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13887, #14057 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13375 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #13571, #13797, #14034, #14035 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13380 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #13381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13541 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13714, #13813 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #13439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13443 `Ca <- (ID<=3, K<=0.6, Mg<=1.2, Na<=1) [RHS<=2]` | #13542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13445, #13551, #13751 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13748 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13465 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.4, Si<=1.2) [RHS<=2]` | #13451, #13466 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14087 `Ca <- (Al<=1.2, K<=0.4, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #13453, #13468, #14091 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13483 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13470, #13477, #13516 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13486 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14028 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13498 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13537 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13554, #13685, #13709 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13547 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #13553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13590 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #13589, #13597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13601, #13673, #13680 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #13611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #13870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #13873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13616 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #13883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13936 `Ca <- (Al<=0.8, Mg<=0.7, Si<=0, Type<=1) [RHS<=2]` | #13661, #13940, #14088 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13689 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13780, #13850 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992, #13994 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14096 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #14097, #14098, #14274, #14306, #14526, #14529, #14536, #14849, #15323, #15429, #15430, #15498, #15499, #15696 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14099 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #14375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14100 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.7, Type<=0) [RHS<=1]` | #14394, #14709, #15602 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15331 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #14101, #14159, #14164, #14325, #14326, #14381, #14382, #14383, #14658, #14678, #14707, #15131, #15502, #15569, #15658, #15659, #15744, #15745, #15746, #15760, #15764, #15856, #15857, #15888, #15898 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14102 `Ca <- (Al<=0.1, ID<=11, K<=0, Si<=1.2, Type<=0) [RHS<=1]` | #14710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15288 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14103, #14104, #14708 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15771 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #14105, #14267, #14365, #14399, #15274 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14108 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #14308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14309, #14628, #14635, #15542 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14117, #14205, #14310, #14312, #14644 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14111 `Ca <- (Al<=0.2, ID<=3, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #15437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14112, #14125, #15301 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14114 `Ca <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14500, #14680, #15239 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14115 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14116, #14317, #14501 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14118 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14139, #14313, #14521, #14579, #15186, #15226, #15678 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14314, #14503 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #14596, #15174, #15191, #15249, #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14145 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14121, #14260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14524 `Ca <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=1]` | #14123, #14126, #14376, #14557, #14569, #14676, #15302, #15544, #15765 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14290, #14315, #14625 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14129 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #14318, #15202 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14530 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #14130, #14132, #14134, #14141, #14497, #14532, #15232, #15234, #15600 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14531 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14133, #14505, #15187, #15254, #15343, #15434 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14316, #15240 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14136 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14592, #15255, #15273 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14137 `Ca <- (Al<=0.6, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14245 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #15215, #15241, #15245 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14147 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #14140, #14149, #14150, #15269, #15271 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14143 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #15190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14146 `Ca <- (Al<=0.2, ID<=5, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14319 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14152 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15419 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #14898, #14921, #15377, #15393, #15706, #15816 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14154 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=0) [RHS<=1]` | #14320, #14364, #14493, #14496, #15136, #15283, #15287, #15513, #15580, #15588, #15818 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15371, #15392, #15415, #15620, #15814, #15836 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14156 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #15135 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #14448, #14877, #15828, #15844 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14158 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #14161, #14324, #14328, #15697, #15698 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14163 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=1.1) [RHS<=1]` | #14329, #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14165, #14189, #14702, #15606 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14690 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14166, #14186, #14689 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14168 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14170 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.6, Si<=1.2) [RHS<=1]` | #14169, #14171, #14174, #14657, #14659, #14660, #14661, #14662, #15508 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14664 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=1]` | #14172, #14173, #14217, #14568, #14663, #14666, #14696 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14713, #14714, #14715, #14721, #15507, #15605, #15607, #15610 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14528 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #14178, #14215, #14667, #15425, #15427, #15517, #15546, #15553 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14243, #14247, #14545, #14614, #14677 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #14540, #14698, #14699, #14725, #14726, #15757, #15915 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14183 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14190, #14669, #14706, #14722, #14723, #14724, #15222, #15253, #15270, #15754, #15755, #15910, #15911, #15912, #15913 | sbilanciata × 7; condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14684 `Ca <- (Al<=0.7, ID<=4, K<=1.2, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14184, #14241, #14244, #14611, #15212, #15265 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14185 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14700 `Ca <- (Al<=0.3, ID<=7, K<=1.2, Mg<=1, Si<=0.3) [RHS<=1]` | #14187, #15224, #15266 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #14188, #14665 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14191 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #14203, #14281, #14553, #14556, #14655, #15603, #15604, #15616, #15713, #15738, #15739 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14194 `Ca <- (ID<=12, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #14292, #14300, #14639, #14641, #15547 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #14199, #15347 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #15182, #15341, #15342 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15345, #15601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15435 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14201, #15500, #15564, #15565 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14202 `Ca <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14555, #15548, #15551, #15614 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14993 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14204, #15030, #15168, #15171, #15322, #15423 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14208, #14210, #14211, #14213, #14214, #14216, #14564, #14565, #14566, #14567, #14648, #15329, #15454, #15555, #15617 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15235 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14209, #14219, #14298, #14518, #14638, #15690, #15727, #15735 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14212 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.2) [RHS<=1]` | #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14218 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #14222, #15176, #15220, #15256 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14223, #14238, #14606, #15188, #15189, #15257, #15558 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14287 `Ca <- (ID<=12, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #14224, #14286, #14498, #14559, #14585 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15192 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14226, #14583, #14598 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15258 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14232, #14235, #14589, #14597, #14602, #15195, #15205, #15261 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15259 `Ca <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #14228, #15233 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15436 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14229, #15199, #15501 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14230 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14239, #14552, #14607 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14609 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14231, #14259, #14613 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15223 `Ca <- (ID<=6, K<=1.2, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233, #15262 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15225 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14234, #14599, #15263 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14307 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Na<=0) [RHS<=1]` | #14236, #14237, #14288, #14512, #14584, #14594, #14604, #14605, #15184, #15268, #15296, #15492, #15681 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14242 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=1]` | #14240, #14249, #14608, #14612 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14586 `Ca <- (Al<=0.6, ID<=12, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #14248, #14616, #14627, #15674, #15693 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14250, #14289, #14301, #14514, #14622, #14640, #15197 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15210 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14252, #14630 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14253 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15686 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14254, #14632, #15691 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14255 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14256 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15561 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #14257, #14637 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15206 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #14258, #14600 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14262, #14412, #14476 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14460 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=1]` | #14263 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15790 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #14264, #14266, #14971 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15520 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #14269, #14397, #15297, #15781 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14271, #14408, #14409, #14411, #14537, #14539, #15334, #15348, #15428, #15505, #15562, #15576, #15663, #15772, #15782, #15787 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14527, #15338, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #15350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14295 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.2, Si<=1, Type<=0) [RHS<=1]` | #14277, #14299, #14507, #14511, #14516, #15163, #15330, #15748 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14278 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14508, #14588, #15749 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14279 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #14280, #14509, #15325, #15750 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14284 `Ca <- (ID<=12, K<=0.5, Mg<=0.4, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14282, #14283, #14285, #14510, #14513, #14519, #14610, #14620, #15720 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14619 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14291, #14570, #15328 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14293 `Ca <- (ID<=12, K<=0.3, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #15714, #15729, #15730, #15733, #15740, #15741 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14294 `Ca <- (ID<=7, K<=1.1, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14296 `Ca <- (ID<=12, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #15716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14297 `Ca <- (ID<=3, K<=0.8, Mg<=0.9, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14305 `Ca <- (ID<=12, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15723, #15724 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14358 `Ca <- (Al<=0, Ba<=1, K<=0.4, Mg<=1.1, Si<=0.9) [RHS<=1]` | #14334, #14895, #14919, #14980, #14985, #15475, #15653 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14335 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14338, #14802, #15406 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14336, #14341, #14350, #14355, #14359, #14746, #14747, #14748, #14767, #14797, #14833, #14863, #15160, #15161, #15362, #15364, #15466, #15467, #15533, #15843, #15863, #15876, #15901 | condizione ridondante × 18; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14735 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #14339, #14739, #14743, #14888, #14890, #14892, #14893, #15463, #15465 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14349 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #14340, #15462, #15794 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14343 `Ca <- (Al<=0, Ba<=1, K<=1, Mg<=0.4, Si<=0.7) [RHS<=1]` | #14344, #14979, #15471 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15148 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #14345, #14766, #14786, #14791, #15033, #15487, #15527, #15821, #15866 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14346, #14356, #14363, #15379, #15472, #15473, #15800 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14351, #14799, #14805 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14443, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14758 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14763, #14906, #15038 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14442, #14907, #15040 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15291 `Ca <- (Al<=0, K<=0, Si<=1, Type<=0) [RHS<=1]` | #14357, #14481, #14491 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14772, #15117, #15389, #15541, #15656, #15895 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15354 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #14361, #14774, #14775, #14776, #14777, #14839, #15060, #15061, #15062, #15488, #15868 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14366, #15613 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15762 `Ca <- (Al<=0.3, ID<=12, K<=0, Si<=0.2) [RHS<=1]` | #14367, #14368, #14642, #14656 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14369, #14406, #14549, #14686, #14695, #15180 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #14371, #14386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14379 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14374, #14558, #15230 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14378, #14671, #15550, #15615 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14384 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.4, Si<=1.2) [RHS<=1]` | #15172, #15216, #15575, #15675 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14388 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #15277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15785 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #14392 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15515 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #14398, #15758 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14410, #15438 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14414, #14939, #15384, #15416, #15618 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15699 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #14415, #14974, #15701 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14423, #14435, #14915, #14924, #14958 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14925 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14417, #14441, #14905, #14970 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14835 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #14418, #14912, #14931, #14942 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14419, #14932, #15479 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14420 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.2, Type<=1) [RHS<=1]` | #14421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14977 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #14422 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #14424, #14425, #14945, #14949, #14968, #15817 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15700 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=1]` | #14426, #14436, #14440, #14901, #15702 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14427, #14429, #14956, #14962 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428, #14940 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14768 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #14431 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #15622 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15380 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2, Si<=1.1) [RHS<=1]` | #14438, #14439, #14910, #14967, #15376, #15378, #15481, #15486, #15705 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14736, #14750, #14753, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15152, #15861 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14445, #14446, #14982, #14986, #15066, #15390, #15490 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14988, #14990, #15385, #15469, #15478, #15645 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15538, #15633, #15648, #15649 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15024 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14454, #14876 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15129 `Ca <- (K<=1.2, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #14455, #14861, #14869, #14870, #15007, #15008, #15009, #15010, #15130, #15710, #15711, #15789, #15874, #15887 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14457 `Ca <- (Ba<=1, Mg<=1.2, Na<=0, Si<=0.4, Type<=0) [RHS<=1]` | #14880, #15015 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14522 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #14458, #14467, #14473, #14744, #15147, #15164, #15284, #15286, #15440, #15448, #15451, #15496, #15707, #15812 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #14459 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15572 `Ca <- (K<=0.1, Mg<=1.2, Na<=0, Type<=0) [RHS<=1]` | #14462, #14734, #14879, #14916, #14943, #15016, #15021, #15085, #15090, #15092, #15096, #15098, #15383, #15417, #15704, #15802, #15835 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #14471, #14474, #14784, #15144, #15449, #15458, #15497, #15838 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14478, #14769 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14480 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=1]` | #14488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14483, #14737, #14745, #14828, #15159, #15444, #15862 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14487 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.5, Type<=3) [RHS<=1]` | #14733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15290 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #14494 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15242 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14502 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15194 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.1, Si<=0.6) [RHS<=1]` | #14506 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14535, #15599 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14542 `Ca <- (ID<=12, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #14541, #14544, #14646, #14681, #14682 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14691, #14716, #14717, #14718, #14719, #14720, #15509, #15510, #15511, #15512, #15609, #15611, #15752, #15753, #15907, #15908, #15914 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15213 `Ca <- (ID<=7, K<=1.2, Mg<=0.2, Na<=1.1, Si<=0.2) [RHS<=1]` | #14547, #15267 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14548 `Ca <- (ID<=7, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14654 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #14554, #14647, #14672, #15229, #15552, #15574, #15687 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14560 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Mg<=1.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14562 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #15721 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14572, #14576, #14591, #14618, #15183, #15219, #15326 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14573 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15722, #15732 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14574 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #14617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14575 `Ca <- (Al<=0.6, ID<=10, K<=0.1, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15718, #15726, #15728, #15734 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14580 `Ca <- (Al<=0.3, ID<=12, K<=0.3, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14582 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15204 `Ca <- (ID<=9, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #14593 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14601 `Ca <- (Al<=0.9, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=1.2) [RHS<=1]` | #15689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14621 `Ca <- (Al<=1.2, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15692, #15725 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15737 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14629 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #15680, #15684 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14649, #14917 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14694 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.2, Si<=0.3) [RHS<=1]` | #15214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15549 `Ca <- (Al<=0.6, ID<=12, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14711, #14712 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14727, #14742, #14821, #14822, #15084, #15801 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793, #15409 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #14729, #14840, #14843, #15421 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788, #15865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14887, #14889, #14894 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14781 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14741, #14867, #14884, #14976, #15031, #15065 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14764, #14770, #14771, #14790, #14798, #14832, #14834, #14914, #15075, #15118, #15119, #15381, #15387, #15388, #15402, #15644, #15657, #15896 | condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #14780 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14783, #14913, #14920, #15064, #15067, #15468, #15470, #15636 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14755, #14756, #14811, #14928, #14987, #15039 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14904 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #15480 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14815 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14761, #14908, #14927, #15891, #15900, #15905 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15589 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #14765, #14827, #15592, #15842 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15831 `Ca <- (Al<=0.4, Mg<=1, Na<=0.4, Si<=0) [RHS<=1]` | #14773, #14841, #14846, #14872, #15375 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15063, #15386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15832 `Ca <- (Al<=0.2, Mg<=1.1, Na<=0.3, Si<=0) [RHS<=1]` | #14785, #14837, #14862, #14871, #15833, #15834 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #14946, #15404 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14902, #14903, #14947, #15484 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14806 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14801, #15405 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14809 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14813, #15408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14817 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14820 `Ca <- (Al<=0.2, K<=1, Mg<=0.6, Na<=0, Si<=0.9) [RHS<=1]` | #15083 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14824 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #14957, #14978 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15414, #15418 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14842 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14844 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #15894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15116, #15655 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15845 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #14851, #14866 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15694 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #14852, #14857 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15156 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Si<=0) [RHS<=1]` | #14865 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15824 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=0.4) [RHS<=1]` | #14868, #14885 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15528 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #14873, #15124, #15867 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #15464, #15491 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14896 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=1]` | #14975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14897, #14918, #14935, #15474, #15476, #15477, #15482 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14911 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.4) [RHS<=1]` | #14929, #14973 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14923 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15803 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14933, #14955, #14964, #15807 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14936 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=1]` | #14944, #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15397 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #14937, #15639 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14950, #14954 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15806 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14952, #14953 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15483 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15811 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #14989, #15532 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15170 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #14992, #15422, #15849 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14994 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15166, #15167, #15321, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15027, #15122, #15570, #15579, #15902, #15904 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15005 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14996, #14997, #15102, #15106, #15110, #15120 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15000 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #15583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15001 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15035, #15121 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15003 `Ca <- (K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15037 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15875 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #15011, #15057, #15059, #15086, #15087, #15886 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15897, #15899 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15023 `Ca <- (K<=0.2, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15013, #15079, #15109 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15077, #15095, #15104, #15111 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15080, #15100, #15101, #15105 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15664 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15028 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15036 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15883 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #15041, #15042, #15044, #15045, #15046, #15048, #15049, #15073, #15534, #15535, #15536, #15540, #15587, #15627, #15629, #15870, #15877, #15879, #15880, #15884, #15889 | sbilanciata × 11; condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #15132 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15043, #15047, #15530, #15578, #15625, #15628, #15878 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15885 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15050 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15871 `Ca <- (Al<=0, K<=1.2, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15051, #15531 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15055 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #15054, #15631 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15634 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15058, #15082, #15646 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15068, #15091 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15069 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15093, #15094, #15621, #15651 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15081 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15076, #15641 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15647 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.1, Na<=1.2, Si<=0.7, Type<=0) [RHS<=1]` | #15078, #15113 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15115 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #15654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15128 `Ca <- (K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15873, #15903 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15134, #15585, #15586, #15623, #15624, #15626 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15145 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #15459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15173 `Ca <- (ID<=10, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=1]` | #15185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15179 `Ca <- (ID<=7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15688 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15201 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #15685 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #15244, #15742, #15747, #15751 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15306 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #15279, #15312 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15304 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15309 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #15669, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15327 `Ca <- (Al<=0.3, ID<=9, K<=0.3, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #15736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15335 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15433, #15577 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15367 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15372, #15382, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15395 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15426 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15431 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #15432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #15665, #15779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15521 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #15788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15537 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.1, Si<=0.7, Type<=0) [RHS<=1]` | #15529, #15869, #15890 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15798 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #15703, #15799 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15715 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #15717, #15731 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15756 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15909 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15797 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #15805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15859 `Ca <- (Al<=1.2, K<=0.1, Mg<=1.2, Si<=0, Type<=1) [RHS<=1]` | #15893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15881 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #15882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15916 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #15917, #15918, #16007, #16008, #16010, #16011, #16013, #16014, #16128, #16130, #16131, #16132, #16134, #16135, #16370, #16374 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16012 `Ca <- (Ba<=1, ID<=2, Mg<=0, Na<=0.1) [RHS<=0]` | #15920, #15921, #15923, #15969, #16124, #16125, #16126 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16480 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #15926, #15978, #15986, #16189 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #15973 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #15927, #15928, #15933, #15935, #15953, #15954, #15955, #16033, #16158, #16159, #16316, #16342, #16396, #16401, #16410, #16415, #16417, #16433, #16456, #16460, #16464 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16029, #16030, #16090, #16192, #16233 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #15956 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16368, #16466 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #15960 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15967 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #16441, #16468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16129 `Ca <- (Al<=0, ID<=3, Mg<=0.6, Na<=0.5) [RHS<=0]` | #15975, #16005, #16006, #16009, #16046, #16056, #16230 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #15976 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0, Si<=0.7) [RHS<=0]` | #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15979 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=0]` | #16228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15980 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.1, Si<=0.2) [RHS<=0]` | #16093, #16098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16458 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15985 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16000 `Ca <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16188 `Ca <- (Al<=0.3, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16002, #16191, #16360 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16127 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #16047 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16050 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16062, #16121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16486 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #16092 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #16133, #16402, #16450 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16148 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #16330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16223 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16149, #16150, #16155, #16225, #16237, #16279, #16338, #16494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16153, #16332 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16331 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #16154, #16160 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #16163 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #16162, #16352 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16421 `Ca <- (ID<=10, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #16167, #16199, #16208, #16333, #16344, #16346, #16367, #16386, #16389, #16439 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16168 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #16207, #16300, #16314, #16387 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16170 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #16171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16190 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16359, #16395 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16349 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16483 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #16246 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16350 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #16504 `Ba <- (Type<=12) [RHS<=3]` | #16496, #16498, #16499, #16500, #16501, #16502 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16508 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #16528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16529 `Ba <- (Al<=0, Na<=1.2, Type<=4) [RHS<=2]` | #16509, #16547, #16599, #16638, #16657, #16679 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16604 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16798 `Ba <- (Al<=0.1, K<=0.7, Na<=1.2) [RHS<=2]` | #16515, #16519, #16520, #16521, #16523, #16644, #16645, #16678, #16684, #16809, #16810 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16573 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #16522, #16571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16524, #16748 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16525, #16538, #16541, #16550, #16575, #16627, #16642, #16643, #16647, #16710, #16749, #16782, #16807, #16811 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16804, #16816 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16532 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #16546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16533 `Ba <- (Al<=0, Si<=1.2, Type<=1) [RHS<=2]` | #16774, #16793, #16826, #16829 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16534 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #16568, #16773 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16535 `Ba <- (Ca<=3, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=2]` | #16646, #16754, #16808 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16819 `Ba <- (K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16536, #16557, #16560, #16561, #16594, #16601, #16608, #16724, #16753, #16777, #16784, #16788, #16814, #16820, #16852 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16537, #16567, #16626, #16634, #16639 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16539 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #16671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16542 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #16611, #16630, #16665 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16543, #16565, #16653, #16664, #16709 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16544, #16548, #16751 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16752 `Ba <- (K<=1, Mg<=1.2, Na<=1, Si<=1.2) [RHS<=2]` | #16549, #16706, #16712, #16721, #16786 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16563, #16623, #16750, #16785 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16707 `Ba <- (K<=1.2, Na<=1, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16566, #16625 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16556, #16559, #16562, #16723, #16725, #16726 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16689 `Ba <- (Al<=0.2, K<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #16555, #16621, #16722 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16817 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16564, #16578, #16624, #16660, #16661, #16698, #16708, #16732, #16772, #16776, #16842 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569, #16631, #16714 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16570, #16702 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16716 `Ba <- (Ca<=4, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16572, #16580, #16675 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16795, #16796, #16802, #16847 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16840 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #16576, #16607, #16618, #16655, #16841 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16577, #16606, #16633, #16635, #16637, #16651, #16656, #16705, #16729, #16730, #16731, #16787 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16579, #16600, #16605, #16672, #16728, #16733, #16818 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16825 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=2]` | #16581, #16831 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16755 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=2]` | #16582, #16583, #16620, #16781 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16587, #16701, #16713 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16588, #16628, #16697, #16715 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16589 `Ba <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.7) [RHS<=2]` | #16823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592, #16771 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16593, #16598, #16636, #16659, #16662, #16719, #16720, #16746, #16756, #16764, #16767, #16769, #16790, #16791, #16792, #16830, #16851 | condizione ridondante × 11; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16741 `Ba <- (Al<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16595, #16597, #16663, #16681, #16837 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16602, #16603 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16612 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #16803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16617 `Ba <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #16839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16658 `Ba <- (Al<=0.2, K<=0.3, Si<=1.2, Type<=4) [RHS<=2]` | #16632, #16654, #16685, #16762, #16763, #16778, #16805 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16806 `Ba <- (Al<=0.2, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=2]` | #16640, #16824 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16676, #16683, #16691, #16692, #16761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16680 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16695 `Ba <- (Al<=0.2, K<=1.2, Na<=0.8, Si<=0.6) [RHS<=2]` | #16696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16797 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #16703, #16760 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16717 `Ba <- (Ca<=3, Mg<=1.2, Na<=0.2) [RHS<=2]` | #16738, #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16745 `Ba <- (ID<=12, K<=0.1, Mg<=1.2) [RHS<=2]` | #16758, #16783, #16821 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16855 `Ba <- (Al<=0.8, ID<=4, Na<=0.1) [RHS<=1]` | #16865, #16872, #16934, #17060, #17250, #17332, #17484 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17427, #17486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16860, #16883, #16899, #16939, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417, #17464, #17492 | condizione ridondante × 15 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16890, #16916, #17077 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #16863, #16864, #16866, #16929, #16951, #16960, #16981, #17053, #17058, #17065, #17188, #17232, #17235, #17247, #17274, #17305, #17340, #17384, #17392, #17394, #17543, #17546 | condizione ridondante × 15; sbilanciata × 7 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16867, #16868, #16869, #16902, #16931, #16932, #16933, #16978, #16979, #16980, #16982, #16984, #16985, #16986, #16993, #16995, #17150, #17152, #17191, #17192, #17262, #17351, #17352, #17388, #17479, #17514, #17535, #17539, #17540, #17541, #17542 | condizione ridondante × 31 |
| RHS=Ba, soglia 1 | #17156 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #16879, #16963, #16965, #16968, #17073, #17252, #17281, #17298, #17341, #17395, #17423, #17426, #17569 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16880 `Ba <- (Ca<=2, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=1]` | #16956, #17241 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #16881, #16882, #16955, #16957, #16958, #16959, #17052, #17061, #17069, #17186, #17229, #17234, #17243, #17245, #17284, #17303, #17337, #17338, #17390, #17393, #17396, #17454, #17487, #17545 | sbilanciata × 12; condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16885, #16886, #16907, #16927, #16972, #17024, #17025, #17027, #17029, #17030, #17032, #17033, #17034, #17035, #17036, #17037, #17038, #17039, #17040, #17041, #17042, #17043, #17116, #17117, #17118, #17119, #17120, #17121, #17122, #17123, #17125, #17126, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17159, #17160, #17161, #17162, #17163, #17164, #17165, #17166, #17167, #17168, #17169, #17170, #17171, #17172, #17173, #17174, #17176, #17178, #17179, #17180, #17181, #17182, #17194, #17195, #17196, #17198, #17199, #17200, #17201, #17266, #17267, #17268, #17300, #17301, #17302, #17324, #17325, #17327, #17345, #17358, #17359, #17360, #17361, #17362, #17363, #17364, #17365, #17366, #17367, #17368, #17369, #17370, #17371, #17372, #17373, #17375, #17377, #17378, #17379, #17380, #17420, #17421, #17444, #17445, #17449, #17450, #17451, #17457, #17458, #17459, #17465, #17466, #17467, #17470, #17472, #17474, #17520, #17560, #17561, #17562, #17563 | condizione ridondante × 112; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ba, soglia 1 | #17273 `Ba <- (Al<=0.2, ID<=12, K<=0.1, Type<=0) [RHS<=1]` | #16888, #17531 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16897 `Ba <- (Al<=1.2, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #17329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17453 `Ba <- (K<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16898, #16948, #17014, #17499, #17500, #17502 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16900, #16987, #16994, #17275, #17389, #17536, #17537 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #16901, #16991, #16997, #17193, #17254, #17403, #17525 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17315 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16903, #16924, #16941, #16943, #17007, #17104, #17270, #17469, #17552 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16906 `Ba <- (Ca<=2, Mg<=1.2, Na<=1, Si<=0.1) [RHS<=1]` | #17317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #16908, #17017, #17019, #17316 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16909 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #17490 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17090 `Ba <- (K<=0.4, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #17507 `Ba <- (Al<=0.3, Mg<=1, Si<=1.2, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17506 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #16914, #17112, #17113, #17209, #17357 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16915, #16944, #16973, #17004, #17145, #17213, #17215, #17318, #17589 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17006, #17011, #17020, #17044, #17314, #17320, #17557 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #16920, #17022, #17135, #17136, #17140, #17185, #17271, #17381, #17471 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17432 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #16921, #17197, #17269 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17308 `Ba <- (Al<=0.4, K<=1.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #16922, #16942, #16945, #17003, #17008, #17311, #17321, #17481, #17553, #17554 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #16930, #17055, #17255, #17258, #17522, #17538 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16935, #17239, #17242 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17221 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #16936, #17187, #17211, #17282, #17342, #17410, #17429, #17475, #17476, #17530, #17532 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17581 `Ba <- (Al<=0.8, K<=1.2, Mg<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17080, #17087, #17586, #17587, #17588 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17064, #17231 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #16952, #17237, #17286, #17391, #17526, #17544, #17547, #17548 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #16953 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #17068, #17224, #17233 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #17246, #17339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #16962, #16999, #17219, #17408, #17527, #17528, #17533, #17551 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #16967, #17059, #17072, #17230, #17285, #17455 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17348 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #16969, #17349, #17398 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #16976, #17189, #17306, #17488, #17489 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16990, #17228, #17578 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16996, #16998, #17054, #17063, #17256, #17257, #17405, #17480, #17524 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17312 `Ba <- (Al<=1.2, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17001, #17009 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17021 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #17184, #17462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17023 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1]` | #17309, #17441 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17050 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17062, #17264, #17512, #17513, #17523 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17066 `Ba <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #17238, #17244, #17304 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17485 `Ba <- (ID<=10, K<=1.2, Na<=0.8, Si<=0.4) [RHS<=1]` | #17067, #17249 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17084 `Ba <- (K<=1.2, Mg<=1, Na<=0.8, Si<=1.2, Type<=0) [RHS<=1]` | #17079, #17085, #17098, #17114 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17503 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #17082, #17218, #17331 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17419 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #17083, #17108, #17347, #17493 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17100 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.3, Na<=1, Si<=1.2, Type<=0) [RHS<=1]` | #17101, #17102 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17491 `Ba <- (Al<=0.7, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17110 `Ba <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1]` | #17205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17289 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #17146 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17147, #17206, #17207, #17353, #17508, #17517, #17564 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17148, #17272, #17478, #17534 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151, #17549 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17294 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #17214, #17319, #17440, #17442, #17496 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17382 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #17225, #17226 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #17253, #17511, #17521 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17577 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17594 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #17596, #17597, #17598, #17599, #17612, #17625, #17668, #17690, #17693, #17696, #17717, #17733, #17734, #17735, #17743, #17750, #17788, #17805, #17810, #17855, #17856, #17860, #17866, #17868, #17869, #17870, #17873, #17883 | condizione ridondante × 28 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17610, #17631, #17634, #17635, #17639, #17658, #17664, #17669, #17682, #17683, #17684, #17685, #17706, #17809, #17843, #17886, #17890 | condizione ridondante × 17 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17611, #17650, #17704, #17746, #17747, #17755, #17759, #17776 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17714, #17757, #17774 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17798 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17851 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #17637, #17638, #17659, #17660, #17661, #17662, #17663, #17673, #17674, #17675, #17676, #17677, #17698, #17699, #17700, #17701, #17737, #17738, #17739, #17740, #17789, #17790, #17791, #17792, #17793, #17794, #17795, #17799, #17800, #17801, #17802, #17811, #17812, #17813, #17814, #17815, #17845, #17846, #17847, #17878, #17880, #17881, #17884, #17885 | condizione ridondante × 44 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17879, #17888 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17665 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17666, #17667, #17670, #17672, #17689, #17692, #17694, #17695, #17730, #17731, #17732, #17786, #17787 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17713 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #17756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17744 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.2) [RHS<=0]` | #17775 | condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #17900 `Fe <- (Type<=12) [RHS<=1]` | #17892, #17894, #17896, #17897, #17898 | sbilanciata × 5 |
| RHS=Fe, soglia 1 | #17893 `Fe <- (Na<=1.2) [RHS<=1]` | #17895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18015 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #17902, #17982, #17991, #18016, #18139 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #17903, #18028, #18091, #18119, #18121 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #18018 `Fe <- (Al<=0.7, ID<=3, K<=0.7) [RHS<=0]` | #17904, #17953 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17906 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #18165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17908 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #18037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17912 `Fe <- (Al<=1.2, Na<=0.3, Si<=0.2) [RHS<=0]` | #17999, #18153 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17940 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #17914, #17927, #17944, #17945 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17915 `Fe <- (Al<=1.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #17996, #18152 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18140 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #17917, #18090, #18113 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17980, #18004, #18036 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17947 `Fe <- (Al<=0.7, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17919, #17930, #17942, #18131 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #18132 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #17920, #17929 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17943 `Fe <- (Al<=0.2, Mg<=1.2, Si<=1.2) [RHS<=0]` | #17921, #17925, #17974, #18005, #18019, #18021, #18041, #18054, #18104 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #17922, #18014, #18057, #18081, #18112 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17928 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #17941, #17946 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18038 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #17932, #17933, #17955, #17963, #17965, #17977, #17985, #18006, #18105, #18111, #18116 | condizione ridondante × 11 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17935, #17986, #18087 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948, #17988, #18056, #18059, #18069, #18138 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #17949 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17950, #18047, #18093 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #17958, #18084 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17952, #18017 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17954, #17962, #17976, #17978, #17987, #18003, #18022, #18031, #18107, #18115, #18130, #18133, #18134, #18147, #18148, #18149 | condizione ridondante × 16 |
| RHS=Fe, soglia 0 | #18144 `Fe <- (Al<=0.5, ID<=9, K<=0.7, Si<=0.7) [RHS<=0]` | #17956, #17957, #17960, #17971, #18024, #18025 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #18073 `Fe <- (Al<=0.3, ID<=12, Si<=0.4) [RHS<=0]` | #17959, #17961, #17972, #18023, #18046, #18142 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #18026 `Fe <- (Al<=0.3, ID<=9, Na<=1.2, Si<=1.2) [RHS<=0]` | #17968 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18095 `Fe <- (ID<=9, Mg<=1.2, Na<=0.8) [RHS<=0]` | #17969 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17970, #18045 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18075, #18083 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18108 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.2) [RHS<=0]` | #17989, #18013, #18097, #18106 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17992 `Fe <- (Al<=0.4, ID<=6, Mg<=1.2) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17995, #18127, #18172 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #17997, #18053 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18007 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #18070 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #18079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18011 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #18055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18012 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #18101 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18163 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #18027 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18082 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #18032, #18099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089, #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18067 `Fe <- (K<=0, Mg<=1.2, Na<=1.2) [RHS<=0]` | #18042, #18129, #18135 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18044, #18157 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18051, #18124, #18143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #18136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18118, #18120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18128 `Fe <- (Ca<=2, ID<=9, Si<=0.6, Type<=0) [RHS<=0]` | #18103, #18122, #18123, #18126, #18173 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #18181 `Type <- (K<=1.2) [RHS<=6]` | #18177, #18180 | sbilanciata × 2 |
| RHS=Type, soglia 6 | #18179 `Type <- (Ca<=12) [RHS<=6]` | #18182, #18183, #18184 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18195, #18197, #18200 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194, #18201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18203, #18204, #18207, #18213, #18216, #18221 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18297 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #18235, #18238, #18244, #18251, #18262, #18263, #18264, #18280, #18286, #18287, #18288, #18290, #18291, #18298 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18348, #18350 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18308 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #18346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18309 `Type <- (Al<=1, ID<=3, Na<=1.2) [RHS<=1]` | #18409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18431 `Type <- (Ca<=2, ID<=7, Na<=0.5) [RHS<=1]` | #18310, #18329, #18443, #18455 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18432 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #18311, #18330, #18345, #18446 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336, #18433 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18313 `Type <- (Al<=1.2, ID<=2, Na<=1.2) [RHS<=1]` | #18328, #18343 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18454 `Type <- (ID<=3, Na<=0.8, Si<=1.2) [RHS<=1]` | #18314, #18327, #18332, #18335, #18357, #18434 | sbilanciata × 6 |
| RHS=Type, soglia 1 | #18315 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #18320, #18372 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18347, #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18321, #18373, #18417, #18440 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18376 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18324 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18339, #18361, #18371, #18444 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18378 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18368, #18394, #18410, #18426, #18439 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18356 `Type <- (ID<=10, K<=0, Si<=0) [RHS<=1]` | #18338, #18369, #18397, #18413, #18453 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18340 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #18404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18428 `Type <- (Al<=0.2, Ca<=2, ID<=12, Si<=0.6) [RHS<=1]` | #18351, #18381 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18384 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #18352 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18393, #18396 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18359 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18367, #18438 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18450 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #18360, #18366, #18437, #18449 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18385 `Type <- (ID<=1, K<=1.2) [RHS<=1]` | #18364, #18406, #18420 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #18375 `Type <- (Al<=0.2, ID<=12, K<=0, Na<=0.7) [RHS<=1]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18377 `Type <- (Al<=0.1, ID<=12, K<=0, Na<=1.2) [RHS<=1]` | #18388, #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18383 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #18430 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18392, #18442 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18395 `Type <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.6) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18399 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #18402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18401 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18429, #18445 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18425 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18712 `Type <- (ID<=1, Na<=0.7, Si<=1.2) [RHS<=0]` | #18460, #18496, #18579, #18626, #18629, #18634, #18648, #18656, #18694, #18704, #18723, #18738 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18475, #18478, #18483, #18486, #18500, #18504, #18599, #18630, #18714, #18740 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18464, #18631, #18715, #18718, #18741 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #18613 `Type <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0]` | #18466, #18633, #18717, #18743 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #18523 `Type <- (ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #18467, #18607, #18686 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18468 `Type <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #18567, #18684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18516 `Type <- (Al<=0, ID<=7, K<=0, Na<=1.2) [RHS<=0]` | #18469, #18472, #18517, #18518, #18546, #18552, #18553, #18558, #18559, #18560, #18562, #18563, #18565, #18568, #18571, #18572, #18608, #18617, #18620, #18623, #18641, #18696, #18699, #18703, #18720, #18725, #18737 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Type, soglia 0 | #18505 `Type <- (ID<=8, K<=0, Si<=0) [RHS<=0]` | #18470, #18618, #18651, #18669, #18687, #18700, #18745 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471, #18484, #18501, #18594 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18632 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #18474, #18479, #18489, #18519, #18590, #18601, #18662 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #18485 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #18477, #18491, #18595 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18506 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #18480, #18481, #18488, #18522, #18527, #18531, #18532, #18537, #18566, #18574, #18576, #18586, #18587, #18588, #18619, #18658, #18671, #18672, #18675, #18676, #18688, #18702, #18746 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18492 `Type <- (ID<=3, Mg<=0, Na<=0.7, Si<=1) [RHS<=0]` | #18528, #18533, #18602 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18721 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #18494, #18547 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18495 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #18683 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18580, #18726, #18728 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18498 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18555 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18727 `Type <- (Al<=0.8, ID<=5, K<=0, Mg<=0.1) [RHS<=0]` | #18499, #18581 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #18502 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.2) [RHS<=0]` | #18508, #18582, #18625, #18693, #18729, #18733 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Type, soglia 0 | #18583 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #18503, #18732 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18719 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #18507, #18543, #18545, #18680 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18514 `Type <- (Al<=0.2, ID<=8, K<=0, Na<=0.1) [RHS<=0]` | #18584, #18585, #18643, #18644, #18645, #18646, #18654, #18655, #18670, #18681, #18682, #18685 | condizione ridondante × 12 |
| RHS=Type, soglia 0 | #18524 `Type <- (ID<=7, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #18690 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18525 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #18624, #18689 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18526 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #18691 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18530 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=0]` | #18539, #18540, #18541 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18635 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #18534, #18621, #18622, #18657, #18660, #18701, #18736 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18535 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #18609, #18614 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18561 `Type <- (Al<=0.6, ID<=12, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #18538, #18679 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18577 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #18542, #18549, #18604, #18605, #18615 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #18544 `Type <- (Al<=0.6, ID<=12, K<=0, Mg<=0, Na<=0.3) [RHS<=0]` | #18606 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18722 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #18548, #18616 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18550 `Type <- (Al<=0.6, ID<=11, K<=0, Mg<=0, Na<=0.4) [RHS<=0]` | #18677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18724 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #18554, #18556 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18564 `Type <- (Al<=0.2, ID<=7, K<=0, Na<=0.7, Si<=0.2) [RHS<=0]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18597 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18596, #18598, #18600 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18610 `Type <- (ID<=1, Mg<=1, Na<=0.7) [RHS<=0]` | #18638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18739 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #18611, #18628 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18647, #18710, #18731 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18716 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #18650, #18659 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 17894 | `Fe <- (Ca<=12) [RHS<=1]` | 2112 |
| 17895 | `Fe <- (Si<=1.2) [RHS<=1]` | 1687 |

Copertura: Cov(A→B) = 79.41%, Cov(B→A) = 100.00%; il minimo è 79.41%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 8511 regole riduce il termine quadratico di circa **4.9 volte** ((18747/8511)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4745 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_5/soglia_12/rfd_potate_glass_86_5_soglia_12.csv`
