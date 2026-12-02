# Potatura semantica delle RFD — glass_107_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_107_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 9614 |
| RFD rimosse | 9133 |
| Riduzione | 48.7% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 9614 |
| Cluster con più di una RFD | 2949 |
| Cluster da una sola RFD | 6665 |
| RFD con donor set vuoto (non fuse) | 4951 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.80x |

## Lettura del risultato

La riduzione è 48.7% (9133 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2949 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 4 regole; rappresentante scelta: #12205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11903 | `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=3]` | 5 | 358 | 0.3091 | 0.1142 | sbilanciata (somma distanze 0.3091 contro 0.2420) |
| 12155 | `Ca <- (Al<=0.4, Ba<=0, K<=0.6, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | 6 | 366 | 0.2414 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 12205 | `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | 5 | 375 | 0.2420 | 0.0000 | **rappresentante** |

La regola #12155 ha 6 attributi LHS contro 5 di #12205, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.5. Cluster di 11 regole; rappresentante scelta: #9801 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 9758 | `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | 4 | 6 | 0.8810 | 0.0000 | sbilanciata (somma distanze 0.8810 contro 0.1667) |
| 9801 | `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | 4 | 6 | 0.1667 | 0.0000 | **rappresentante** |
| 9953 | `K <- (Al<=0.6, ID<=3, Na<=0.1, Si<=1.2) [RHS<=0.5]` | 4 | 5 | 1.6667 | 0.1667 | sbilanciata (somma distanze 1.6667 contro 0.1667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #9801 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #9953 (1.6667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #12 `Na <- (Ca<=0, Mg<=1, Si<=0) [RHS<=1.2]` | #40, #77, #96, #99, #101, #149, #151, #157, #160, #181, #188, #190, #198, #279, #291 | condizione ridondante × 15 |
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #98 `Na <- (Ca<=0, ID<=1, Mg<=0) [RHS<=1.2]` | #20, #31, #91, #145, #162, #227, #228, #248 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #258 `Na <- (Al<=0.1, Ca<=4, ID<=3, K<=0) [RHS<=1.2]` | #22, #23 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #93 `Na <- (Ca<=3, ID<=2, K<=0, Mg<=0) [RHS<=1.2]` | #24, #25, #32, #95 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #26, #27, #78, #82, #104, #155, #287 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #62 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #28, #58 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #206, #260, #281 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130, #235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #94, #110, #121, #133, #236 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #134, #246 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #38 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #55, #117, #128, #245 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #41, #47, #113, #122, #244, #278 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #42 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #80 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #240 `Na <- (Al<=0.2, ID<=3, K<=0, Si<=0.9) [RHS<=1.2]` | #45, #109, #242, #256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #46, #277 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #61, #126, #200, #209, #210, #214 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #293 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #208 `Na <- (Al<=0.2, Ca<=2, ID<=2, Mg<=1.2, Si<=1) [RHS<=1.2]` | #79 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #105, #230, #233 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #290 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #107, #119 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #141, #282 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #168, #267, #269 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #148 `Na <- (K<=0, Mg<=0.5, Si<=0.1, Type<=0) [RHS<=1.2]` | #276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #169 `Na <- (Al<=0, Mg<=0.1, Si<=0.6, Type<=1) [RHS<=1.2]` | #288 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #273 `Na <- (Al<=0, K<=0.1, Si<=0.4, Type<=1) [RHS<=1.2]` | #193, #286 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #259, #280 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #294 `Na <- (ID<=12, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #297, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #299, #354, #355, #356, #373, #399 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #341, #374, #384 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #301 `Na <- (Al<=1.2, Ca<=0, K<=0, Si<=0) [RHS<=1.1]` | #324, #353, #385, #391, #407, #408 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #304, #311, #314, #315, #318, #326, #336, #386, #396 | condizione ridondante × 9 |
| RHS=Na, soglia 1.1 | #305 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #343, #344, #376, #377, #379, #381 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #342, #378 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #310 `Na <- (ID<=5, Si<=0) [RHS<=1.1]` | #316, #321, #327, #329, #332, #362, #366, #389, #398, #402 | condizione ridondante × 10 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #365 `Na <- (Al<=0.1, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #371, #404 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #368 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #403, #405 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1 | #427 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #410, #415, #424, #444 | condizione ridondante × 4 |
| RHS=Na, soglia 1 | #411 `Na <- (Al<=0.2, ID<=12, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=1]` | #432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #430, #435, #447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #418, #434, #453 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1 | #425 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #439, #443, #449, #452, #455 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #463 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #470, #515, #516 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #501 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #469, #474, #494, #496, #497 | condizione ridondante × 5 |
| RHS=Na, soglia 0.9 | #471 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #495 `Na <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.1) [RHS<=0.9]` | #478, #498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #500 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #484 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #520 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=0.8]` | #522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #524 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #521, #534, #549 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #528 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #558, #562 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #530 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #586 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #569, #578 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #753, #754 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #710 `Mg <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.1, Type<=5) [RHS<=1.2]` | #741, #744, #745, #775, #796 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #712 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.2]` | #794 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #714, #729, #731, #793, #801 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #715 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.2]` | #756, #757 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #723 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #734 `Mg <- (Al<=0, Ca<=2, K<=0.3, Na<=0.7, Si<=0.1) [RHS<=1.2]` | #781, #785, #786, #804 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #739 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #792 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #800 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #742 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #768, #778 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #797 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1.2]` | #755, #758, #759 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #766 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #767, #769 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #774 `Mg <- (Al<=0.8, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=0) [RHS<=1.2]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #776 `Mg <- (Al<=0.1, Ca<=3, K<=0.1, Na<=0.7, Si<=0, Type<=2) [RHS<=1.2]` | #787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #777 `Mg <- (Al<=0.9, Ca<=1, K<=0.3, Na<=0.1, Si<=0, Type<=2) [RHS<=1.2]` | #803 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #798 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.2, Na<=0.5, Si<=0.4) [RHS<=1.2]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #813 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1.1]` | #814, #834, #835, #895 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #816 `Mg <- (ID<=2, Si<=0) [RHS<=1.1]` | #845, #877, #893, #917 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #824 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #836, #839, #851, #873 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #829 `Mg <- (Al<=0.5, Ca<=1, ID<=12, Na<=1.2, Si<=0) [RHS<=1.1]` | #900, #901 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #832 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #830 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #918 `Mg <- (ID<=2, Na<=0.2, Si<=0.5) [RHS<=1.1]` | #833, #863, #867, #902 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #876 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #840, #892, #916 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #846 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #894 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860, #906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #869 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #879, #881, #883 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #870 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Type<=4) [RHS<=1.1]` | #878 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1009 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #922 `Mg <- (Al<=0.8, Ba<=0, Ca<=1, Na<=1, Si<=0, Type<=0) [RHS<=1]` | #923, #1072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #954 `Mg <- (Al<=0.8, Ca<=0, ID<=12, Na<=0.6, Si<=0.6) [RHS<=1]` | #924, #925, #956, #958, #990, #1041, #1062, #1068, #1069, #1120 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #927, #929, #945, #965, #969, #974, #985, #992, #1030, #1053, #1073, #1101, #1102, #1115 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #930 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #967, #1017, #1021, #1025, #1055, #1056, #1078, #1079, #1080 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #936 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #938, #981, #1010, #1027, #1028, #1045, #1048, #1051, #1060 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #975 `Mg <- (Al<=0.9, Ca<=0, K<=0.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #1044, #1047, #1050, #1052 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #986, #991 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1064 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #1000 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1011 `Mg <- (Ba<=0, Ca<=0, K<=0.2, Na<=0.2, Si<=0.5, Type<=4) [RHS<=1]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1015 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1034 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2) [RHS<=1]` | #1035, #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #1067 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #1111 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1322 `Mg <- (Ca<=1, ID<=12, Na<=0.3, Si<=0) [RHS<=0.9]` | #1122, #1157, #1211, #1212, #1214, #1267, #1268, #1269, #1298, #1302, #1303, #1306, #1307, #1310, #1338, #1381, #1392 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1347 `Mg <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #1125, #1132, #1160, #1166, #1232, #1289, #1375, #1382, #1383 | condizione ridondante × 9 |
| RHS=Mg, soglia 0.9 | #1126 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Na<=1.2, Si<=0, Type<=0) [RHS<=0.9]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1128 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #1204, #1205 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1133 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #1233, #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1134 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1182 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1137, #1139, #1240 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1187 `Mg <- (Al<=0.5, Ca<=0, ID<=12, K<=0.1, Na<=0.5) [RHS<=0.9]` | #1141, #1142, #1143, #1144, #1159, #1170, #1171, #1172, #1173, #1225, #1226, #1227, #1228, #1229, #1230, #1291, #1292, #1293, #1294, #1295, #1299, #1327, #1328, #1329, #1435 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.9 | #1357 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1148, #1259, #1266, #1373 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1184, #1192 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1188 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1189 `Mg <- (Al<=0, Ca<=1, ID<=12, K<=0.3, Na<=1.2) [RHS<=0.9]` | #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1203 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1206 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1420 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1215, #1311, #1403 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1398 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1217, #1319, #1423 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1218 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #1312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1339 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1219, #1220, #1324 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1314 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1223, #1271, #1300, #1315 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270, #1318, #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1316 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1413 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1444, #1518, #1566, #1575, #1590, #1596, #1654, #1655 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1511, #1634 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1462 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #1484, #1492, #1495, #1512, #1591, #1595, #1630 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #1465 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1493, #1516 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1466 `Mg <- (Al<=0.1, ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #1496 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1467, #1623 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1576 `Mg <- (Ca<=0, ID<=7, Na<=0.6, Si<=0.2) [RHS<=0.8]` | #1468, #1469, #1471, #1472, #1473, #1475, #1476, #1477, #1478, #1481, #1486, #1497, #1523, #1524, #1525, #1526, #1528, #1529, #1556, #1563, #1564, #1578, #1579, #1580, #1581, #1582, #1584, #1585, #1586, #1588 | condizione ridondante × 30 |
| RHS=Mg, soglia 0.8 | #1508 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1474 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1656 `Mg <- (Al<=0.1, ID<=1, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #1489 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1569 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #1626, #1639, #1642, #1643 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1793 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #1666, #1677, #1679, #1681, #1685, #1688, #1689, #1718, #1722, #1723, #1733, #1734, #1737, #1749, #1750, #1751, #1752, #1753, #1754 | condizione ridondante × 19 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1696, #1703 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1758 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #1672, #1748 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1771 `Mg <- (Al<=0.1, ID<=1, K<=0.1, Si<=0.9) [RHS<=0.7]` | #1698 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1772 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #1710, #1782 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711, #1784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1717 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #1787 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1740 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1755, #1779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1785 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.6 | #1887 `Mg <- (Ca<=0, ID<=7, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #1806, #1810, #1831, #1832, #1834, #1835 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1966 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #1895, #1915, #1948, #1951, #2015 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #1965 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #1900, #1902, #1905, #1941, #1945, #1950 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #2061 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #1916, #1923, #1952, #1953, #1954, #1956, #1957, #1958, #1969, #1985, #1988, #1996, #1999, #2001, #2002, #2004, #2006, #2007, #2008, #2009, #2010, #2011, #2012, #2013, #2028, #2033, #2038, #2046, #2047, #2067 | condizione ridondante × 30 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2023 `Mg <- (Al<=0.2, ID<=1, K<=0, Si<=1.2) [RHS<=0.5]` | #1936, #1944, #1949, #2026 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1947, #2055 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2082 `Mg <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.3) [RHS<=0.4]` | #2070, #2072, #2083, #2122 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2108 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2100, #2109 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2110 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2148 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #2131, #2138, #2150, #2175, #2176, #2226, #2228 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2154 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #2132, #2191 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2171, #2214 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2196 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2218 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2160, #2211, #2231 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #2165 `Mg <- (Fe<=0, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #2183 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2213 `Mg <- (Al<=0.1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #2170, #2203 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2193 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #2215, #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2200 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2204 `Mg <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0.3]` | #2205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2287 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #2232, #2235, #2259, #2288 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2233 `Mg <- (Al<=0.4, Ba<=0, ID<=1, K<=0.4, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2254 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #2248 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2263 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2264, #2297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2302 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #2265, #2300 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2511 `Al <- (Ba<=0, Ca<=0, Si<=0.4, Type<=1) [RHS<=1.2]` | #2410, #2463 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2429 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2411, #2425, #2458, #2488, #2492 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2443 `Al <- (Ca<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #2414, #2460 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2418 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #2461 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2419 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #2453 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2502 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2504 `Al <- (Ca<=3, ID<=4, Na<=0.3, Type<=1) [RHS<=1.2]` | #2422, #2470 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2508, #2510, #2512 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2464, #2469, #2503, #2514 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2515 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2427, #2471, #2473, #2499, #2509 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2428 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2430, #2462, #2490 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2444, #2445, #2457, #2459, #2489 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2466, #2493, #2527 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2440 `Al <- (Ba<=1, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #2434, #2436 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2480 `Al <- (Ca<=3, Na<=0.1, Type<=0) [RHS<=1.2]` | #2437, #2468, #2533 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2446 `Al <- (Ca<=0, Mg<=1.2, Na<=0.2, Si<=1.2) [RHS<=1.2]` | #2491, #2498, #2516 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2485, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2474, #2484, #2506, #2532 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2517, #2519 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2648, #2682, #2695 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2698 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #2536, #2582, #2621, #2647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2600 `Al <- (Ca<=0, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2537, #2541, #2545, #2547, #2551 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2538, #2544 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2711 `Al <- (Ba<=0, Ca<=1, K<=0.1, Na<=1, Si<=0.3) [RHS<=1.1]` | #2540, #2717 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2583 `Al <- (Ca<=0, Mg<=1.2, Na<=0.3, Type<=1) [RHS<=1.1]` | #2542, #2587, #2620, #2675 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2617 `Al <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3, Type<=1) [RHS<=1.1]` | #2548, #2550, #2618 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2575 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2549, #2569, #2593, #2603 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2601, #2623, #2718 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667, #2724 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2555 `Al <- (ID<=8, Si<=0.1) [RHS<=1.1]` | #2680 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2556 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2668, #2669, #2690 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2568, #2628, #2673, #2692, #2700, #2703, #2710 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2651 `Al <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=1.1]` | #2561, #2726 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2657 `Al <- (Ca<=1, ID<=12, K<=0.4, Si<=0.6) [RHS<=1.1]` | #2562, #2607, #2653, #2655, #2670, #2671, #2719 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2694 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2564, #2574, #2590, #2627, #2663, #2666, #2696 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2565, #2616, #2630, #2645 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2566, #2709, #2723, #2727 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2728 `Al <- (ID<=7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2567, #2646, #2652, #2683 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2570, #2571, #2677, #2678, #2679 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2659 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2661, #2737 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2576 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #2578, #2613 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2612, #2640, #2681, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2580 `Al <- (ID<=12, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2631, #2632, #2699 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581, #2697, #2730 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2585 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2589 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #2597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2605, #2684 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2608 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2611 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #2733, #2735 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2615 `Al <- (Ba<=0, Ca<=0, K<=0.4, Si<=0.3) [RHS<=1.1]` | #2622, #2713 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2629 `Al <- (Ba<=0, ID<=12, K<=1.2, Mg<=0, Na<=0.3) [RHS<=1.1]` | #2644, #2706 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2660 `Al <- (Ca<=0, Na<=0.3, Type<=0) [RHS<=1.1]` | #2641 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2968 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #2739, #2793, #2822, #2831, #2853, #2893, #2952, #2958, #2959, #2972, #2985, #3000 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Al, soglia 1 | #2967 `Al <- (Ca<=2, ID<=3, Si<=0.4, Type<=1) [RHS<=1]` | #2740, #2794, #2860, #2861, #2984, #3001 | sbilanciata × 6 |
| RHS=Al, soglia 1 | #2986 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2741, #2838, #2894 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2868, #2927, #2941, #3006 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2859, #2926, #2940 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745, #2884, #2890, #2938 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2928 `Al <- (Na<=0.1, Si<=0) [RHS<=1]` | #2746, #2780, #2813, #2828, #2989, #2993 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2805, #2845, #2852, #2858, #2947, #2949 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2830, #2902, #2910 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2824 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #2750, #2751, #2872, #2929, #2930 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2752, #2803, #2809, #2846, #2848, #2901, #2933, #2956, #2957, #2978, #2981, #3017 | condizione ridondante × 12 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2946 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2756 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2936 `Al <- (ID<=8, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2757, #2889, #2917, #2970, #3022 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2758, #2760, #2883, #2885, #3019 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2777 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2906 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #2764, #2787, #2878, #2904, #2909, #2979, #3014 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2766 `Al <- (Ca<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2769, #2773, #2818 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #2923 `Al <- (K<=0.5, Si<=0, Type<=0) [RHS<=1]` | #2768, #2786, #2820, #2982 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2811 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #2772, #2821, #2888 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2774 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2873, #2990 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2829 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #2779 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2784 `Al <- (Ca<=1, K<=0.5, Mg<=0, Na<=0.2) [RHS<=1]` | #2931 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2785 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.1) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2799, #2857, #2865, #2866, #2922 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2791 `Al <- (Ca<=1, ID<=12, K<=0, Si<=0.6) [RHS<=1]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792, #2823 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2795 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #3002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2844, #2855, #2897, #2919, #2950, #3003 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2797, #3005 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2864 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2800 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #2856, #2899, #2921, #2951 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2836, #2867, #2882, #2997 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2806 `Al <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #2854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2851 `Al <- (Ba<=1, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2807, #2948 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2810 `Al <- (Ba<=0, K<=0.1, Na<=0, Type<=4) [RHS<=1]` | #2903 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2999 `Al <- (Ca<=2, Na<=0, Si<=0.2) [RHS<=1]` | #2826 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2832 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #2895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3010 `Al <- (Ba<=1, ID<=7, Na<=0.6, Si<=0.4) [RHS<=1]` | #2833, #2840, #2963, #3009 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2961 `Al <- (ID<=6, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=1]` | #2834, #2964 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2849 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.2, Type<=4) [RHS<=1]` | #2850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2954, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2898 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #2896, #2920 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2907 `Al <- (Ca<=0, Mg<=0, Na<=0.3) [RHS<=1]` | #2943, #2944, #2953, #2955, #3025 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2911 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Type<=4) [RHS<=1]` | #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2925 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.3, Si<=1) [RHS<=1]` | #2939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004, #3023 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2962 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #3007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3396 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3028, #3188, #3253 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3403 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3029, #3066, #3171, #3272, #3379 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3333, #3340 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3334 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3033, #3189 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3034 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3035, #3113, #3204 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3125 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #3036, #3037, #3042, #3177, #3224, #3284, #3285, #3318, #3346, #3349, #3441, #3445 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3193, #3237, #3243, #3338 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3071, #3077, #3083, #3084, #3089, #3102, #3104, #3148, #3150, #3156, #3160, #3215, #3228, #3280, #3309, #3341, #3367, #3368, #3388, #3392, #3394, #3410, #3412, #3415 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3045 `Al <- (Ca<=2, ID<=10, K<=0.7, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3046, #3061, #3112 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3048 `Al <- (Ca<=2, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3047, #3060, #3114, #3115 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3283 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3080, #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3161 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #3051 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3348, #3422, #3444 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3054 `Al <- (ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #3142, #3202, #3203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3198 `Al <- (Ba<=0, ID<=8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3063 `Al <- (ID<=2, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3164 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3064 `Al <- (ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=0.9]` | #3166, #3172 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3065, #3069, #3070, #3120, #3123, #3124, #3159, #3299, #3305, #3378 | condizione ridondante × 10 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3075 `Al <- (Ca<=1, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3086, #3207 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3223 `Al <- (Ca<=0, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3076, #3079, #3363, #3435 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3082 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3107 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3090 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #3439 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3091, #3092, #3093, #3094, #3099, #3134, #3135, #3136, #3137, #3138, #3219, #3229, #3324, #3381, #3382, #3386 | condizione ridondante × 16 |
| RHS=Al, soglia 0.9 | #3095 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.9]` | #3098, #3389 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3096, #3139, #3140, #3288, #3323, #3387 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3406 `Al <- (Ca<=1, Si<=0, Type<=0) [RHS<=0.9]` | #3097, #3119, #3155, #3209, #3297, #3352, #3383 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #3106 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3281 `Al <- (K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.9]` | #3110 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3216, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3121 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3344, #3347, #3408, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3358 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3131, #3360, #3418 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3212, #3214 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3157 `Al <- (Ca<=1, K<=0, Mg<=1.2, Si<=0.2) [RHS<=0.9]` | #3221, #3438 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3165 `Al <- (ID<=7, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3167 `Al <- (ID<=6, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3170 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3268, #3271, #3275 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3175, #3197, #3270, #3276, #3315, #3317 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3178 `Al <- (Ca<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3179 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3180 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0, Na<=0.3) [RHS<=0.9]` | #3199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3183 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3185, #3191, #3265, #3337, #3339 | sbilanciata × 5 |
| RHS=Al, soglia 0.9 | #3184 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3194 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3195, #3267 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3328 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3231, #3327, #3404, #3419, #3420 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3239, #3332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3240, #3356 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3290, #3295 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3311, #3312, #3314 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3264 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #3277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3316 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3278 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3304, #3306, #3380 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326, #3371 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3357, #3359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3446 `Al <- (ID<=12, Mg<=0.1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3450, #3453, #3535, #3558, #3576, #3587, #3589 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3451, #3505, #3508, #3521, #3539, #3547, #3550, #3552, #3570, #3571, #3572, #3573, #3574, #3575, #3577, #3580, #3583, #3588, #3609, #3610, #3611, #3623, #3631, #3634, #3635, #3639, #3640, #3641, #3646, #3647, #3648, #3649, #3650, #3651, #3652, #3653, #3654, #3674, #3675, #3678, #3679, #3680, #3681, #3685, #3698, #3715, #3749, #3753 | condizione ridondante × 48 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3459, #3460, #3461, #3462, #3463, #3467, #3469, #3470, #3473, #3503, #3537, #3538, #3600, #3619, #3636, #3657, #3660, #3665, #3712, #3713, #3714, #3735, #3739, #3754 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 10 |
| RHS=Al, soglia 0.8 | #3597 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3465, #3466, #3472, #3474, #3522, #3523, #3578, #3579, #3582, #3598, #3616, #3617, #3620, #3747 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3493, #3599, #3711, #3726 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3618 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #3476, #3536, #3563, #3659, #3684 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3664 `Al <- (ID<=1, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3478 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3498, #3696 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3487, #3488, #3496, #3562, #3723 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3490, #3497, #3560 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3499 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3501, #3731 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3500 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3704, #3706, #3707, #3709, #3730 | sbilanciata × 5 |
| RHS=Al, soglia 0.8 | #3506 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #3584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3507 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #3645 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3509 `Al <- (Ca<=2, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3510, #3525, #3526, #3591, #3592 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3512 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #3528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3513 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #3515, #3531, #3593, #3595 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3530 `Al <- (ID<=9, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #3514, #3516, #3532, #3533, #3594, #3596 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3566 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3517, #3642, #3746 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3520 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3524, #3699, #3700, #3710, #3721, #3722 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3549 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #3750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3555 `Al <- (Ca<=0, Mg<=1.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3740, #3741 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606, #3608 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3602 `Al <- (Ba<=0, ID<=12, K<=0.7, Mg<=0, Na<=0.3) [RHS<=0.8]` | #3603, #3605, #3719, #3729 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3627 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3701 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3666 `Al <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3629, #3656, #3736 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3737 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3630, #3637, #3662 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3728 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3672 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3695 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #3682, #3686 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3724 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.8]` | #3727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3768 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0) [RHS<=0.7]` | #3759, #3781, #3798, #3799, #3800, #3802, #3837, #3838, #3839, #3927, #3931, #3946, #3947, #3951, #3986, #4007, #4017, #4064 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #4021 `Al <- (ID<=3, K<=1.2, Na<=0) [RHS<=0.7]` | #3761, #3762, #3812, #3898, #3954, #3956, #3984, #3985, #4005, #4006, #4008, #4009, #4010, #4092, #4093 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #4077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3904 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #3793, #3809, #3821, #3856, #3857, #3866 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3906 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3795, #3859, #3860, #3861 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3890 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3805, #3970 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3807 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.7]` | #3808, #3820 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3813, #3882, #3941, #3988, #4034 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4071 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #3814, #3895, #3908, #4075 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3815, #3843, #3876, #3880, #3896, #3897, #3910, #3939, #3953, #3955, #3999, #4032, #4033, #4035, #4036, #4074, #4076 | condizione ridondante × 17 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3893, #3923, #4078 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3826, #3980, #4004, #4029, #4043, #4047, #4051, #4086, #4087 | sbilanciata × 7; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4049 `Al <- (ID<=10, K<=1.2, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3825, #4089, #4090 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #4048, #4091 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4038, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3833 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #4040, #4044, #4088 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3844, #3883, #3938, #4031 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3917 `Al <- (Ba<=0, ID<=3, Mg<=0, Na<=0.2, Si<=1.2) [RHS<=0.7]` | #3854, #3863, #3868, #3929, #4011, #4013, #4014, #4016 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3864 `Al <- (Ba<=0, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.7]` | #3865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3869 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3878 `Al <- (ID<=8, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4056 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4042 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3884 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3905, #3912, #3922, #3971, #3975 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3972 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3894, #3903, #3925, #3974 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4053 `Al <- (ID<=1, K<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3907, #3964 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3987 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.7]` | #3948, #3949 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4003 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #3952, #3990, #3994 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3957 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #3992, #4060 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3989 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #3993, #4050 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4041 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #3996 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3997 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4012 `Al <- (Ba<=0, ID<=12, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #4058 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4015 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #4055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4101, #4109 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4160 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0) [RHS<=0.6]` | #4104, #4105, #4124, #4162, #4165, #4177, #4216, #4217, #4218, #4220, #4225, #4226, #4242, #4373, #4401, #4443, #4454 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #4163 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4106, #4107, #4110 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4257 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #4116, #4117, #4125, #4128, #4130, #4134, #4157, #4167, #4172, #4179, #4180, #4188, #4189, #4193, #4195, #4196, #4200, #4201, #4214, #4215, #4222, #4264, #4290, #4295, #4299, #4307, #4308, #4323, #4334, #4342, #4345, #4346, #4390, #4392, #4393, #4398, #4435, #4457 | condizione ridondante × 38 |
| RHS=Al, soglia 0.6 | #4260 `Al <- (ID<=2, K<=1.2, Na<=0) [RHS<=0.6]` | #4118, #4119, #4126, #4285, #4375, #4376, #4377, #4378, #4379, #4380, #4464 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129, #4159 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4190, #4317, #4322, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4138, #4139, #4155, #4198, #4199, #4202, #4213, #4289, #4297, #4306, #4381, #4405, #4406, #4429, #4439 | condizione ridondante × 15 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413, #4417, #4418 | sbilanciata × 4 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408, #4436 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4169 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4399, #4427, #4469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4181, #4183, #4304, #4310, #4315, #4316 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4184 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #4187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4186, #4366, #4367, #4440 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4296 `Al <- (ID<=1, K<=0.4, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4197 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4232 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #4238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4233 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4239, #4267, #4268 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4437 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #4234, #4240 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4245 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0, Na<=0.3) [RHS<=0.6]` | #4236, #4241, #4249, #4253, #4270, #4340, #4341, #4347, #4349, #4350, #4353, #4354, #4371, #4372, #4432, #4459, #4461, #4462, #4463 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4237 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4266, #4344 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4246, #4294, #4309, #4382, #4448, #4472 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4247 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4363, #4426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4446, #4447 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4352 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4303, #4335, #4338, #4339, #4458, #4460 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4305 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4337 `Al <- (Ba<=0, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4355 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4362, #4370, #4420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4396 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.6]` | #4402, #4441, #4470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4590 `Al <- (Ba<=0, Mg<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.5]` | #4480, #4481, #4482, #4483, #4484, #4486, #4487, #4502, #4591, #4592, #4593, #4596, #4598, #4599, #4603, #4607, #4608 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.5 | #4597 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4488 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4620 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #4493, #4494, #4509, #4515, #4551, #4561, #4562, #4563, #4570, #4572, #4573, #4575, #4577, #4578, #4580, #4581, #4588, #4616, #4619, #4621, #4623, #4636, #4639, #4644, #4645, #4646, #4647, #4648, #4649, #4650, #4652, #4653, #4656, #4658, #4659, #4661, #4666, #4667, #4668, #4675, #4676, #4678, #4681, #4685, #4689, #4690, #4701, #4714, #4716, #4717, #4718, #4720, #4735, #4757, #4762, #4764, #4765, #4768, #4769, #4787, #4788, #4789 | condizione ridondante × 61; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4774 `Al <- (Ca<=0, ID<=6, Na<=0) [RHS<=0.5]` | #4495, #4496, #4497, #4503, #4504, #4505, #4507, #4508, #4513, #4514, #4724, #4725, #4775 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4731 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4528 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #4719, #4728, #4736 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4531 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4613, #4702, #4708, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #4742 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #4670, #4693 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4680 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=0.5]` | #4684, #4786 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4733, #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4741 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #4760, #4777 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4799, #4821, #4846, #4850, #4854, #4881, #4885, #4888, #4889, #4891, #4892, #4898, #4905, #4906, #4914, #4916, #4917, #4929, #4930, #4933, #4939, #4955, #4959 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 9 |
| RHS=Al, soglia 0.4 | #4815 `Al <- (Ba<=0, ID<=2, Mg<=0, Na<=0.2) [RHS<=0.4]` | #4851 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4844 `Al <- (K<=0, Mg<=0, Na<=0.1, Si<=0) [RHS<=0.4]` | #4836, #4839, #4958 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4964 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #4972, #4976, #4999, #5002, #5004, #5005, #5006, #5010, #5015, #5033 | a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Al, soglia 0.2 | #5057 `Al <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #5073, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5126 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5227 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5335 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #5129, #5381 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5302 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5131, #5248, #5470 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5201 `Si <- (Al<=1.1, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5134, #5304 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5332 `Si <- (Ca<=0, Mg<=0.9, Na<=0.1) [RHS<=1.2]` | #5133, #5192, #5195, #5209, #5210, #5250, #5252, #5253, #5254, #5300, #5372, #5373, #5374, #5375, #5376, #5379, #5382, #5383, #5390, #5420, #5422, #5509, #5541 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5301 `Si <- (ID<=4, K<=0.5, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5135, #5197, #5305, #5360, #5391, #5397, #5526 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5247, #5337, #5395 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5310 `Si <- (Al<=0.1, Ca<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5138, #5142 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5203 `Si <- (Al<=0, ID<=4, Mg<=0.5, Na<=1.2) [RHS<=1.2]` | #5141, #5145, #5204, #5205, #5269, #5278, #5466, #5512, #5513 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5358 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Na<=1.2) [RHS<=1.2]` | #5147, #5149, #5159 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5152, #5324, #5343, #5359, #5363, #5366 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5190 `Si <- (Ca<=3, ID<=2, K<=0, Mg<=0.4) [RHS<=1.2]` | #5150, #5194, #5308, #5367 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5488 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #5151, #5287, #5446, #5448, #5463 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5172 `Si <- (Ba<=2, Ca<=0, ID<=1, Mg<=0) [RHS<=1.2]` | #5153, #5173, #5193, #5242, #5243, #5482, #5483, #5484, #5485 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5154 `Si <- (Al<=0.3, Ca<=1, ID<=10, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531, #5533 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160, #5265 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5540 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #5162, #5276, #5334, #5338, #5465, #5486, #5491, #5527 | condizione ridondante × 8 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5170, #5171, #5436, #5476 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5371 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.2]` | #5174, #5377 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5431 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #5179, #5184, #5378, #5456 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5317, #5362 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5199 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5524 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5393, #5400 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5211, #5266, #5270, #5386 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5387 `Si <- (K<=0, Mg<=0.1, Na<=0.2, Type<=4) [RHS<=1.2]` | #5214, #5264 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5414 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #5220, #5401 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5222 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.5, Type<=1) [RHS<=1.2]` | #5223, #5224 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5354 `Si <- (K<=0, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5234, #5240, #5481 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5392 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5237, #5449 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5398 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5239, #5438, #5440 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5520 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5468, #5469 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5255 `Si <- (Ba<=0, Ca<=2, Fe<=0, ID<=12, Na<=0) [RHS<=1.2]` | #5350, #5442, #5542, #5543 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5257 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5258 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5262 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=1.2]` | #5268, #5413 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5267, #5336 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5508 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #5280, #5510, #5516, #5534 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5489 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #5286, #5447, #5464 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5471 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5296 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5518 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5437 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #5323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5325 `Si <- (Al<=0.7, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1.2]` | #5388, #5450 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5341 `Si <- (Al<=0.2, Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5345 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5365, #5445, #5461 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5368 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0, Na<=0.5) [RHS<=1.2]` | #5507 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5384 `Si <- (K<=0.1, Mg<=1.2, Na<=0, Type<=3) [RHS<=1.2]` | #5474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5385 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5411 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5405, #5407, #5477 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5517 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5730 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #5546, #5608, #5622, #5623, #5628, #5684, #5685, #5689, #5738, #5763, #5806 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5807 `Si <- (Al<=0.2, Mg<=1.2, Na<=0, Type<=3) [RHS<=1.1]` | #5553 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725, #5761 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5856 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #5566, #5568, #5573, #5576, #5583, #5585, #5586, #5632, #5633, #5647, #5691, #5694, #5697, #5700, #5702, #5821, #5823, #5825 | condizione ridondante × 18 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5569 `Si <- (Al<=0.2, Ba<=2, ID<=12, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.1]` | #5588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5596 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5570 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5641 `Si <- (Ca<=0, Mg<=0.7, Na<=0.1) [RHS<=1.1]` | #5571, #5578, #5636, #5648, #5649, #5693, #5695, #5699, #5701, #5704, #5822, #5824, #5827 | condizione ridondante × 13 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5590, #5593, #5732, #5743 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5600 `Si <- (ID<=2, K<=1.2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5579, #5580, #5601, #5737 | sbilanciata × 4 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5736 `Si <- (Al<=1.2, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5582, #5624 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5598, #5688, #5733, #5741, #5748, #5838 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5589 `Si <- (ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.1]` | #5683, #5828 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5646 `Si <- (Al<=0.6, K<=0, Na<=0, Type<=1) [RHS<=1.1]` | #5602 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5767 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #5606 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5616 `Si <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #5619, #5687 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #5808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5629 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5802 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5634 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #5638, #5715 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5847 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5817 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #5642, #5829 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5696 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0, Type<=1) [RHS<=1.1]` | #5644, #5703, #5716 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5658 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5663 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.1]` | #5675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5852 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5670, #5708, #5711, #5721, #5750 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5749, #5818 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5690 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5791 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5758 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5698 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5706 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=4) [RHS<=1.1]` | #5846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5718 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5710 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #5726 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5799 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5713 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5714 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #5759 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5717 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5803 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5723, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5731 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.2) [RHS<=1.1]` | #5819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5826 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5745, #5777, #5796, #5797, #5836 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5753 `Si <- (Al<=0.2, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5815 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5775 `Si <- (Al<=0.7, Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1.1]` | #5814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5809 `Si <- (Al<=0.3, Ca<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5792, #5834, #5835 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5843 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6119, #6168, #6169 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5941 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #5859, #5937, #5988, #5989, #5990, #6013, #6038, #6079, #6188, #6194, #6195, #6196, #6223 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5860 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #6135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6282 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #5861, #5871, #5890, #5892, #5896, #5982, #5996, #5998, #6084, #6087, #6089, #6093, #6175, #6177, #6186, #6206, #6207, #6210, #6228, #6232, #6259, #6264 | condizione ridondante × 22 |
| RHS=Si, soglia 1 | #5995 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #5866, #6134, #6153 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5867 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5870 `Si <- (Al<=0.2, Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5917, #6014, #6253 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6000 `Si <- (Ca<=0, Mg<=0.7, Na<=0) [RHS<=1]` | #5873, #5875, #5877, #5891, #5994, #6001, #6002, #6069, #6070, #6071, #6072, #6073, #6074, #6075, #6076, #6078, #6095, #6142, #6143, #6166, #6239, #6240, #6242, #6243, #6244, #6245, #6247, #6248, #6249, #6250, #6251 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5878 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #5876, #5918, #5919, #6018, #6054 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6006 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5882, #6184 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6097 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #5884, #6005, #6183 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5920 `Si <- (ID<=3, K<=0.4, Mg<=0, Na<=0.6) [RHS<=1]` | #5885, #5888 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5886 `Si <- (ID<=3, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #6008, #6182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5887 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5889 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #6007, #6241 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911, #6101 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #5952, #6112, #6113 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5897 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5922, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122, #6279 | sbilanciata × 4 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5933 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #5904, #5929, #6159 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6051 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #5905, #6068, #6125, #6144, #6216, #6235, #6276, #6284 | condizione ridondante × 8 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6238, #6246 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5910 `Si <- (ID<=3, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #5924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5912 `Si <- (ID<=12, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #6102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5942 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #5944, #5974, #6059, #6061, #6066 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6058 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Na<=1.1) [RHS<=1]` | #5943, #5984, #5985 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6080 `Si <- (Ba<=0, ID<=2, K<=1.2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5947, #5948, #5953, #6090, #6092, #6254 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6099 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1]` | #5949, #6015, #6062, #6100, #6116, #6121, #6131, #6263, #6268, #6269 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5950 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #5955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5951 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0, Na<=0.6) [RHS<=1]` | #6211 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5956 `Si <- (Al<=0.2, Ba<=2, ID<=4, Mg<=0, Na<=0.7) [RHS<=1]` | #6065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5983 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6217 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6082, #6137 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6022 `Si <- (Al<=0.1, Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1]` | #6026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6110 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.3) [RHS<=1]` | #6052 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6056 `Si <- (Al<=0.1, ID<=12, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #6060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6064 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #6057, #6189 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6115 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #6262 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6130 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #6146 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6133 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1]` | #6139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6220 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6270 `Si <- (Ba<=0, Ca<=1, Fe<=0, ID<=12, Na<=0) [RHS<=1]` | #6187, #6283 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6190 `Si <- (Al<=0.2, Ba<=0, ID<=12, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #6191, #6192 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6252 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #6236, #6237 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6313 `Si <- (ID<=2, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6294, #6469 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6295 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #6310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6508 `Si <- (ID<=5, Mg<=0, Na<=0) [RHS<=0.9]` | #6296, #6297, #6299, #6367, #6400, #6441, #6442, #6443, #6444, #6445, #6446, #6447, #6448, #6453, #6485, #6486, #6487, #6488, #6531, #6532, #6533, #6534, #6535, #6537, #6538, #6539 | condizione ridondante × 26 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6385 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6312 `Si <- (ID<=2, K<=1.2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6303, #6474, #6563 | sbilanciata × 3 |
| RHS=Si, soglia 0.9 | #6304 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6314, #6475 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6305 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6319, #6362, #6473, #6481 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6306 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #6318, #6470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6308 `Si <- (ID<=12, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6311 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.1) [RHS<=0.9]` | #6449, #6452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6315 `Si <- (ID<=1, K<=0, Mg<=0, Na<=0.8) [RHS<=0.9]` | #6436, #6482 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6325 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6459, #6460 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6329 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #6330, #6355, #6390, #6419, #6427, #6431 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6350, #6356 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6472 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #6363, #6381, #6387, #6421, #6422, #6428, #6476, #6480, #6541 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6413 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6364 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6414 `Si <- (Al<=0.3, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6365 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6369 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #6522 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6373 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6386 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #6393, #6420 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6398 `Si <- (Ba<=0, Ca<=1, K<=0.3, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6417 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #6435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6454 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #6489, #6555 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6468 `Si <- (Al<=0.7, K<=0.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6456, #6505 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6483 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #6471, #6561 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6521 `Si <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6524, #6528, #6529 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6639 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #6573, #6577, #6591, #6592, #6594, #6596, #6597, #6601, #6603, #6642, #6643, #6644, #6645, #6647, #6648, #6711, #6712, #6713, #6714, #6715, #6716, #6717, #6774, #6775, #6846, #6853, #6854, #6883 | condizione ridondante × 28 |
| RHS=Si, soglia 0.8 | #6574 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #6589 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6595 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6688 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6598, #6600 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852, #6855 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6623, #6667, #6699, #6707, #6744, #6877 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #6624 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6631, #6632, #6635, #6722, #6725, #6791, #6794, #6795, #6811 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #6691 `Si <- (Ba<=0, Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.8]` | #6625, #6723, #6835 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6694 `Si <- (Ba<=0, Ca<=1, ID<=2, K<=0.2, Na<=0.2) [RHS<=0.8]` | #6626, #6692, #6721, #6836 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6634 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #6627, #6628, #6630, #6770 | sbilanciata × 4 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6729 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6851 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6649 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6731 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6651, #6778 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6738 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #6658, #6665, #6666, #6696, #6697, #6704, #6739, #6740, #6866, #6875, #6876 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6672 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #6659, #6700 | sbilanciata × 2 |
| RHS=Si, soglia 0.8 | #6668 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #6702, #6708 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6671 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #6703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6776 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #6677, #6779, #6847, #6885 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #6856 `Si <- (Al<=0.1, Ba<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6678, #6751 | sbilanciata × 2 |
| RHS=Si, soglia 0.8 | #6734 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #6706, #6748 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788, #6804 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6719 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6786, #6842 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6720 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6726, #6780, #6781, #6787, #6801, #6803 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6724 `Si <- (Ba<=0, ID<=12, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6805 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6727 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6798 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6728 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6789 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6742 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6868, #6872 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6782 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #6785, #6799, #6802, #6833, #6844 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.8 | #6783 `Si <- (Al<=0.2, Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #6831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6792 `Si <- (Al<=0.2, Ba<=0, ID<=12, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6796 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #6797, #6839 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.7 | #6887 `Si <- (Al<=0.1, ID<=12, Na<=0) [RHS<=0.7]` | #6910, #6912, #6959 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #6888 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6890, #6895 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6891 `Si <- (Ca<=0, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #6893, #6894, #6960 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #6911 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #6898, #6901, #6902, #6904, #6905, #6920, #6921, #6924, #6934, #6935, #6962, #6963, #6964, #6965, #6966 | condizione ridondante × 15 |
| RHS=Si, soglia 0.7 | #6899 `Si <- (Al<=0.3, Ba<=0, ID<=6, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0.7]` | #6900, #6903 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #6927 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #6907, #6939 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6926 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6928 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #6940, #6948, #6949 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.7 | #6936 `Si <- (Al<=0.3, ID<=12, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6970 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #6938, #6946 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #6981 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #6988, #6996 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #6982 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #6984, #6986, #6989, #6992, #6993, #7017, #7023, #7038, #7050, #7051, #7052 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7019 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #7000, #7027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #7007 `Si <- (Al<=0.1, ID<=12, K<=1.2, Na<=0) [RHS<=0.6]` | #7009, #7011, #7015, #7018, #7020, #7031, #7046, #7048, #7054 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 0.6 | #7045 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7082 `Si <- (Al<=0.4, Ba<=0, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #7070, #7072, #7073, #7084, #7152, #7154 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #7088 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #7097, #7099, #7117, #7119, #7142 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7089 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #7120 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #7100 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7101 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.1) [RHS<=0.5]` | #7116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7118 `Si <- (Al<=0.1, ID<=9, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.5]` | #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7303 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7251 `K <- (Al<=0.8, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7270, #7276, #7279 | sbilanciata × 3 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7265, #7277 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7263, #7264, #7275 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7259 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #7260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7261 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #7273, #7274 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7262 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #7290, #7293 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7272 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3) [RHS<=1.2]` | #7266 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7267 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=1.2]` | #7268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7269 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7286, #7299 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7288 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7294 `K <- (Ba<=1, Mg<=0.4, Si<=0, Type<=5) [RHS<=1.2]` | #7296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7314, #7334, #7336, #7340, #7404, #7425, #7429 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #7310 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #7329, #7427 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7416 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #7311, #7380, #7387 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7313 `K <- (Ba<=0, Ca<=2, Mg<=1.2, Na<=0.8) [RHS<=1.1]` | #7322, #7323, #7324, #7325, #7370, #7376, #7389 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7317 `K <- (Ba<=1, Mg<=0.4, Na<=0.4, Si<=0, Type<=5) [RHS<=1.1]` | #7319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7320, #7321, #7326, #7345, #7390, #7414 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7365 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1) [RHS<=1.1]` | #7328, #7377, #7384, #7385 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7421 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7333 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.9) [RHS<=1.1]` | #7335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7337 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #7354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7424 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #7338, #7419 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7342, #7366, #7369 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7344, #7379 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7398 `K <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7348, #7349, #7399, #7400 | sbilanciata × 4 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7381 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7406 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7411 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7363, #7372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7402 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #7371 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7432 `K <- (Al<=0, Na<=0.1) [RHS<=1.1]` | #7373 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7378 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.6) [RHS<=1.1]` | #7391 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409, #7415 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7420, #7423 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7434 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7433, #7500, #7517, #7565, #7568 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7435, #7454, #7520, #7530, #7532, #7546, #7569 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #7436 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Type<=0) [RHS<=1]` | #7463, #7528 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7437 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Type<=1) [RHS<=1]` | #7464, #7483, #7484, #7540, #7542 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7536, #7556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7440 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7465, #7491 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7443 `K <- (Ba<=1, Ca<=1, Na<=1.2, Type<=1) [RHS<=1]` | #7444, #7537 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7453, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7447 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7472 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.2) [RHS<=1]` | #7448, #7501, #7566 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7526, #7558, #7559, #7573, #7581, #7592 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7452 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7507 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #7455, #7531, #7534 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456, #7466 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7486, #7487, #7555, #7557 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7470, #7482, #7494, #7561, #7563, #7575 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7476 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #7473, #7499, #7514 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7583 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #7474, #7498, #7515, #7516, #7548, #7578 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7521, #7524, #7541 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #7479 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.6) [RHS<=1]` | #7480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | #7488, #7490, #7529, #7550, #7551, #7552, #7553, #7554 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 1 | #7576 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7503, #7518 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510, #7577, #7582, #7584 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7571 `K <- (Al<=0.3, Ba<=1, Ca<=1, Si<=1.1) [RHS<=1]` | #7522, #7564, #7572 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7560, #7587 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7579, #7588 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7596, #7630, #7635, #7643, #7645, #7646, #7648, #7668, #7672, #7680, #7683, #7696, #7704, #7726 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7673 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #7597, #7628, #7671, #7698, #7699 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7639 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #7598, #7642, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7709, #7710 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7743 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #7602, #7608 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7686 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #7607, #7609, #7716, #7740 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7687 `K <- (Ca<=1, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7610, #7615, #7617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7690, #7750 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7612, #7614, #7624, #7636, #7637, #7638, #7654, #7655, #7688, #7713, #7714, #7715, #7717, #7736, #7737, #7739, #7744, #7755, #7756 | condizione ridondante × 19 |
| RHS=K, soglia 0.9 | #7712 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #7613, #7640, #7657, #7727, #7738, #7741 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7618, #7735 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7747 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7627, #7751 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7622, #7623, #7692 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7632 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7633, #7641 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7742 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7634, #7652, #7653 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7656, #7670, #7681, #7719, #7729, #7731 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7678, #7703, #7705 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7661 `K <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=0.9]` | #7662, #7685, #7700, #7706, #7754 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7663 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Type<=0) [RHS<=0.9]` | #7664, #7691, #7720 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7682, #7697, #7702 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7711 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7718 `K <- (Al<=1.2, Ca<=1, Si<=0.5, Type<=1) [RHS<=0.9]` | #7724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7721 `K <- (Al<=0.5, Ca<=1, Si<=0.5, Type<=5) [RHS<=0.9]` | #7723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7722 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7732 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7749 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7800 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #7760, #7761, #7762, #7784, #7787, #7829, #7888, #7893, #7935, #7957, #7958, #7969, #7996 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7982 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7764, #7983 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #7947, #7980, #8078, #8103 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7766, #7880, #7894, #7934, #7966, #8000, #8003 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7789, #7869, #7870, #7871, #7874, #7890, #8004, #8026, #8027, #8033 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7868 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7772, #7840, #7841, #7850, #7918, #8091, #8096 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7773 `K <- (Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7781, #7844, #7987, #7989, #8044, #8115, #8116 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7838, #7920, #8062, #8063, #8092, #8093, #8098 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8137 `K <- (Ba<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #7777, #8038 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8054 `K <- (Al<=0.5, Ca<=0, ID<=11) [RHS<=0.8]` | #7778, #7927, #8064, #8127, #8132 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7779 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #8118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7837, #7865, #7904, #8119 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8083 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=4) [RHS<=0.8]` | #7785, #7792, #7954, #7955, #8100 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7892 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Type<=4) [RHS<=0.8]` | #7786, #7959, #7974, #8006 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #7788 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #7998, #8074 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7889 `K <- (Al<=1.1, Ba<=0, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=0.8]` | #7790, #7830, #7900 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7793, #7956 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7885, #7994, #8001, #8002, #8017, #8067 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #7802, #8037, #8150 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7856, #7860, #7973, #8035, #8146, #8147 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8021 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #7807, #7810 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7808, #7976, #8008 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7809, #7882, #7887, #7895, #7961, #8014 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7811 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #8128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8131 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #7812, #7843, #7847, #7912, #7915, #7985, #8045 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #8036 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7820, #7821, #7825, #7827, #7835, #7995 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7898 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7826, #7886, #7963, #7993, #8015, #8069, #8070 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7975 `K <- (Al<=1.2, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #7828, #7964, #7965, #7967, #7968, #7978 | sbilanciata × 6 |
| RHS=K, soglia 0.8 | #7831 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.2, Type<=0) [RHS<=0.8]` | #7833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7832, #7875 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #7988, #8060, #8095 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8049, #8050, #8061 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7853, #7990 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8158 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #7852, #7879, #8157 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7854, #8007, #8009, #8040 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7937 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.2) [RHS<=0.8]` | #7861 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7939 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=1.1) [RHS<=0.8]` | #7862, #7928, #8043, #8133 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7922 `K <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7864, #8094 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7876 `K <- (Ca<=0, ID<=12, Si<=1) [RHS<=0.8]` | #7877, #7940, #7941 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7881, #7960, #7999, #8072 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8005 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #7891, #7970, #8011 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7896 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #8010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7897, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7909 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7901, #8081 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8051 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12, Na<=0.8) [RHS<=0.8]` | #7913, #7914, #7919, #7986, #8046, #8097 | sbilanciata × 6 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #8126 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7929 `K <- (Al<=0.5, Ca<=1, ID<=12, Na<=0.9) [RHS<=0.8]` | #8134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7984 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7946 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #8077 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #7953, #8102 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7979 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.2) [RHS<=0.8]` | #8016 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8013 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #8073 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8108 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #8104, #8105, #8143, #8144 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #8106, #8145 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8042 `K <- (Al<=0.5, Ca<=0, Mg<=0.5) [RHS<=0.8]` | #8076, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8055 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #8114 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8057 `K <- (Al<=1, Ca<=0, ID<=3) [RHS<=0.8]` | #8058, #8112, #8130, #8154 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #8110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8082 `K <- (Al<=0.5, Ca<=4, Si<=0, Type<=4) [RHS<=0.8]` | #8087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8619 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #8159, #8244, #8279, #8513, #8630, #8631 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8161, #8234, #8235, #8304, #8383, #8556 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8310 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #8162, #8236, #8301, #8303, #8382, #8385, #8391, #8396, #8472, #8655 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8555 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8574 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8166 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8168, #8171, #8172, #8173, #8198, #8201, #8202, #8218, #8504, #8506, #8620, #8666, #8693, #8695 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8169 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.2) [RHS<=0.7]` | #8558 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8346, #8452, #8469, #8476, #8659 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8345 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8177, #8453 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8347, #8451, #8468, #8477, #8561, #8660 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8179, #8186, #8348, #8593 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370, #8373, #8424 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8263 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #8182, #8439, #8479 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8184, #8190, #8192, #8239, #8456, #8459, #8460, #8656, #8658 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8240 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #8185, #8224, #8225, #8299, #8407, #8431, #8455, #8475, #8495, #8520, #8564, #8612, #8617, #8669, #8735 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8189 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #8187, #8213, #8461 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8661 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8188, #8191, #8197, #8238, #8367, #8467, #8624 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8282 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8636 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8230, #8372, #8398, #8401, #8539, #8547, #8572, #8598, #8767, #8768 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8416, #8664, #8696 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8608 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #8204, #8205, #8206, #8207, #8208, #8237, #8262, #8280, #8283, #8288, #8413, #8437, #8489, #8516, #8519, #8521, #8528, #8577, #8579, #8580, #8583, #8611, #8622, #8627, #8714, #8721, #8722, #8730, #8731, #8732, #8750, #8759, #8761 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8518 `K <- (Al<=1, Ba<=0, Ca<=2, ID<=6, Type<=0) [RHS<=0.7]` | #8209, #8563 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8290 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #8211, #8212 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8297 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8214 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8737 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #8216, #8277, #8285, #8349, #8601, #8634, #8766 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8597 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #8217, #8281, #8600, #8604 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8221, #8484, #8533, #8662 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8753 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8222, #8492, #8592 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8298 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #8223, #8265, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228, #8233 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8701 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.2) [RHS<=0.7]` | #8241, #8704 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8242, #8243, #8628, #8629, #8703, #8707 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8450, #8639, #8709 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8748 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8449, #8749 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8251, #8316, #8317, #8448, #8638, #8744 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8258, #8697, #8698, #8746, #8747 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8710 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8253, #8640 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8255 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.5, Type<=1) [RHS<=0.7]` | #8256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8764 `K <- (Al<=0.5, Na<=0.4, Si<=0) [RHS<=0.7]` | #8259, #8321, #8404, #8428, #8635, #8637, #8715 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8408, #8626 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8264 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.5) [RHS<=0.7]` | #8438, #8500, #8752 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8610 `K <- (Al<=0, Ca<=1, Mg<=1.2) [RHS<=0.7]` | #8266, #8318, #8319, #8419, #8643, #8683, #8688 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311, #8689 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8544 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.7]` | #8272, #8302, #8523, #8543, #8550, #8573, #8602, #8607 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8481 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #8273, #8485, #8524, #8531, #8541, #8546, #8551, #8552, #8553, #8673, #8769 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8286 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8596, #8632 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8276, #8284, #8599 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8411, #8421, #8699, #8700 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8292, #8503, #8623 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8294 `K <- (Al<=1.1, Ba<=0, ID<=3, Mg<=0.7) [RHS<=0.7]` | #8406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8365, #8517 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8296 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=0.5) [RHS<=0.7]` | #8713 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8309 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.2) [RHS<=0.7]` | #8389, #8393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8314 `K <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.6) [RHS<=0.7]` | #8374, #8644, #8684 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8315 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8554 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8324, #8376, #8445, #8540, #8548 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8325 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331, #8402, #8436 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8508 `K <- (Al<=0.3, Ca<=1, ID<=12, Si<=0.4) [RHS<=0.7]` | #8335 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8355 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8336, #8665, #8694, #8718 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8337, #8614 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8338, #8340, #8514 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8515 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=12, Type<=0) [RHS<=0.7]` | #8339, #8366, #8615 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8356, #8415, #8663 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8733 `K <- (Ba<=0, ID<=5, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.7]` | #8360, #8667, #8668, #8734 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8463, #8465, #8657 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8566 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.2, Na<=0.8) [RHS<=0.7]` | #8362, #8567, #8618 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8625 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=12, Si<=0.5) [RHS<=0.7]` | #8364 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8368, #8371, #8423, #8425, #8444, #8720 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8369 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=1.2, Si<=0.5) [RHS<=0.7]` | #8633, #8765 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8646 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #8375, #8446, #8545, #8595, #8685 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8379, #8591, #8682 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8381 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8380, #8557 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8758 `K <- (Ca<=1, ID<=1, Na<=1.2) [RHS<=0.7]` | #8387, #8621 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8427 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8409, #8426, #8675 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8429 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #8410 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8417, #8560 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8432 `K <- (Ba<=0, Na<=0, Si<=1.2, Type<=0) [RHS<=0.7]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8435 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #8488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8454 `K <- (Al<=0.8, ID<=6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8462 `K <- (Ba<=0, ID<=7, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8457, #8585 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8466 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8474, #8493 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8755 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #8478 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8526 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542, #8586, #8588 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8606 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #8483, #8711 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8507 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=0.2) [RHS<=0.7]` | #8754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8512 `K <- (Ca<=2, Mg<=1.2, Si<=0) [RHS<=0.7]` | #8642, #8653, #8712, #8724, #8745 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8587, #8590, #8679, #8686 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8670, #8671, #8672 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8570 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Na<=0.4) [RHS<=0.7]` | #8616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8584 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8705 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9104 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9318, #9319, #9529 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8774 `K <- (Al<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #8905, #9345, #9352, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9026, #9692 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #9043, #9173, #9663, #9670 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8920, #9037, #9128, #9187, #9334, #9504 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9108, #9129, #9429, #9665 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9074, #9683 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8782 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #9239 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9673 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8786, #9065, #9225, #9235, #9245, #9518 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9113 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #8788 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8790 `K <- (Al<=0.5, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8803, #9053 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8792 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8791, #9472 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9255 `K <- (Al<=0.5, ID<=4, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9055 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #8794, #8900, #9057, #9471 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8795 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8862, #8901, #8902, #9012, #9058, #9063 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8796 `K <- (Al<=0.7, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9223, #9365, #9366 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9246 `K <- (Al<=0.8, ID<=8, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8798, #9060 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9369 `K <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8799, #9218 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9368 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9086 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8802 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804, #8928, #9544, #9546 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8927 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #8805, #8933, #9545 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9452 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #8806, #8843, #8844, #8848, #8851, #8852, #8855, #8941, #8942, #8943, #8972, #8974, #8993, #9151, #9190, #9238, #9242, #9294, #9295, #9402, #9403, #9408, #9409, #9461, #9463, #9464, #9476, #9480, #9486, #9564, #9565, #9587, #9591, #9603, #9604, #9606, #9611, #9613, #9701, #9702, #9704 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #9451 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #8807, #8837, #8874, #9165, #9407, #9493, #9494, #9589 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9166 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #8808, #8838 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8809, #8877, #8881, #9036, #9101, #9168 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9292 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #8810, #8873, #9032, #9100, #9543, #9588 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8811 `K <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8884, #8953, #8979, #9099, #9181, #9298, #9535, #9536 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8813 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8886, #9273 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8814 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8824, #9390, #9457 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8834, #8835, #9202, #9214 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8861, #9213, #9519 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8940, #8994, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8820 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8938, #9559 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8821 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #8949, #9115, #9433, #9447, #9585 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8825 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #8860, #9204, #9206, #9401 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #8827 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9374 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=1.1) [RHS<=0.6]` | #8828, #8857, #8858, #8859, #9203, #9371, #9372, #9383, #9398, #9399, #9400, #9560 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9205 `K <- (Ba<=0, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.8) [RHS<=0.6]` | #8829, #8992 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8832 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8830, #8831, #9212, #9378, #9379, #9380, #9562 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #8833 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9209, #9210, #9373, #9381, #9384, #9466, #9514, #9520 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8836, #8995, #9000, #9296, #9600 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9119, #9120, #9122, #9437, #9481, #9485 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9310, #9393, #9442 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #8845, #9577, #9605 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8849 `K <- (Ca<=1, ID<=4, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #8846, #9084 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9578 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8847, #9161, #9566 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8856 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #8850, #9080, #9091 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9085 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=1.2) [RHS<=0.6]` | #8853, #9089, #9263, #9700 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8958 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #9435 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9432 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #8871, #9232, #9689 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9668 `K <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #8875, #8878 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #8880, #9069, #9103 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8885 `K <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=0.6]` | #8882, #9511 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #8883, #9707 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8887 `K <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0) [RHS<=0.6]` | #9269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8888 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9004 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #8889, #9207, #9222, #9389, #9454, #9458, #9474, #9687 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8891 `K <- (Al<=0.5, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.6]` | #8890, #8939, #9208, #9385, #9455, #9563 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9006 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #8893, #9386, #9690 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9020 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #8896, #8990, #9059, #9243, #9257 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8898 `K <- (Al<=1.2, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #9007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8899 `K <- (Al<=1.2, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8907 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #8954, #9127, #9188, #9425, #9568, #9570, #9615, #9624, #9682 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8908 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #8937, #9033, #9039, #9136, #9491, #9497, #9567, #9572, #9574, #9672 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8909, #8936, #9412 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8910, #9654 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9655 `K <- (Ca<=2, Na<=0.3, Si<=0) [RHS<=0.6]` | #8911, #8970, #9492 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9287 `K <- (Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | #8912, #8915, #8923, #8981, #9290, #9413, #9498, #9499, #9501, #9502, #9558, #9571, #9597, #9598, #9623, #9656 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8917, #8935, #9547, #9548, #9638, #9639 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9038 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9131, #9177, #9503, #9650 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8921, #9281, #9333, #9664, #9666 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9555 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9142, #9145, #9172, #9557 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #8926, #9198, #9630, #9637 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8930 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.6]` | #8934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8932 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8931, #9556 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8957 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8955, #9434, #9523, #9525, #9527 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9117 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #8956, #8973, #9118, #9438, #9482, #9483, #9484, #9524 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9405 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #8960, #8980, #9184, #9186, #9267, #9280, #9448 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8977 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #8961, #9617, #9676 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8962 `K <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9569 `K <- (Al<=0.8, Mg<=0.2, Si<=0, Type<=5) [RHS<=0.6]` | #8964, #9619, #9671 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8965 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #9645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9311 `K <- (Al<=1.2, Ba<=0, Mg<=0, Na<=1.1, Si<=0.8) [RHS<=0.6]` | #8967, #9019, #9312, #9314 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9070, #9072, #9552 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9189 `K <- (Ba<=1, Na<=0, Si<=0.4, Type<=3) [RHS<=0.6]` | #8969 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9550 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #8971, #9146, #9170 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8976 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #9677 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9415, #9422 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8987, #9250, #9261, #9694, #9697 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9219, #9220 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9479 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #8991, #9227, #9240, #9241, #9244, #9293, #9462, #9602, #9610 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #9002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9009 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.2, Na<=0.9, Si<=1.2) [RHS<=0.6]` | #9011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9010 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.2) [RHS<=0.6]` | #9286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9110, #9508 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9303 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.9) [RHS<=0.6]` | #9016, #9018, #9301, #9304, #9305, #9306, #9441 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #9439 `K <- (Al<=0.7, Ba<=0, Mg<=0.1, Si<=1, Type<=3) [RHS<=0.6]` | #9017, #9302 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9029 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #9139, #9300, #9427, #9526, #9631 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9395 `K <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=0.6]` | #9035, #9657 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9335, #9540, #9652 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9050, #9075, #9156, #9159, #9160, #9359, #9582, #9625, #9627 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9361, #9626 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9052, #9079, #9360, #9364 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9061, #9247 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9414 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #9067 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9068, #9640 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9073, #9174, #9649 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9542, #9581 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9081 `K <- (Ca<=1, ID<=12, Na<=0, Si<=1.2) [RHS<=0.6]` | #9087, #9262, #9696 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9096, #9517 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9164 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9095 `K <- (Ca<=2, ID<=1, Na<=0.8, Si<=0.2) [RHS<=0.6]` | #9699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9376 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9097, #9215, #9469 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9106, #9140, #9171, #9322, #9528, #9643 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9123, #9309, #9440, #9592 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #9200 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9141, #9143, #9327, #9332, #9530, #9641 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9144, #9148, #9531, #9532 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9149 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #9533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9329 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9150, #9534, #9647 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9152 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9285, #9355, #9629 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #9162, #9357 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9612 `K <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0.2) [RHS<=0.6]` | #9154 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9358 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #9155, #9356 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9157, #9158, #9561, #9628 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9169, #9549, #9553 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9176, #9554 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9179 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9211 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9382, #9468, #9515 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9487 `K <- (Ba<=1, Fe<=0, ID<=2, Na<=0.2) [RHS<=0.6]` | #9221, #9460 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9228 `K <- (Al<=0.5, Ca<=1, ID<=3, Si<=1.2) [RHS<=0.6]` | #9614 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9340 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9266, #9299, #9444 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9268 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #9347, #9348, #9349, #9350, #9450 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #9307, #9316, #9394 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9276 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=0.6]` | #9495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9406 `K <- (Ba<=1, Mg<=0.1, Si<=0) [RHS<=0.6]` | #9277, #9282, #9573, #9618 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9678 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9284, #9681 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9320 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9644 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9326, #9330, #9648 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9370 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9465, #9467 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9391 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #9473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9411 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #9593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9539 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9423 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9538 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9478 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #9601, #9607 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9522 `K <- (Ba<=0, Ca<=2, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9658 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9594 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9632 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9634, #9635, #9636 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9659 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #9669 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9757, #9969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9712, #9943 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9718, #9770, #9803, #9820, #9944, #9963 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #9711 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #9818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9773 `K <- (Al<=0, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.5]` | #9713, #9715, #9716, #9747, #9749, #9750, #9785, #9787, #9788, #9804, #9816, #9817, #9824, #9825, #9837, #9839, #9884, #9906, #9907, #9908, #9949, #9950, #9951, #9974, #9975 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.5 | #9973 `K <- (Al<=0, Ca<=1, ID<=12, Si<=0.3) [RHS<=0.5]` | #9714, #9823, #9836 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9815, #9838, #9842, #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9719, #9755, #9960 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9761 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #9720, #9737, #9833, #9847, #9855, #9859, #9932, #9952, #9961 | condizione ridondante × 9 |
| RHS=K, soglia 0.5 | #9858 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9721, #9843, #9905, #9924, #9935, #9959 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9955 `K <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9850, #9925, #9936 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9889 `K <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0) [RHS<=0.5]` | #9724, #9782 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9725 `K <- (Al<=0.3, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9741, #9742, #9748, #9756, #9789, #9809, #9863, #9901 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #9730 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #9790, #9794, #9827, #9895, #9923 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9801 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9733, #9751, #9758, #9808, #9832, #9848, #9849, #9927, #9953, #9954 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9763 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #9734, #9777, #9780, #9879 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9754 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9744 `K <- (Al<=1.1, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9745, #9807, #9899, #9900 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9768 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #9811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9772 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #9769, #9902, #9930 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9779 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #9919, #9939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9786 `K <- (Al<=0.1, Ba<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=0.5]` | #9864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9792 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #9888, #9896 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9828 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #9866, #9887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9962 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9834, #9840, #9912, #9913 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9886 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9920 `K <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9976 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #10167 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #9977 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #10011, #10052, #10071 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #9978 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #10091, #10159, #10163 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #9979 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #10002, #10037, #10057, #10070, #10130, #10131, #10133, #10147, #10175 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #9981 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #9986, #10088, #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #9996, #10004, #10006, #10024, #10055, #10064, #10103, #10106, #10107, #10108 | condizione ridondante × 10 |
| RHS=K, soglia 0.4 | #9985 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.5, Si<=0.2) [RHS<=0.4]` | #10079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10059 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #9990 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10007 `K <- (Al<=0.7, Ba<=0, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.4]` | #9995 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10023 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #10164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #10034, #10168, #10171 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10035 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #10102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10066 `K <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #10118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10116 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10085, #10142 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10094 `K <- (Al<=0.1, Ca<=1, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #10100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10179 `K <- (Al<=0, ID<=3, Na<=0.5) [RHS<=0.3]` | #10219, #10220, #10234, #10240, #10248, #10249, #10253, #10254, #10307, #10321, #10325 | condizione ridondante × 11 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10201, #10215, #10241 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10183 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #10311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10187, #10223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10189 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #10190, #10209, #10226, #10299 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10192 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10222, #10314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10193 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10211, #10318 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10194 `K <- (Al<=0, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #10224, #10264 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10195 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.3]` | #10202 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10242 `K <- (Al<=0, Ba<=0, ID<=4, Mg<=0) [RHS<=0.3]` | #10198 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10210, #10300, #10306, #10319 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10251 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10326 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #10334, #10335, #10347, #10348, #10352, #10426, #10427, #10431, #10432, #10433, #10458, #10460, #10461, #10542, #10548, #10556 | condizione ridondante × 16 |
| RHS=K, soglia 0.2 | #10329 `K <- (Al<=0.8, ID<=1, Na<=0) [RHS<=0.2]` | #10330, #10345, #10349, #10350, #10360, #10362, #10363, #10382, #10389, #10393, #10395, #10401, #10404, #10418, #10430, #10435, #10444, #10457, #10463, #10472, #10477, #10480, #10488, #10519, #10526, #10527, #10540, #10554, #10568 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10344 `K <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #10336, #10381, #10383, #10408 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #10338 `K <- (Al<=0.3, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #10532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10339 `K <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10340, #10384, #10517, #10518, #10525, #10537, #10550 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10346 `K <- (Al<=0.6, ID<=8, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #10405 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10398, #10403 | condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #10361 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10394, #10434 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10387 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10364, #10368, #10370, #10400, #10421, #10422, #10425, #10443, #10522 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10385 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10365, #10390, #10420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10510 `K <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.2]` | #10534 | condizione ridondante × 1 |
| RHS=K, soglia 0.1 | #10595 `K <- (Ca<=1, ID<=4, Mg<=0, Na<=0) [RHS<=0.1]` | #10575, #10596, #10597, #10612, #10624, #10628, #10629, #10664, #10669, #10679, #10685, #10687 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #10594 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10627, #10684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #10686 `K <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #10692 `K <- (Al<=0.8, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #10723, #10727 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #10742 `K <- (Al<=0.2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0]` | #10703 | condizione ridondante × 1 |
| RHS=K, soglia 0 | #10716 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #10740, #10741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #10751 `Ca <- (Ba<=12) [RHS<=11]` | #10748, #10749, #10750, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #10755 `Ca <- (Si<=1.2) [RHS<=10]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10760 `Ca <- (Al<=0.6) [RHS<=9]` | #10769 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10774, #10785 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10776, #10786 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10778 `Ca <- (K<=1.2, Na<=1.2) [RHS<=8]` | #10788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10782 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10840 `Ca <- (ID<=12, K<=0.5, Na<=0.7) [RHS<=7]` | #10793, #10837 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10795 `Ca <- (Al<=0.8, Na<=1.2, Si<=1.2) [RHS<=7]` | #10844, #10851 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10830 `Ca <- (Al<=0.9, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10796, #10800, #10824, #10852, #10863 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10825, #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #10822 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #10801, #10819, #10820 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10803, #10806 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10804 `Ca <- (Ba<=0, K<=1.2, Si<=0.7) [RHS<=7]` | #10823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10826 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #10827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10828 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #10829, #10864 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10845 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10842 `Ca <- (Al<=1.2, Ba<=0, Na<=1.2, Si<=1.2) [RHS<=7]` | #10843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10855 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #10861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10871, #10895 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10968, #10991 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10874 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #10875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10916 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2) [RHS<=6]` | #10883, #10884, #10934, #10935, #10943, #10950, #10964, #10979, #10981, #10986 | condizione ridondante × 10 |
| RHS=Ca, soglia 6 | #10914 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #10885, #10903, #10960 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10889 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #10887, #10936 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10888, #10890 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10976 `Ca <- (K<=1.2, Na<=0.6, Si<=1) [RHS<=6]` | #10891 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10973 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #10892 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10900, #10923, #10940, #10984, #11000 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #10933 `Ca <- (Al<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10901, #10921, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10988 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10959 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10915 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=6]` | #10963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10920 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #10946 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10926, #10928 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10965 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10938, #10941 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10944 `Ca <- (Al<=1.2, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #10945, #10980 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10947 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.2) [RHS<=6]` | #10948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951, #10954, #10955 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10952, #10953 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #11004 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #10956 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10969 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=1.1) [RHS<=6]` | #10970, #10997, #10998 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10985 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #10992 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #11001 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11013 `Ca <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=5]` | #11158, #11283 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11014 `Ca <- (Al<=0.1, ID<=10, Na<=1.2) [RHS<=5]` | #11016, #11086 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11017 `Ca <- (Al<=0.5, ID<=12, Na<=0) [RHS<=5]` | #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11170 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11289 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #11021, #11029, #11056, #11195, #11227 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11042, #11043 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11117 `Ca <- (Na<=0, Si<=0.7) [RHS<=5]` | #11025, #11078, #11097, #11203, #11242 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11027 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11028, #11130, #11228 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11177 `Ca <- (Al<=0.1, Mg<=1.2, Type<=4) [RHS<=5]` | #11032, #11239 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11285 `Ca <- (Al<=1, K<=1, Mg<=1.2, Type<=2) [RHS<=5]` | #11033, #11034, #11286, #11287 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11178 `Ca <- (K<=1, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=5]` | #11036, #11051, #11052, #11053, #11095 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11081, #11101, #11196 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11104, #11135 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11143 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #11046, #11151, #11179, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11211 `Ca <- (Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=5]` | #11047, #11067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11048, #11128, #11275 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11050 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11054 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #11079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11057 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11058, #11065 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11230 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #11059, #11068 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11066 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11069, #11188, #11189, #11224 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11070, #11073, #11074, #11234 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11235 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #11071, #11072, #11075, #11077, #11233, #11236 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082, #11093 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11085 `Ca <- (K<=0.2, Na<=1.1, Si<=1.1, Type<=0) [RHS<=5]` | #11084, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11173 `Ca <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11091, #11092, #11249 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11094, #11144, #11147, #11152, #11171, #11240, #11267 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11258, #11259, #11260 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11268, #11284 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11174 `Ca <- (ID<=12, K<=0.4, Na<=0.7, Si<=1.2) [RHS<=5]` | #11120 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11165, #11253 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11225 `Ca <- (K<=1.2, Na<=0.1, Si<=0.7) [RHS<=5]` | #11132, #11291 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11133 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #11184 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11141 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11222 `Ca <- (Mg<=1.2, Na<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11145, #11220 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11219 `Ca <- (Mg<=1.2, Na<=0.9, Si<=1.2, Type<=2) [RHS<=5]` | #11146, #11150, #11202, #11223, #11263, #11266 | sbilanciata × 6 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11164, #11169, #11176 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11218 `Ca <- (Al<=1, ID<=12, Mg<=1.2) [RHS<=5]` | #11168, #11270 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11190 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11199, #11200 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11248 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11244, #11246, #11247 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11273 `Ca <- (Al<=0.3, ID<=12, Na<=0.6, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11274 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11446 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=4]` | #11293, #11323, #11324, #11373, #11413, #11414, #11434, #11444, #11447, #11474, #11481 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11307 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0) [RHS<=4]` | #11296, #11321 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11523 `Ca <- (K<=1.2, Na<=0.7, Si<=0) [RHS<=4]` | #11298, #11407 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11363, #11409, #11506, #11518, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11301 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #11489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11302 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #11410, #11520, #11605 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11484 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=4]` | #11308, #11334, #11385, #11594 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11485 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.5, Type<=4) [RHS<=4]` | #11309, #11333, #11338, #11381, #11596 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | #11310, #11332, #11352, #11380, #11383, #11386, #11514, #11544, #11595, #11597 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11382 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11411 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #11317, #11375, #11445, #11529, #11553, #11554 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11590 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #11326, #11400 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11336 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #11328 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11593 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11329 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11330 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #11335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11331 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #11379 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11337 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #11384, #11387 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11408 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #11339, #11486, #11517 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11341 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11346, #11369, #11416 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11345 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #11415, #11423 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11601 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #11348 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11516 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #11350, #11367, #11454, #11491, #11599 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11353 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #11357, #11426, #11427, #11428 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11354, #11359, #11422 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11362 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11376 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #11364, #11365, #11464, #11575 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11477, #11551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11371 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11372 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #11573 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11388, #11602, #11608 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11465 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #11395, #11535 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11399, #11448, #11493, #11550, #11556, #11565, #11566, #11584 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11588 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=4]` | #11401, #11530 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11406 `Ca <- (Al<=1, ID<=11, Si<=0) [RHS<=4]` | #11580, #11582 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11412 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #11509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11419, #11429, #11430, #11431 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11496 `Ca <- (Al<=1.2, Mg<=1.2, Na<=0.9, Type<=2) [RHS<=4]` | #11433, #11443, #11449, #11468, #11473, #11557 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11510 `Ca <- (Al<=1.2, Mg<=1.2, Si<=1.2, Type<=1) [RHS<=4]` | #11435, #11482, #11492, #11512 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11532 `Ca <- (Ba<=1, K<=0.2, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11534 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11549, #11558, #11560, #11561, #11567 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11451 `Ca <- (K<=1.2, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=4]` | #11450, #11469, #11528, #11552, #11555 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455, #11600 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11475, #11476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11583 `Ca <- (Ba<=1, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11531, #11545 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11540 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=1.2) [RHS<=4]` | #11536, #11578 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11537 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #11541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11610 `Ca <- (Al<=0, ID<=12, Na<=0.3) [RHS<=3]` | #12374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11628, #11799 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11612 `Ca <- (Al<=0, ID<=10, Na<=0.9) [RHS<=3]` | #11672, #12013 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11614 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #11619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11967 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=3]` | #11615, #11675, #11681, #11905, #11937, #12199, #12433 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11616, #12246 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #12026, #12360, #12399, #12459 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11618, #11936, #11982, #12073, #12359, #12487 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12217 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #11620, #11914, #11962, #11984, #12222, #12248 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #11621, #12207, #12361, #12362, #12366, #12396 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11624, #11908, #12253 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12276 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11625, #11989, #12018, #12227 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12022 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=3]` | #11626, #11640, #12096, #12102 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12408 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=1.1) [RHS<=3]` | #11629, #12010, #12161, #12411, #12412 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11633 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #12211, #12476 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11635 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #11686, #11845, #12392, #12393 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11758, #11761, #11920, #11942, #11944, #12381, #12383, #12386, #12395, #12400, #12451, #12462, #12463 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11881, #12387 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11639 `Ca <- (Al<=0, Ba<=2, Si<=0.2, Type<=2) [RHS<=3]` | #11926, #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12496 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #11641, #11795 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #12228 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12469 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #11647, #11649 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12185 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #11648 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12470 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #11650 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651, #12472 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11652 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #12299 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11653, #11804, #12008 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #12002, #12007 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11655 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #12006, #12316 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11656 `Ca <- (ID<=12, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #12317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11657 `Ca <- (ID<=12, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #12324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11658 `Ca <- (ID<=3, Na<=0.7, Si<=0.3, Type<=0) [RHS<=3]` | #12323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733, #12120 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11661, #11725 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11663 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #11667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11674 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #11664, #11931, #11934 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #11717, #11718, #11743, #11744, #11930, #12000 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11670, #11671 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11673 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #11796, #12160 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12074 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #11676, #11680, #12080 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11882 `Ca <- (K<=0.4, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=3]` | #11679 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12473 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764, #11768, #11778, #11860, #11861, #12279 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12430 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #11688, #11695, #12195, #12196, #12330, #12337, #12339 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11834 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11775 `Ca <- (Ba<=0, K<=1.2, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=3]` | #11691, #12100 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11890 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=3]` | #11692, #11892 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11699 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.6, Si<=1, Type<=3) [RHS<=3]` | #11693, #12331 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12432 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #11694 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11696 `Ca <- (Ba<=2, Mg<=0.7, Na<=1, Si<=1, Type<=1) [RHS<=3]` | #12338 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12256 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=3]` | #11697, #11909 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11700 `Ca <- (Ba<=2, Mg<=0.3, Na<=1.2, Si<=0.2, Type<=5) [RHS<=3]` | #11702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11943 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11701, #11704 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11705, #11893, #11912, #12261 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11706 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #12342 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11707 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=3]` | #12005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11708 `Ca <- (Al<=0.6, ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11797 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #11710, #12003, #12405, #12421 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11711 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Na<=0.8, Si<=0.3) [RHS<=3]` | #12004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12309 `Ca <- (ID<=12, K<=1.2, Na<=1, Si<=0.1) [RHS<=3]` | #11712, #12318 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12321 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #11713, #11875, #12165 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173, #12174 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11719, #11720 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11755 `Ca <- (Al<=0.4, K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #11722, #11723, #11756 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11726, #11727, #11737, #11742, #12142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12128 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #11728, #11753 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11729, #11929, #12098, #12134, #12457 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12147 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #12137 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #11745 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12148 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12135, #12146 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11932 `Ca <- (Al<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11917, #12149 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11759 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #11798, #12376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11927, #11948, #12039, #12385 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12268 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.1, Si<=1) [RHS<=3]` | #11763, #11766, #11769, #11770, #11772, #11777, #11847, #11849, #11852, #11853, #12033, #12091, #12095, #12266, #12267 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11765, #11857, #11940, #12034, #12046, #12076 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12086 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=3]` | #11767, #12092 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12284 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #11771, #11813, #11835, #11848, #11856, #11865, #12272, #12273, #12290 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12021 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=3]` | #11773 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11774 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=3]` | #11832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #11839, #12106 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12127 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12229 `Ca <- (ID<=1, Mg<=1.2, Si<=1.1) [RHS<=3]` | #11780, #12052 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11782 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #12108 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12056 `Ca <- (ID<=2, K<=1.2, Mg<=1, Na<=1.2) [RHS<=3]` | #11784, #12109, #12236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11792 `Ca <- (Al<=0.9, ID<=12, Mg<=0.7, Na<=1.1) [RHS<=3]` | #11786, #11793, #12049, #12304 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11787 `Ca <- (Al<=1.2, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=3]` | #11789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11800 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #12182, #12415 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11801 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #12416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11802 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11803 `Ca <- (Al<=0.6, ID<=9, Si<=0.3, Type<=0) [RHS<=3]` | #12423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11805 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #12424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12066 `Ca <- (ID<=12, K<=0.5, Si<=0) [RHS<=3]` | #11806, #12425, #12426 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11807 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #12042, #12305 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11819 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11844 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11810 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1) [RHS<=3]` | #11812, #11823, #11827, #11841, #11850, #11851 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11815 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.8, Si<=1.2) [RHS<=3]` | #11814, #11821, #12242 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12245 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.2, Na<=1.2, Type<=3) [RHS<=3]` | #11816, #11906, #12247, #12262, #12373 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12271 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | #11817, #11866, #11878, #12225, #12243, #12251, #12295, #12372, #12485 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11822 `Ca <- (Al<=1.2, K<=0.9, Mg<=1.1, Na<=1, Si<=0.9) [RHS<=3]` | #11818, #11826, #11836, #11886, #11887 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11820 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #11824, #12483, #12493 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #11842, #12283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11877 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #11828 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11829, #11862, #11863, #11864, #12285 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830, #11867, #11868, #12287 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12494 `Ca <- (Al<=0.7, K<=0.8, Mg<=1.2, Si<=0.5, Type<=3) [RHS<=3]` | #11831, #11843, #12484, #12492, #12495 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #11858, #11870, #12017, #12099 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12105 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #11838, #12088, #12089, #12264, #12448 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12206 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=3]` | #11846, #12394, #12460 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11876 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #11854, #11855, #11872, #11879 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11859, #11869, #12045, #12343, #12348 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11871, #11885, #11945 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11874, #12313 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11880 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #12486 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #12216, #12280, #12491 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11884 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #12047, #12490 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12351 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #11888, #11889, #12239, #12240, #12353 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12249 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11894, #12335 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11895 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=1.2, Type<=2) [RHS<=3]` | #11915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11896 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #11899, #12254, #12334 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11897, #11902, #11978, #11992, #12336, #12436, #12440 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12193 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #11898, #12332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11900 `Ca <- (Al<=0.3, Ba<=2, Mg<=0, Na<=1.2, Type<=4) [RHS<=3]` | #12090, #12438 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12439 `Ca <- (Al<=0.2, Ba<=2, K<=1.2, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11901, #12093, #12197 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | #11903, #11907, #12155 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11904, #11966, #12434 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12258 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=3]` | #11910, #11911, #12257, #12259 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11913 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #12435, #12447 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11916 `Ca <- (Al<=0.8, Na<=1, Si<=0, Type<=0) [RHS<=3]` | #11923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11928 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #11921, #12140 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12175 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11935 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #12489 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #12077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12078 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=3]` | #11941, #12016 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11947 `Ca <- (Al<=0.9, K<=1.2, Mg<=0.2, Si<=0.1) [RHS<=3]` | #12269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #11949, #12455 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #12116 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11951 `Ca <- (K<=0, Na<=1.2, Si<=0) [RHS<=3]` | #12050, #12233 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #12062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11954 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #12070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11957 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #12131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11979 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #11960, #12221 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11961 `Ca <- (Ba<=0, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11963 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12054 `Ca <- (ID<=12, K<=0.9, Mg<=1, Na<=1.2) [RHS<=3]` | #11964, #12055, #12057, #12058, #12235, #12237 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #12218, #12260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11973, #12441, #12442, #12443 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12365 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #11977, #12364, #12466 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11980 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=0.6) [RHS<=3]` | #12241 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11985 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.2, Na<=0.6) [RHS<=3]` | #12226, #12444 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11988, #12354 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11999 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #12001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12012 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #12322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12024 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #12015, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #12087 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12027 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #12126, #12129, #12145 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12031 `Ca <- (Na<=0, Si<=0.3, Type<=2) [RHS<=3]` | #12314, #12477 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12428 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #12043, #12153 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12044 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Si<=0.7, Type<=2) [RHS<=3]` | #12151 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #12300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12061 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #12060, #12420 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12064 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #12325 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #12418, #12419 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12082 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #12190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12277 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #12083, #12085, #12215, #12292 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12192 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #12094, #12191 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12097 `Ca <- (Al<=1.1, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #12103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12461 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=0.8) [RHS<=3]` | #12101, #12458 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12107 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #12340 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12113 `Ca <- (Al<=0.9, Ba<=0, ID<=12, Mg<=1.2, Na<=1.1) [RHS<=3]` | #12110, #12115, #12168, #12238 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12112 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12114, #12167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12198 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1, Type<=2) [RHS<=3]` | #12152 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12204 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.1, Si<=0.8, Type<=3) [RHS<=3]` | #12154, #12156 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12308 `Ca <- (ID<=12, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #12157, #12320 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12159 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #12311, #12315 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12169 `Ca <- (Ba<=1, K<=0.9, Mg<=0.2, Na<=1.2, Type<=2) [RHS<=3]` | #12202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12176 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=1) [RHS<=3]` | #12497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12181 `Ca <- (Al<=0.8, Ba<=0, ID<=12, Si<=0) [RHS<=3]` | #12188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12214 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #12187 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12379 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #12189, #12203, #12482 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #12194 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12200 `Ca <- (Al<=1.2, Ba<=2, Mg<=0.7, Si<=0.6, Type<=2) [RHS<=3]` | #12341, #12344 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12219 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.2, Type<=2) [RHS<=3]` | #12252 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #12250 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12255 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=3]` | #12244, #12263 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12327 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=1.1, Si<=1, Type<=3) [RHS<=3]` | #12328, #12329, #12333 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12345 `Ca <- (Al<=1.1, Ba<=1, Mg<=0.7, Na<=1.2, Si<=0.4, Type<=5) [RHS<=3]` | #12349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12352 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=3]` | #12382, #12488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12355 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #12384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12380 `Ca <- (Al<=0.5, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #12388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12389 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #12452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12413 `Ca <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.6) [RHS<=3]` | #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12437 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.6, Na<=1) [RHS<=3]` | #12446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12479 `Ca <- (ID<=12, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #12480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #13801, #13804 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #13359, #13606, #13718, #13958, #13965 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12502 `Ca <- (Al<=0.1, ID<=12, Na<=0) [RHS<=2]` | #12579, #12627, #12745, #12930, #13225, #13226, #13351, #13417, #13582, #14056 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #13362 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13961 `Ca <- (Al<=0.8, ID<=4, K<=0.2, Si<=0.2) [RHS<=2]` | #12505, #13639, #13876 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12506, #12510, #12526, #12642, #13696, #13968, #14017 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12630, #13869 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13972 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #12508, #12840, #13973 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12796 `Ca <- (Al<=0, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12509, #12512, #12513, #12641, #12643, #13261, #13265, #13607, #14015, #14021 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13970 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #12511 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12514 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #13649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12515, #12516, #12793, #12953, #13893 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12519 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=1.2, Si<=1.2) [RHS<=2]` | #12824 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #12811, #13431 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12835 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13569 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #12528, #12772, #13314, #13570 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12529 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #12583, #13389, #13619 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12530 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #13460 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12532 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #13635 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #12695, #12710, #12726, #12904, #13206, #13213, #13320, #13379, #13401, #13638, #13737, #13903, #13904 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #13201, #13925, #14003 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12536 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13211, #14004 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13325 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #12727, #13006, #13212, #13222, #13397, #13637, #13785, #13792, #13907 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12540 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0) [RHS<=2]` | #13068, #13111, #13112, #13816 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12542 `Ca <- (Ba<=1, ID<=12, Mg<=0, Si<=0.3) [RHS<=2]` | #13486 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12626 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #12544, #13358, #13360, #13449, #13717, #13879, #14061 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13722 `Ca <- (Al<=0.5, ID<=12, Si<=0) [RHS<=2]` | #12545, #12607, #12701, #12970, #13346, #14025 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12546, #12831, #13285, #13296, #13888 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12547 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12548 `Ca <- (Al<=0.8, Ba<=0, ID<=7, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13682 `Ca <- (Al<=1.2, ID<=12, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #12553, #12555, #13689, #13691, #13692 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13437 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #12554, #13436, #13448, #13687 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12814 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=2]` | #12556, #12798, #13684, #13815 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13807 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=2]` | #12558, #13694, #13699 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12564 `Ca <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #12559, #12563, #13701, #13703, #13704 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13428 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #12560, #13442 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #12561, #13693 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #12841 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13555 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #12565 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13546 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12566 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12568 `Ca <- (Ba<=0, Fe<=0, Na<=0.9, Si<=0, Type<=0) [RHS<=2]` | #12950, #12951 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13646 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #12569, #12764, #13266, #13578, #13579, #13805, #13806 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12570 `Ca <- (Al<=0.4, Ba<=1, K<=0, Na<=0.7, Si<=0.4, Type<=2) [RHS<=2]` | #12571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12572, #12780, #12830 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13626 `Ca <- (Fe<=0, ID<=12, K<=0.5, Si<=0) [RHS<=2]` | #12576, #13258, #13259, #13405, #13408, #13409, #13617 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #14054 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13363 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #12581, #13887, #14057 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12948 `Ca <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=2]` | #12582 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12585 `Ca <- (ID<=12, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12586, #12587, #12826 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #12588, #12823 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13278 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=0.8, Si<=1.2) [RHS<=2]` | #12589 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12592 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12590, #12591, #12593 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12594 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #13929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12595 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #12602 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12596 `Ca <- (Al<=0, K<=1.2, Na<=0.2, Type<=0) [RHS<=2]` | #12777, #13894 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769, #13311, #13764, #13905 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12601, #12746, #12766, #12767, #12782, #12898, #13277, #13418, #13566, #13623, #14038, #14043 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12604 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #12865 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12606 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #12833 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12842, #12843, #13910, #14087 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12612 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12867, #13591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13242 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.2, Si<=0) [RHS<=2]` | #12613, #12615, #12692, #12770, #12868, #12891, #12929, #12931, #12932, #12963, #12967, #12968, #12969, #13005, #13079, #13143, #13180, #13181, #13230, #13594, #13596, #13667, #13668, #13671, #13672, #13795, #14042 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14040 `Ca <- (Al<=0, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12614, #12617, #12621, #12622, #12917, #12957, #13247, #13250, #13576, #13666 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #14070 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12619 `Ca <- (Al<=0.1, Ba<=0, K<=0.5, Mg<=0.9, Si<=1.2) [RHS<=2]` | #12618, #13485 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13245 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #12620, #12927, #12928, #13096, #13165, #13223, #13374, #13677, #13799, #13800, #14045 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13371 `Ca <- (Ba<=0, Mg<=0.5, Na<=1.2, Si<=0) [RHS<=2]` | #12623, #12750, #13385, #13422, #13427, #13505, #13506, #13527, #13669, #13956, #13986 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13605 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.1) [RHS<=2]` | #12628, #12646, #13690 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12629 `Ca <- (Al<=1.1, ID<=12, K<=0, Na<=1.2, Si<=0.8) [RHS<=2]` | #12638, #13108, #13110 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12632, #12633, #13339, #13342, #13875 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12634 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12637 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #12635, #13103, #13260 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12636 `Ca <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #12645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12644 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #13657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12648 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #13107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13870 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #12650 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13105, #13283 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13872 `Ca <- (ID<=6, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #12652, #13109 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #13051 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12733 `Ca <- (Ba<=0, K<=0.4, Mg<=1.2, Na<=0.9, Si<=0.7) [RHS<=2]` | #12656, #12657, #12658, #13034 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12659 `Ca <- (Al<=1.2, Ba<=1, K<=0.4, Mg<=0, Na<=1.2, Si<=0.5, Type<=4) [RHS<=2]` | #12660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12755 `Ca <- (Ba<=0, K<=1.2, Mg<=0.5, Na<=0.8, Si<=0.9) [RHS<=2]` | #12661, #12708 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12703 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #12662, #12663, #12725, #13062, #13402, #13404 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13399 `Ca <- (Ba<=0, K<=0.9, Mg<=0.3, Na<=1, Si<=1.2, Type<=1) [RHS<=2]` | #12665, #13403 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12666, #13043, #13490, #13495, #13504, #13817, #13853 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13514 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #12667, #13509 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13848 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12668, #12671, #13141 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12669, #12869, #12893, #12894, #12918, #13022, #13139, #13140, #13463, #13473, #13512, #13837 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #13136 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.3, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #12670, #13845 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13049 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #12672 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13488 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=2]` | #12674 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13819 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.2, Si<=0.7, Type<=3) [RHS<=2]` | #12675 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12954 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12676, #13077 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13295 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #12677, #13534, #13740 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12678 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13849, #13855, #13862, #13867 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12712 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #12680, #12887 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13932 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12693, #12971, #12972 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13378 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #12682, #13205, #13630, #13831, #13916, #13996 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12730, #13513, #13833 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12684 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #13834 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12685 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=0.2, Type<=0) [RHS<=2]` | #12700, #12989 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #13479 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12718 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12688, #12874 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #12689, #13221 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12690, #13219, #13392 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12691, #12751, #13394 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13931 `Ca <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13193, #13985 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12742, #13173, #13182, #13507 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12702 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.8, Si<=0.4, Type<=2) [RHS<=2]` | #12748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12705, #12753, #13518 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12706, #12754, #13629, #13633, #13765, #13767, #13858, #14006 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12707 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=1.2, Type<=0) [RHS<=2]` | #12977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12711 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=1.1) [RHS<=2]` | #12942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13054, #13064, #13913, #13991 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12912 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12714, #12913, #13127 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12715 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.2) [RHS<=2]` | #13018, #13634, #13636 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12716 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=1.1) [RHS<=2]` | #12717, #13019, #13020 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12719 `Ca <- (Ba<=1, K<=1.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #12933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12720, #13478 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14039 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #14047 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12877 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12723, #12921, #12926, #13169, #13395, #13475 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #13396 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12728 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #13037, #13052, #13053 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #12756, #13377, #13484 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12732 `Ca <- (Ba<=0, K<=0.5, Mg<=1.2, Na<=1, Si<=0.6) [RHS<=2]` | #12731, #13031 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12734 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #12757, #12905, #13035, #13189, #13491, #13863 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13492 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=0.3, Si<=1) [RHS<=2]` | #12735, #12736, #12737, #13036, #13493 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12738 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.2) [RHS<=2]` | #13017, #13059 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12749, #13050, #13056, #13500, #13501, #13503, #13508, #13856 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12743 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.7, Si<=0.7) [RHS<=2]` | #13055, #13171, #13172, #13174, #13175, #13857 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12923 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=2]` | #12744, #12940, #12941, #13057, #13170, #13176, #13187, #13499, #13502 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12994 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=1.1, Type<=3) [RHS<=2]` | #12752, #12993 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13252 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #12759, #12765, #12949, #13070, #13072, #13113, #13257, #13292, #13571, #13627, #13952 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12760 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #12863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12864 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #12761, #14071, #14077 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13224 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #12763, #12768, #13227, #13231, #13233, #13313, #13661, #13670, #13936, #13940, #14066, #14088, #14089 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12779 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #12784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13315 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12783 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12787 `Ca <- (Al<=0.4, K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12788, #12789 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12791 `Ca <- (ID<=12, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #13603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13432 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #12792, #13279, #13284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12794 `Ca <- (Al<=0.7, ID<=12, Mg<=0, Na<=0.4) [RHS<=2]` | #13892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13726 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #12797, #13282, #13429, #13683, #13955 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #13700 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13702, #13706 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12804 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #14018 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13809 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #13708, #13711 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #13710, #13811 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13715, #13716, #13814 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12817 `Ca <- (Al<=0.7, ID<=12, Mg<=1.2, Na<=0) [RHS<=2]` | #13306, #13539 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12818 `Ca <- (ID<=12, K<=0.4, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #12834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12820 `Ca <- (ID<=3, K<=1.2, Mg<=1.2, Si<=0.2, Type<=0) [RHS<=2]` | #13984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #12821, #12850, #13430, #13886 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13642 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #12822, #13976 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12825 `Ca <- (Al<=1.2, ID<=12, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #12827, #12828 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12829 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12836 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12838 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12839, #13287 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12844, #12936, #13453, #14091 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12845 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12846 `Ca <- (Al<=0.2, ID<=12, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #13909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13367 `Ca <- (Al<=0.7, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #12848, #12849, #14092, #14093 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12851 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #13647, #13960 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12852 `Ca <- (Al<=0, ID<=9, Si<=0.2, Type<=0) [RHS<=2]` | #12855, #13262, #13602, #13610, #13962, #14016, #14024 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12853 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #12854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12857, #13451, #13452 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13167 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #13046 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12870 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.9, Si<=0.3) [RHS<=2]` | #12925, #13023, #13042, #13129, #13835, #13838 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12871 `Ca <- (Al<=0.2, K<=0.8, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #13021, #13130, #13664, #13673, #13836 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12872 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #12897, #12915, #12916, #13012, #13131, #13146 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12873, #13142, #13144, #13496, #13665 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985, #14028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13474 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #12876, #13497 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13476 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #12878, #12888, #12889, #13135 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #12920, #13168 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13530 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12881, #12883, #13147 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13480 `Ca <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #12882, #13482 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13847 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12885 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #13481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12935 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.2) [RHS<=2]` | #12890, #12910, #13125, #13126, #13133, #13159 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #12892, #13014, #13015, #13188 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12899 `Ca <- (Al<=1.2, K<=1, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13134, #13843 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12902 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #12900, #12903, #13121, #13123, #13157 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12908 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #12906, #13013, #13124 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12938 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #12907, #12909, #13120 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #13156, #13822 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13137, #13164, #13846, #13852 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13676 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=2]` | #12924, #13675 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #12937 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #13786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14031 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.2) [RHS<=2]` | #12946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13084 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12955, #12959, #13087 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13248 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13237 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13381 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.1, Si<=0.6) [RHS<=2]` | #12961 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12964 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #12984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13937 `Ca <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13425, #14076, #14081 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12975 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #13149, #13177 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12983 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12987 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12990 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #13091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #12991 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13561 `Ca <- (Al<=1.2, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #12998 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13798 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13027 `Ca <- (Al<=1.1, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #13007, #13009, #13844 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13592 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=2]` | #13010, #13599 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13024 `Ca <- (Al<=0.2, Ba<=1, K<=1.2, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #13048, #13840, #13866 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13674 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #13028, #13058, #13462, #13820, #13839, #13861 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #13030, #13851 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13033 `Ca <- (Al<=0.8, Ba<=1, K<=0.5, Mg<=0.9, Na<=1.2, Si<=0.4) [RHS<=2]` | #13040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13039 `Ca <- (Al<=0.3, Ba<=1, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #13045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13825 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.2, Si<=0.5, Type<=4) [RHS<=2]` | #13047, #13823, #13824, #13826, #13827, #13828, #13829, #13830 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13519 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13063, #13832 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13256 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=1.1) [RHS<=2]` | #13065, #13255, #13406, #14051 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13069, #13533 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13073 `Ca <- (K<=0.9, Mg<=0.7, Na<=0.8, Si<=1.1, Type<=0) [RHS<=2]` | #13114 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13727 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #13074, #13115, #13681 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13075 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13076, #13085, #13098, #13116, #13117, #13118, #13152, #13160, #13191, #13192, #13390, #13400 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13939 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #13078, #13426, #13988, #14086 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13081 `Ca <- (K<=0.5, Mg<=1.2, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #13082, #13119 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13770 `Ca <- (Al<=0.8, K<=0, Mg<=1.2, Na<=1.2, Type<=0) [RHS<=2]` | #13086, #13094, #13781 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13088 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #13154, #13161, #13162 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13093 `Ca <- (K<=0.3, Mg<=1.2, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #13089, #13092, #13151, #13158, #13163, #13178, #13179, #13763, #13782 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13090 `Ca <- (K<=1.1, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #13095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #13099, #13190, #13733, #13778, #13790 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13343 `Ca <- (Al<=0.7, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #13100, #13341, #14064 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13340 `Ca <- (Al<=0.7, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13101, #13344, #13348 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13106 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13494 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13132 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13521 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #13138 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #13148, #13214, #13756, #13783 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13153 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #13850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13769 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13155 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14072 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #13183, #13184, #13185, #13663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #13195, #14083 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13196 `Ca <- (K<=1.2, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #13987, #14082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13197 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #13204, #13454, #13465, #13466 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13774 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #13199, #13755 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #13202, #13842, #13927, #13997, #14002 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13203 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #13464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13207, #13919 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13216 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #14011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14012 `Ca <- (Al<=0.2, Ba<=1, K<=1.2, Mg<=0.1, Na<=0.9) [RHS<=2]` | #13217, #13459 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13218 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13220, #13921 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13253 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13276, #13331, #14013 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13271, #13993 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13915, #13999, #14000 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13280 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=1.2, Si<=1) [RHS<=2]` | #13281, #13288, #13290 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13289, #13714, #13813 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13294 `Ca <- (Ba<=1, ID<=1, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13535, #13738, #13980, #14094 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #13300, #13889 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13557 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.6, Na<=0.3) [RHS<=2]` | #13299, #13545, #13749 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13536 `Ca <- (Al<=1.1, Ba<=1, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #13301, #13625, #13739 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14060 `Ca <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=2]` | #13303 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13577 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #13307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13310 `Ca <- (Al<=0, K<=0, Si<=1.2, Type<=0) [RHS<=2]` | #13565, #13573, #14023 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13312 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #13967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13316 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13317 `Ca <- (Al<=0, K<=1, Mg<=0.4, Na<=1.2) [RHS<=2]` | #13898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13901, #14032 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #14008 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13758, #13762, #13772, #13777 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13759, #13766 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13334, #13760, #13761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13326, #13900 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13450 `Ca <- (ID<=12, K<=0.3, Si<=0) [RHS<=2]` | #13350, #13878 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13353 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13355, #13874, #13959 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13361 `Ca <- (Al<=0.1, ID<=4, Na<=1.2, Si<=0.5) [RHS<=2]` | #13611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13366 `Ca <- (Al<=0.1, ID<=9, Na<=0.1, Si<=0.7) [RHS<=2]` | #13538 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #13531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13372 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13794, #14027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13375 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #13581, #13797, #14034, #14035 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13380 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #13391 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13526 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #13407, #13458, #13793 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13655 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #13410 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #13902 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13524 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13541 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #13439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13457 `Ca <- (Al<=1.2, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #13515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469, #13498 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13483 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13470, #13477, #13516 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #14026 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #13472 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13528 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Si<=1) [RHS<=2]` | #13517 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13537 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13540 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13543, #13742 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13547 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #13553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13549 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=2]` | #13550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13751 `Ca <- (Ba<=0, ID<=9, K<=1.2, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13551, #13558, #13752 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13556 `Ca <- (Al<=1.1, Ba<=0, ID<=7, Mg<=1.2, Na<=0.7) [RHS<=2]` | #13552, #13744 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #13587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13662 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #13588 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13590 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #13597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13593 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #13598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14075 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #13600, #14084 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #13601, #14073 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13723 `Ca <- (Al<=0, ID<=9, Si<=0.1) [RHS<=2]` | #13608, #14019, #14022 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13914, #13918, #13995, #14007 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #13641, #13974, #13979 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13643 `Ca <- (ID<=2, K<=0, Si<=1.1, Type<=0) [RHS<=2]` | #13978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13650 `Ca <- (Ba<=0, ID<=12, K<=0, Na<=1.2, Si<=0.8) [RHS<=2]` | #13654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13652 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #13653, #13656 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13685 `Ca <- (Al<=0.7, ID<=12, K<=1.1, Mg<=0.3, Na<=1) [RHS<=2]` | #13709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13686 `Ca <- (Al<=1.2, ID<=12, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13695 `Ca <- (Al<=0.2, ID<=12, K<=0.4, Mg<=0.9, Na<=1) [RHS<=2]` | #13697, #13808 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13698 `Ca <- (Al<=0.7, ID<=8, K<=0.5, Mg<=1.2, Na<=1) [RHS<=2]` | #13705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #13977 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13734, #13775, #13789 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13779, #13780 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13776, #13788, #13906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13741 `Ca <- (Ba<=1, ID<=12, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13745, #13747 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13743 `Ca <- (Ba<=1, ID<=12, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13746 `Ca <- (Ba<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.6) [RHS<=2]` | #13753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13773 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13810 `Ca <- (Al<=0.5, ID<=10, Mg<=0.8, Na<=0.7, Type<=0) [RHS<=2]` | #13812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13841 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13859 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=0.2, Si<=1.2, Type<=3) [RHS<=2]` | #13860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13882, #13963 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13890 `Ca <- (Ba<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13990 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #13912 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13917 `Ca <- (Al<=1.1, Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=2) [RHS<=2]` | #13922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13920 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13923 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.3, Na<=1, Type<=2) [RHS<=2]` | #13924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14010 `Ca <- (Al<=0.3, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #13926 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13933 `Ca <- (Al<=0, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #14090 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13942 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #14062, #14063 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13981 `Ca <- (Ba<=0, ID<=2, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=2]` | #14095 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14079 `Ca <- (Al<=0.6, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #14080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15301 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #14099, #14112, #14125, #14375, #14398 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14100, #14378, #14709 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15331 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #14101, #14381, #14382, #15502, #15658, #15760 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14710, #15581, #15906 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14103, #14104, #14366, #14708, #15762 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15298 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #14105, #14365, #14399, #15771 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15138 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #14106, #14107, #14123, #14126, #14401, #14402, #14557, #14569, #14668, #15281, #15303, #15759, #15776, #15784 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14108, #14200, #14308, #15345, #15601 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14309 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14310, #14314 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14111 `Ca <- (Al<=0.2, ID<=3, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #14374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14113, #15314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15239 `Ca <- (Ba<=1, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14114, #14500 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14115 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14116, #14614 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14117, #14644 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14118 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14136, #14313, #14579, #14592 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #14596, #15191 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14145 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14121, #14260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14315 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14129 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #14568, #14663, #14665 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14132 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=1]` | #14302, #14578, #14595, #14623, #14642, #14656, #14802 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14133 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.2) [RHS<=1]` | #15187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14532 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #14134, #14192, #14193, #15563, #15600 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14137 `Ca <- (Al<=0.6, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14318 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14149 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14139, #14150, #15173, #15185, #15186 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14140 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14147, #15226 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14324 `Ca <- (ID<=7, K<=1.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14141, #14643 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14645 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14143 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #14483, #14859, #15190, #15320, #15860 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14144 `Ca <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14503 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14152 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14343, #14344, #14346, #14363, #15471, #15472, #15800 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15377, #15706, #15815, #15816 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14154 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=0) [RHS<=1]` | #14320, #14364, #14493, #14496, #15136, #15287, #15448, #15513, #15588, #15818 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14156 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #15135, #15359 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14158 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #14180, #15247 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14159 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=1]` | #14164, #14325, #14326, #14383, #14658, #14678, #14707, #14870, #15129, #15711, #15744, #15745, #15746, #15764, #15856, #15863 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #14162 `Ca <- (Ba<=0, ID<=2, Mg<=0, Si<=0.4) [RHS<=1]` | #14219, #14518, #14957, #14978, #15235, #15498, #15690, #15715, #15717, #15727, #15731 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #14165 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14169 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #14174, #15507, #15508 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14170 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.6, Si<=1.2) [RHS<=1]` | #14171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14172 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #14188, #14217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14173 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=1]` | #14245 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14528 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #14178, #14215, #14270, #14376, #14400, #15302, #15517, #15553, #15765 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14243, #14247 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14183, #14190, #15253, #15270, #15428, #15576 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #15265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14242, #14249 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14191 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #15545, #15548, #15551 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14194 `Ca <- (ID<=12, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15547, #15582 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #15347 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15335 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14196, #15220 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #14197, #15176 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14198 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #15559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15188 `Ca <- (ID<=3, K<=1.1, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=1]` | #14199, #14606 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15565 `Ca <- (Al<=0.6, ID<=3, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14201, #15564 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14202 `Ca <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14203, #14281, #14553 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15168 `Ca <- (Fe<=0, ID<=1, K<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14204, #14993, #15030, #15171, #15322, #15423 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14210 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14208, #14213, #14216 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15429 `Ca <- (Al<=0.5, Ba<=0, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #14209, #15735 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14211 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.6, Na<=1.2, Si<=1.2) [RHS<=1]` | #14214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14212 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.2) [RHS<=1]` | #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15256 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14222, #14223, #14238, #15257 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14224 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #14498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14225 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #14231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14226 `Ca <- (Al<=0.6, Ba<=0, ID<=8, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #14250, #14514 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15258 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14232, #14235, #15261 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15259 `Ca <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #14228, #14505 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15436 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14229, #15437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14230 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14307 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Na<=0) [RHS<=1]` | #14236, #14288, #14512, #14584, #14594, #14604, #14727, #14742, #14820, #14821, #14822, #15083, #15084, #15147, #15272, #15285, #15296, #15492, #15580, #15681, #15801 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14253 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14257 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=1]` | #14637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15263 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14258, #15266 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14888 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #14262, #15463 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15324 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #14265, #14321, #14357, #14387, #14470, #14481, #14489, #14491, #14524, #14529, #14653, #14667, #15140, #15291, #15453, #15493, #15544, #15546, #15578, #15694, #15770 | condizione ridondante × 21 |
| RHS=Ca, soglia 1 | #14267 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #15274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15520 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #14269, #14397, #15781 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15853 `Ca <- (Ba<=1, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #14271, #15438, #15754, #15755, #15912 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14273, #14403 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14276 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #15304, #15434, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14295 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.2, Si<=1, Type<=0) [RHS<=1]` | #14277, #14299, #15330 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14280 `Ca <- (ID<=6, K<=0.7, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14279, #15325 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14282 `Ca <- (ID<=11, K<=0.5, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14285 `Ca <- (ID<=12, K<=0.4, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14286 `Ca <- (ID<=12, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14287, #14292, #14300, #14559, #14585, #14639, #14641 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15177 `Ca <- (ID<=9, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #14289, #14301, #14583, #14622, #14640, #15197 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14290 `Ca <- (ID<=12, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #14625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14291 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14601, #14619, #14621 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #14296 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14298 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14306 `Ca <- (Al<=0, Na<=0, Type<=2) [RHS<=1]` | #15696 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14316 `Ca <- (Al<=0.8, ID<=8, Mg<=1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #14317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #14319 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14323 `Ca <- (ID<=8, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14679, #14803, #14814, #15149 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15595 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #14327, #14329, #14688, #14703, #15349 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14328 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #14692, #15697 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14330 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #14697 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15821 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14334, #14358, #14766, #14774, #14775, #14777, #14791, #14839, #14895, #14919, #14979, #14980, #14985, #15033, #15060, #15061, #15148, #15367, #15372, #15382, #15475, #15635, #15653 | condizione ridondante × 22; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15443 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #14335, #14337, #14497, #15791 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15161 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #14336, #14341, #14359, #14746, #14748, #14765, #14767, #14773, #14785, #14797, #14833, #14837, #14841, #14846, #14862, #14863, #14865, #14872, #15156, #15160, #15466, #15533, #15833, #15834, #15876, #15901 | condizione ridondante × 22; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14339, #14412, #14737, #14745, #14828, #14893, #15465, #15862 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #15462 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14345 `Ca <- (Al<=0, Ba<=1, K<=0.6, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14361, #14776, #14786, #15062, #15487, #15488, #15866 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900, #15469 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14349 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #15794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15362 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #14350, #14355, #15375, #15467 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14351 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14352 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14353 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14758, #14906 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14907, #15040 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14367 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.5, Si<=0.3) [RHS<=1]` | #14368, #14479 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14369 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=1.2, Si<=0.7) [RHS<=1]` | #14406, #15229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #15231 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14371 `Ca <- (Al<=0.2, ID<=12, K<=0, Na<=0.3, Si<=1.2) [RHS<=1]` | #14386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15785 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #14377, #14407 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14379 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14380, #14392, #14558, #15230 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15769 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #14384, #14551 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14388 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #15277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15151 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #14393, #14459, #14831, #15216, #15279, #15312, #15682 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14394 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.5, Si<=0.7) [RHS<=1]` | #15602 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15295 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #14405 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14408, #14537, #14539, #14722, #14723, #14724, #15309, #15348, #15669, #15910, #15911, #15913 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #14409, #14669, #14706, #15222, #15562, #15787 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15788 `Ca <- (Al<=0.7, ID<=1, K<=1.2, Si<=0.4) [RHS<=1]` | #14410 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15505 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14411, #15663, #15772, #15782 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14939 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414, #14959 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14958 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14417 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #14441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14912 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.4) [RHS<=1]` | #14418, #14956 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15479 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #14419 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14423 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #14435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14949 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #14424, #14425, #14945 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15700 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=1]` | #14426, #14436, #14440, #15702 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14427 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.8, Si<=0.6, Type<=2) [RHS<=1]` | #14428, #14429 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #15622 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15378 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=1]` | #14438, #14439, #14989, #15380 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14794 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14443 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14847 `Ca <- (Al<=0.2, K<=1, Mg<=0.7, Na<=1, Si<=0.2) [RHS<=1]` | #14444, #14848, #14991, #15114, #15123, #15125 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14982 `Ca <- (Al<=0.2, Ba<=1, K<=1, Mg<=0.7, Na<=1.2, Si<=0.3) [RHS<=1]` | #14445, #14446 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14988, #14990, #15376 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15538, #15633, #15648, #15649 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14876 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14454, #15024 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15130 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #14455, #14861, #14869, #15007, #15009, #15010, #15131, #15708, #15709, #15710, #15859, #15874, #15887, #15888, #15893, #15898 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15572 `Ca <- (K<=0.1, Mg<=1.2, Na<=0, Type<=0) [RHS<=1]` | #14457, #14462, #14734, #14879, #14880, #14916, #14943, #15015, #15016, #15021, #15085, #15090, #15092, #15096, #15098, #15383, #15417, #15704, #15802, #15835 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15514 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #14469, #14484, #14485, #14731, #14749, #14825, #15154, #15158, #15232, #15234, #15442, #15593, #15864 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14480 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=1]` | #14933, #14955 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15837 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #14486, #14778 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14487 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.5, Type<=3) [RHS<=1]` | #14917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15290 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #14494 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14499 `Ca <- (Ba<=0, ID<=4, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15242 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14502 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14506, #14590 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14507 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15748 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14508 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15749 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14509 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15750 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14510 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14511 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1, Type<=0) [RHS<=1]` | #14516, #15163 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15426, #15557, #15766 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14535 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #14525, #15599 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14527 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #15338, #15350, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14530 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #15221, #15351 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14531 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15343, #15670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15554 `Ca <- (Al<=0.5, ID<=4, K<=1.2, Mg<=0, Na<=0.5) [RHS<=1]` | #14538, #14638, #14670, #15556 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14542, #14544, #14545 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14547 `Ca <- (ID<=7, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14686 `Ca <- (Al<=0.8, ID<=5, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #14549, #14695 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15775 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #14550, #14693 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14552 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14554, #14647, #15172, #15180, #15552 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14555 `Ca <- (Al<=1.2, ID<=10, K<=0, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1]` | #14556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14560 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Mg<=1.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14580, #15327 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14562, #14682 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14566 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.9, Na<=0.8, Si<=1.1) [RHS<=1]` | #14564, #14565, #14567 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14570 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15328 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14574 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #14571, #14575, #15721 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14573 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14582 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14615, #14617, #14620 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14586 `Ca <- (Al<=0.6, ID<=12, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #14627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15019 `Ca <- (K<=0.3, Mg<=0, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #14587, #14636, #14651 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14589, #14602, #15195 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14591 `Ca <- (Al<=1.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=1]` | #15104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15192 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14593, #14598, #14616, #15204 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15205 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14597 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15206 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #14600, #15211, #15225 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14689 `Ca <- (Al<=0.5, ID<=10, K<=1.2, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14608, #14612 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14613 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #14609, #14632 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14694 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.2, Si<=0.3) [RHS<=1]` | #14611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14618 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14628 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #14635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14633 `Ca <- (Al<=0.3, ID<=6, K<=1.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14681 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14646 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14648 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #15329 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14649 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14654 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #14655, #14672 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14661 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=0.9, Si<=1) [RHS<=1]` | #14657, #14659, #14660, #14662, #14714, #14721, #15610 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14666 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #14696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14671 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=1.2, Si<=1.1) [RHS<=1]` | #15550, #15615, #15881, #15882 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15446 `Ca <- (Al<=0, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #14676, #15280, #15282 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14684 `Ca <- (Al<=0.7, ID<=4, K<=1.2, Mg<=0.2, Si<=0.3) [RHS<=1]` | #15212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14687 `Ca <- (Al<=0.6, ID<=12, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14807, #14812, #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14691 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #15609 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14698 `Ca <- (Al<=0.5, ID<=2, K<=1.2, Mg<=0.2, Si<=0.4) [RHS<=1]` | #14699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14704 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0, Si<=0.4) [RHS<=1]` | #15716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14715 `Ca <- (Al<=0.1, ID<=12, K<=1.2, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14713, #15605 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14716 `Ca <- (Al<=0.6, ID<=12, K<=1.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15908 `Ca <- (Ba<=2, ID<=12, K<=0.5, Mg<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #14717, #14718, #15907, #15914 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14726 `Ca <- (Al<=1, ID<=2, K<=1.1, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #14725, #15915 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14843 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #14729, #14840, #15421 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14735 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #14743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14781 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14741, #14867, #14884, #14976, #15031, #15065 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14747, #15008, #15364, #15789, #15843, #15857 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14790 `Ca <- (Al<=0.4, K<=1, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #14752, #14770, #14771, #14832, #15075, #15118, #15119, #15657 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14753 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #15861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14754 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14913 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #14756, #15039 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14815 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14761, #15900, #15905 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14763 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #15038 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14764 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #14914, #15896 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14772 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #15117, #15656 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #14817, #15063 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14780 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14783, #14920, #15064, #15067, #15636 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #15066, #15390 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15643 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14793 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #14818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #15404 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14798 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #14834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14903 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14801 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14806, #15405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15642 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14809 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14813, #15408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14811 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14987 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14816 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15831 `Ca <- (Al<=0.4, Mg<=1, Na<=0.4, Si<=0) [RHS<=1]` | #14827 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15116, #15655 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14851 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #14866, #14868, #14885, #15397, #15639 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14852 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.9, Type<=0) [RHS<=1]` | #14857, #15043, #15047, #15051, #15871, #15878 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15589 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #14871 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15828 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #14877, #15844 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14886 `Ca <- (Al<=1.2, Ba<=1, K<=0, Mg<=0.1, Na<=1.2, Si<=0.2) [RHS<=1]` | #14892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14887 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #14890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14889 `Ca <- (Al<=0.9, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #15464, #15491 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14896 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=1]` | #14975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14897 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14918, #14935, #15476, #15477, #15482 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14898 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #14921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14905 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14908 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14923 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14909, #14934 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15486 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Si<=0.9, Type<=2) [RHS<=1]` | #14910, #14967, #15481 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14925 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14932, #14942 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14941, #14962 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #15484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14952 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14954 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15807 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14964 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15409 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15470, #15489 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14986 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14992 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=1.2, Si<=0.2) [RHS<=1]` | #15422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15571 `Ca <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15027, #15122, #15570, #15579 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14996 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #14997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14999 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15069, #15094, #15621 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15000 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #15001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15121 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15013 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #15003, #15023, #15109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15005 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #15102, #15106 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15057, #15059, #15086, #15087, #15875, #15886 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15897, #15899 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15014 `Ca <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15017, #15089, #15097 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15100, #15101, #15105 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15664 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15028, #15665 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15034 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15076, #15081, #15641 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15036 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15903 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15037 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15869 `Ca <- (Al<=0.1, K<=1.2, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15041, #15044, #15045 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15585 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15042 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15046 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.7, Na<=1, Si<=1.1, Type<=0) [RHS<=1]` | #15627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15890 `Ca <- (Al<=0.1, K<=1.2, Mg<=1.1, Si<=0.7, Type<=0) [RHS<=1]` | #15048, #15885 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15889 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15049, #15073, #15870, #15880, #15883, #15884 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15623 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.7, Si<=1.2, Type<=0) [RHS<=1]` | #15050, #15626 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15054 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #15055, #15056 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15058 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15079, #15082 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15068 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15111 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8, Type<=0) [RHS<=1]` | #15077, #15326 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15113 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.1, Na<=1.2, Si<=0.7, Type<=0) [RHS<=1]` | #15078, #15647 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15080, #15120 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15115 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #15654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15528 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #15124 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15904 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15128 `Ca <- (K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15873 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15624 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15166 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.9) [RHS<=1]` | #15167, #15321, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15170 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #15849 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15201 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15179, #15203, #15210 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15341 `Ca <- (ID<=2, K<=0.3, Mg<=0.3, Na<=1.2) [RHS<=1]` | #15182, #15199, #15340, #15342 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15183 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #15219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #15189, #15558 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15218 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15200, #15207 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15202 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #15215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15243 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #15264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15244 `Ca <- (Ba<=1, ID<=1, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=1]` | #15751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15249 `Ca <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15269 `Ca <- (Ba<=1, ID<=6, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #15271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15273 `Ca <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #15678 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15516 `Ca <- (Al<=0, Ba<=0, ID<=9, Si<=0.1) [RHS<=1]` | #15275, #15276, #15427, #15519, #15783 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15308 `Ca <- (Al<=0.2, ID<=12, Na<=0.2, Si<=0) [RHS<=1]` | #15318, #15355, #15369, #15413, #15455, #15524, #15659, #15829, #15892 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15310 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #15315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15354 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #15419, #15527 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #15381, #15389, #15402, #15541 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #15416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15371 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.1, Si<=1.2) [RHS<=1]` | #15392, #15415, #15620 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15386 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15387 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.6, Si<=0.1) [RHS<=1]` | #15388, #15644 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #15399, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15431 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #15432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15577 `Ca <- (Ba<=0, ID<=2, K<=1.2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15433, #15501, #15757 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15435 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15500 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #15805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15543 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #15454 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15868 `Ca <- (Al<=0, K<=1.2, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1]` | #15473 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15474 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15478 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.1, Si<=0.7, Type<=2) [RHS<=1]` | #15645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15503 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #15763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15504 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #15661, #15768 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #15779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15509 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15511, #15512 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #15510 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15515 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #15758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15529 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15530 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #15531, #15625, #15628 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15534 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #15877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #15879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15540 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15536, #15629 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #15617 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15560 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=1) [RHS<=1]` | #15561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #15742, #15747 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15569 `Ca <- (Al<=0.2, ID<=3, Si<=0) [RHS<=1]` | #15712, #15842 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15583 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15574 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15613, #15687 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15575 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15675 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15586 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #15587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15592 `Ca <- (K<=0.3, Mg<=1, Na<=0.3, Si<=0) [RHS<=1]` | #15832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15603 `Ca <- (Al<=0.7, Ba<=1, ID<=12, K<=0, Mg<=1.2, Si<=0.4) [RHS<=1]` | #15713 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15604 `Ca <- (Al<=0.7, Ba<=0, ID<=12, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #15739 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15611 `Ca <- (Al<=0.5, Ba<=1, ID<=12, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15616 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15738 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15634 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15674 `Ca <- (Ba<=1, ID<=12, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=1]` | #15693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15680 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #15676, #15684 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15686 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15714, #15741 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15688 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15692 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15689, #15724, #15725, #15726 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15699 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #15701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15811 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #15705 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15728 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6) [RHS<=1]` | #15718, #15734 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15719 `Ca <- (Al<=1.2, Ba<=1, ID<=12, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15722 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15733 `Ca <- (Al<=0.5, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #15729, #15730, #15740 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15732 `Ca <- (Al<=0.3, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.2, Si<=0.6) [RHS<=1]` | #15736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #15817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15920 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4, Si<=0.7) [RHS<=0]` | #15976, #16051, #16231, #16238 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #15922 `Ca <- (Al<=0, ID<=12, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0]` | #15948, #15949, #15950, #15951, #15958, #15961, #15964, #16045, #16068, #16071, #16144, #16174, #16176, #16179, #16180, #16182, #16183, #16185, #16194, #16196, #16203, #16204, #16206, #16219, #16242, #16268, #16269, #16298, #16308, #16321, #16323, #16324, #16489, #16490 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=Ca, soglia 0 | #15923 `Ca <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #16142, #16143, #16175, #16177, #16297, #16307 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #15924, #15980, #16098, #16133, #16239, #16246, #16364, #16388, #16402, #16450, #16483, #16486 | condizione ridondante × 12 |
| RHS=Ca, soglia 0 | #15926 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #16233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15973 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #15927, #15928, #15932, #15933, #15935, #15953, #15954, #15955, #16033, #16087, #16096, #16097, #16099, #16149, #16150, #16151, #16155, #16158, #16159, #16172, #16198, #16215, #16223, #16225, #16237, #16295, #16296, #16301, #16316, #16328, #16396, #16401, #16405, #16408, #16410, #16415, #16417, #16433, #16435, #16436, #16438, #16439, #16440, #16455, #16456, #16460, #16464 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #16015 `Ca <- (Ba<=1, ID<=1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #15952, #15956, #15985, #16029, #16030, #16090, #16121, #16189, #16192, #16271, #16387, #16458, #16466 | condizione ridondante × 13 |
| RHS=Ca, soglia 0 | #15957 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #15979, #16228, #16330 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15997 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #16041, #16216 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15998 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16000, #16050, #16062 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16001 `Ca <- (ID<=2, K<=1.2, Mg<=0, Na<=0.1) [RHS<=0]` | #16124, #16125 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16188 `Ca <- (Al<=0.3, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16002, #16191 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16023 `Ca <- (Al<=0.4, ID<=1, K<=0, Na<=0.2) [RHS<=0]` | #16034, #16073, #16079, #16105, #16224, #16247, #16286, #16411 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16035 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #16117, #16119, #16362, #16492 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16443 `Ca <- (Al<=0.2, ID<=1, K<=0, Si<=1.1) [RHS<=0]` | #16036, #16043, #16085, #16116, #16120, #16229, #16280, #16336, #16448 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16289 `Ca <- (ID<=1, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #16042, #16048, #16049, #16058, #16082, #16083, #16084, #16094, #16100, #16217, #16226 | condizione ridondante × 11 |
| RHS=Ca, soglia 0 | #16052 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #16164 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16060 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #16154, #16227, #16232 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16064 `Ca <- (Al<=0.3, ID<=3, K<=0, Mg<=0.4, Na<=0.2) [RHS<=0]` | #16086, #16095, #16102, #16428, #16431 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #16287 `Ca <- (ID<=2, K<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #16080, #16138, #16141, #16156, #16218 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #16081 `Ca <- (Al<=0.7, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #16103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16092 `Ca <- (Al<=0.4, ID<=1, K<=0.5, Na<=0.2, Si<=0.2) [RHS<=0]` | #16093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16220 `Ca <- (Al<=0.2, ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #16140, #16145, #16167, #16173, #16187, #16199, #16201, #16208, #16209, #16211, #16235, #16299, #16320, #16326, #16327, #16409, #16421 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16426 `Ca <- (ID<=1, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16148 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16152 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16153, #16429 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16162 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #16163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16170 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #16171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16445 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #16236 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16470 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #16253 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16331 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #16349, #16352 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16333 `Ca <- (Ba<=0, ID<=4, K<=0, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #16339, #16344, #16357, #16365, #16366 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #16338 `Ca <- (Ba<=0, ID<=3, K<=0.5, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=0]` | #16494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16350 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16359 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16360, #16395 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16414 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16497 `Ba <- (Na<=1.2) [RHS<=3]` | #16499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16504 `Ba <- (Type<=12) [RHS<=3]` | #16498, #16500, #16501, #16502 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16532 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #16506, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16507 `Ba <- (Al<=0.5, Na<=1, Si<=0) [RHS<=2]` | #16815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16844 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #16508 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16509 `Ba <- (Al<=0, Na<=1.2, Si<=0.7) [RHS<=2]` | #16547, #16657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16521 `Ba <- (Al<=0.1, K<=0.8, Na<=1.2, Type<=3) [RHS<=2]` | #16515 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16756 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.2) [RHS<=2]` | #16519, #16593, #16598, #16636, #16644, #16645, #16659, #16678, #16684, #16719, #16720, #16746, #16764, #16767, #16769, #16790, #16791, #16792, #16809, #16810, #16827, #16830, #16851 | condizione ridondante × 16; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #16798 `Ba <- (Al<=0.1, K<=0.7, Na<=1.2) [RHS<=2]` | #16520, #16523 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16573 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #16522, #16571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16525 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #16560 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16528 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #16801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16845 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #16529, #16533, #16599, #16638, #16679, #16774, #16793, #16826, #16829 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16602, #16603 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16646 `Ba <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=2]` | #16535, #16754, #16808 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16594, #16637, #16651, #16752, #16753, #16755, #16781, #16784, #16786, #16787 | condizione ridondante × 11 |
| RHS=Ba, soglia 2 | #16537 `Ba <- (Ca<=3, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #16639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16538, #16541, #16575, #16627, #16642, #16647, #16749, #16782, #16807, #16811 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16542 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #16665 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16543 `Ba <- (Ca<=1, K<=0.7, Na<=1.2, Si<=0.5) [RHS<=2]` | #16544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16697 `Ba <- (Al<=0.4, K<=1.2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16548, #16723 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16549 `Ba <- (Al<=0.5, K<=1, Na<=1, Si<=1.2, Type<=3) [RHS<=2]` | #16557, #16561, #16721, #16724 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16710 `Ba <- (K<=1.2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | #16550, #16706, #16712 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16655 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16707 `Ba <- (K<=1.2, Na<=1, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16664, #16709 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16554 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16563 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16691 `Ba <- (Al<=0.2, K<=1.1, Na<=0.6, Si<=1) [RHS<=2]` | #16555 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16698 `Ba <- (Al<=0.5, K<=0.7, Na<=1.2, Si<=0.1) [RHS<=2]` | #16564, #16570, #16624, #16660, #16661, #16699, #16702, #16772, #16776 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16701 `Ba <- (Al<=0.4, K<=1.2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16567 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569, #16631 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16765 `Ba <- (K<=0.1, Mg<=1.2, Type<=2) [RHS<=2]` | #16574, #16591, #16739 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16608 `Ba <- (Al<=1, K<=0.5, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16576, #16788, #16852 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16731 `Ba <- (K<=0.4, Si<=1.2, Type<=1) [RHS<=2]` | #16577, #16601, #16606 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16818 `Ba <- (K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16600, #16605, #16672, #16728 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16716 `Ba <- (Ca<=4, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16580, #16675 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16676 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #16581, #16632, #16683, #16761, #16762, #16763, #16778, #16805, #16825, #16831 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16582, #16620 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16643 `Ba <- (Al<=0.4, K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16583 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16630 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16628 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16589 `Ba <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.7) [RHS<=2]` | #16621 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592, #16771 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16595 `Ba <- (Ca<=2, ID<=12, Si<=0.7) [RHS<=2]` | #16597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16750 `Ba <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=2]` | #16607, #16751, #16785 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16715 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16713 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16617 `Ba <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #16839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16623, #16725, #16726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16626, #16634 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16633 `Ba <- (Al<=1, Ca<=3, K<=0.5, Si<=1.2, Type<=4) [RHS<=2]` | #16635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16640 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.2, Si<=0.3) [RHS<=2]` | #16806, #16824 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16653 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16654, #16658, #16685, #16689, #16692 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16656 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16662 `Ba <- (Al<=0.1, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #16694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16837 `Ba <- (ID<=12, Na<=1.2, Si<=1.2) [RHS<=2]` | #16663, #16741 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16804, #16816 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16670 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16677, #16760 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16680 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16693 `Ba <- (Al<=0.2, K<=1.2, Na<=0.7, Si<=0.7) [RHS<=2]` | #16695, #16696, #16722 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16733 `Ba <- (K<=0.7, Si<=0.2, Type<=4) [RHS<=2]` | #16714 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16717 `Ba <- (Ca<=3, Mg<=1.2, Na<=0.2) [RHS<=2]` | #16738, #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16743 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16783 `Ba <- (Ca<=3, ID<=12, K<=0.1) [RHS<=2]` | #16745, #16758 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16794, #16795, #16796 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16819 `Ba <- (K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16843 `Ba <- (Al<=0.2, Na<=0) [RHS<=2]` | #16834 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16847 `Ba <- (K<=0.1, Si<=1.2) [RHS<=2]` | #16849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17203 `Ba <- (Al<=0, ID<=12) [RHS<=1]` | #16853, #16854, #16876, #17288, #17335, #17424, #17574 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #16856 `Ba <- (Al<=0.1, ID<=3, Na<=1.2) [RHS<=1]` | #16989, #17227, #17336 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17409, #17427 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16860, #16939, #17045, #17464 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16890, #16916, #17077 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #16951, #17053, #17065, #17235, #17240, #17305, #17543 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #16959, #17058, #17245, #17247, #17546 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #17060, #17073, #17250, #17281, #17298 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16866, #16935, #16981, #17239, #17242 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16867 `Ba <- (Al<=0.6, ID<=12, K<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #16868, #16869 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #17109, #17153, #17154, #17155, #17313, #17333 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17156 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #16872, #17332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16875 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #17091, #17141, #17334, #17386, #17422, #17510, #17565 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #16894, #17309 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #16880, #16956, #17059, #17072, #17285 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17284 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #16881, #16882, #17286, #17547, #17548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16883, #16899, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16887, #16891, #16892, #16928, #17035, #17036, #17056, #17057, #17074, #17075, #17076, #17078, #17158, #17202, #17323, #17355, #17356, #17370, #17415, #17436, #17448, #17452, #17497, #17498, #17516, #17579 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #17459 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #16885, #16927, #17041, #17302, #17420, #17421, #17560 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16886, #16907, #17024, #17027, #17028, #17029, #17030, #17031, #17032, #17034, #17037, #17038, #17040, #17042, #17043, #17117, #17120, #17123, #17124, #17125, #17126, #17127, #17128, #17133, #17134, #17137, #17139, #17159, #17165, #17167, #17175, #17176, #17177, #17181, #17194, #17199, #17300, #17301, #17324, #17325, #17326, #17327, #17345, #17361, #17364, #17374, #17375, #17376, #17444, #17445, #17449, #17450, #17451, #17457, #17458, #17472 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 1 | #17273 `Ba <- (Al<=0.2, ID<=12, K<=0.1, Type<=0) [RHS<=1]` | #16888, #17531 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17005, #17222, #17287, #17343, #17418, #17456 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16895, #16896, #16938 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16898, #16948, #17453, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193, #17525 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16903 `Ba <- (Ca<=2, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #17552 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17110 `Ba <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1]` | #16905, #17205 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16915, #17004, #17462, #17589 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #17010 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #16909, #16914, #17112, #17113, #17209, #17357, #17490 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #16911 `Ba <- (Al<=0.7, Ca<=1, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17507 `Ba <- (Al<=0.3, Mg<=1, Si<=1.2, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17506 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16918 `Ba <- (Al<=0, Ca<=0, Si<=0.2) [RHS<=1]` | #16992, #17096, #17172, #17200, #17261, #17447, #17529, #17556 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17022 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #16920, #17135, #17136, #17140, #17185, #17271, #17381, #17468, #17469, #17471 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #16922, #17269, #17553, #17554 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #17270 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17001, #17002, #17009, #17312 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17338, #17340, #17384, #17392, #17394, #17396 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17538 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.2) [RHS<=1]` | #16930 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17539 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #16982, #17535, #17540, #17541 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16934, #16968, #17341, #17395, #17484 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988, #17187, #17211, #17282, #17342, #17410, #17429, #17475, #17530 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17587 `Ba <- (Al<=1, K<=1.2, Mg<=0.3, Si<=1, Type<=0) [RHS<=1]` | #16937, #17080, #17087, #17100, #17101, #17102, #17581, #17586, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17315 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16941, #16943 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17003, #17008, #17481 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17317 `Ba <- (Al<=1.2, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #16944, #16973, #17213 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17231, #17401 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #16952, #17237, #17256, #17524, #17544 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17228 `Ba <- (Al<=0.8, Ca<=4, ID<=4, Na<=0.4) [RHS<=1]` | #16953, #16990, #17233 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16955 `Ba <- (Al<=0.8, ID<=8, Mg<=0.9, Na<=0.4) [RHS<=1]` | #16954, #16966, #17052, #17229, #17234, #17251, #17454, #17550 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17337 `Ba <- (Al<=0.2, ID<=12, K<=0.7, Na<=0.3) [RHS<=1]` | #16957, #16958, #17243 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16962, #17246, #17339 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16963 `Ba <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16965, #17252 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16967 `Ba <- (Al<=0.5, ID<=11, Mg<=1.2, Na<=0.2) [RHS<=1]` | #17230, #17455 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #16969, #17348, #17398 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17520 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #16972, #17179, #17267, #17268, #17466, #17467 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17090 `Ba <- (K<=0.4, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16975, #17082, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17489 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.2) [RHS<=1]` | #16976, #17189, #17488 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16985 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0.3, Si<=1) [RHS<=1]` | #16978, #16979, #16980, #16984, #16986, #17191, #17192, #17388 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16991 `Ba <- (Ca<=1, ID<=12, K<=0.4, Si<=0.4) [RHS<=1]` | #16997, #17067, #17254 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993, #17352, #17542 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17275, #17536, #17537 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16995, #17063, #17257, #17262, #17479, #17480 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16996 `Ba <- (Al<=0.4, ID<=12, Si<=0.5, Type<=0) [RHS<=1]` | #16998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #16999, #17408, #17527, #17528, #17551 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17006 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #17011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17015 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #17095, #17171, #17201, #17259, #17260, #17437, #17438, #17439, #17443, #17446, #17461, #17474, #17477, #17573 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #17020, #17044 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17289 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #17021, #17145, #17184, #17215, #17318 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17322 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #17023, #17441 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17562 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #17025, #17033, #17116, #17174 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17039 `Ba <- (Al<=0.7, Ca<=0, Na<=0.8, Si<=0.8) [RHS<=1]` | #17118, #17119, #17121, #17122, #17129, #17130, #17131, #17132, #17138, #17162, #17163, #17164, #17166, #17168, #17169, #17170, #17173, #17178, #17180, #17182, #17195, #17358, #17359, #17360, #17362, #17363, #17365, #17366, #17367, #17368, #17369, #17371, #17372, #17378, #17379, #17380 | condizione ridondante × 36 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17048 `Ba <- (Al<=0.7, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=1]` | #17049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17050 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17493 `Ba <- (Al<=0.4, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=1]` | #17051, #17108, #17347, #17419 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17150 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Mg<=1, Si<=1.2) [RHS<=1]` | #17054, #17152, #17351 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #17055, #17062, #17264 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17248 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.5) [RHS<=1]` | #17061, #17549 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17253 `Ba <- (Al<=0.7, Ca<=3, ID<=2, Si<=1.2) [RHS<=1]` | #17064, #17511, #17521 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17578 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #17068, #17224, #17226, #17425 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17069 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.2) [RHS<=1]` | #17303, #17487, #17545 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #17306 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17084 `Ba <- (K<=1.2, Mg<=1, Na<=0.8, Si<=1.2, Type<=0) [RHS<=1]` | #17079, #17085, #17098, #17114 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115, #17568 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17147, #17206, #17214, #17294, #17319, #17440, #17508, #17564 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17148, #17272, #17478, #17534 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17160 `Ba <- (Al<=0.7, Ca<=0, Na<=1, Si<=1.1, Type<=3) [RHS<=1]` | #17161, #17196, #17198, #17373, #17377 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17186 `Ba <- (Ca<=2, ID<=12, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17390, #17393 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17432 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #17197 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17207, #17353, #17442, #17460, #17496, #17517 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #17218, #17331 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17219 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #17533 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17221 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #17532 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17255, #17522 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #17249, #17296, #17485 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17465 `Ba <- (Ca<=0, Na<=0.7, Si<=1.2, Type<=3) [RHS<=1]` | #17266 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17576, #17577 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17308 `Ba <- (Al<=0.4, K<=1.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #17311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17314 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #17320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17383 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #17470, #17518, #17561, #17563 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17391, #17526 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17423 `Ba <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=1]` | #17569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17592 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #17596, #17607, #17612, #17622, #17628, #17630, #17639, #17641, #17643, #17648, #17669, #17680, #17682, #17685, #17691, #17702, #17710, #17721, #17727, #17743, #17750, #17751, #17753, #17754, #17758, #17769, #17772, #17780, #17789, #17807, #17809, #17817, #17824, #17827, #17830, #17859 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17600, #17603, #17605, #17619, #17627, #17632, #17646, #17659, #17660, #17661, #17662, #17673, #17674, #17675, #17676, #17677, #17688, #17698, #17699, #17701, #17707, #17737, #17738, #17739, #17740, #17760, #17761, #17765, #17790, #17791, #17792, #17793, #17794, #17799, #17800, #17801, #17811, #17812, #17813, #17814, #17815, #17833, #17834, #17841, #17845, #17847, #17848, #17854, #17858, #17874, #17880, #17884, #17885 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #17594 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #17705, #17709, #17728 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17819 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #17595, #17601, #17610, #17620, #17623, #17626, #17629, #17631, #17633, #17634, #17635, #17637, #17638, #17640, #17642, #17647, #17649, #17656, #17663, #17671, #17681, #17683, #17686, #17700, #17703, #17712, #17722, #17741, #17745, #17767, #17770, #17773, #17784, #17803, #17804, #17808, #17816, #17825, #17828, #17831, #17843, #17844, #17846, #17849, #17850, #17851, #17882, #17886, #17887, #17889, #17890 | condizione ridondante × 51 |
| RHS=Ba, soglia 0 | #17810 `Ba <- (Al<=0.3, ID<=2, K<=1.2, Si<=0.1) [RHS<=0]` | #17597, #17690, #17693, #17696, #17788, #17868, #17883 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17732 `Ba <- (Al<=0.3, Ca<=1, ID<=6, Na<=0.8, Si<=0.1) [RHS<=0]` | #17598, #17667, #17672, #17689, #17692, #17695, #17734, #17787 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17599 `Ba <- (Al<=0.2, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #17666, #17670, #17731, #17735, #17856 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17618, #17715, #17723, #17729, #17762, #17766, #17779, #17818, #17837, #17840 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17644, #17687, #17781, #17783, #17852, #17853 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17614, #17650, #17744, #17746, #17747, #17755, #17759, #17775 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17624, #17714, #17778 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17652 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #17658, #17664, #17679, #17684, #17706, #17719, #17748, #17797, #17805, #17861, #17862, #17864, #17866, #17867, #17872, #17873, #17875, #17876, #17877, #17878 | condizione ridondante × 20 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17665, #17694, #17730, #17786 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17668 `Ba <- (Al<=0.3, ID<=9, K<=1.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17733, #17855 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17742 `Ba <- (Ca<=2, ID<=12, Na<=0, Si<=0.1) [RHS<=0]` | #17697, #17708, #17720, #17726, #17749, #17768, #17771, #17782, #17802, #17806, #17821, #17826, #17829, #17842 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17713 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #17756, #17757, #17774 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17832 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #17822, #17823, #17836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17869 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #17870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17898 `Fe <- (Ba<=12) [RHS<=1]` | #17892, #17894, #17896, #17897, #17900 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #18016 `Fe <- (Al<=0.2, ID<=12, K<=0.6) [RHS<=0]` | #17902, #18015 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #17952, #18017 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17910 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #17944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18153 `Fe <- (Ca<=4, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #17999 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17940 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #17914, #17945 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18152 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #17996 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #18132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #18093, #18095 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17925 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #18019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17941 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #17928, #17946 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17930 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #18131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18051 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #17931, #18124 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17986 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17942 `Fe <- (Al<=0.5, Ca<=1, Si<=0.1) [RHS<=0]` | #17947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17943, #18041, #18054, #18104 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17948 `Fe <- (K<=0.1, Na<=1.2, Type<=2) [RHS<=0]` | #18059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17949, #17994, #18026 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #17958, #18057, #18127 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #17956, #17957, #18122, #18123, #18126, #18128, #18143 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #17959 `Fe <- (Ca<=2, ID<=12, K<=0.7, Si<=0.4) [RHS<=0]` | #17972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18024 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #17960, #18025, #18144 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18142 `Fe <- (Al<=0.5, ID<=12, K<=0.7, Si<=0.4) [RHS<=0]` | #17961, #18023 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18136 `Fe <- (K<=0.3, Mg<=1.2, Si<=0.4) [RHS<=0]` | #17962, #18107, #18147 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17966 `Fe <- (Al<=0.7, Ca<=1, Na<=0, Si<=1.2) [RHS<=0]` | #17967, #18099 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17971 `Fe <- (Ca<=2, ID<=9, Na<=0.8, Si<=0.7) [RHS<=0]` | #17969, #18103 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18134 `Fe <- (Mg<=1.2, Na<=1.1, Si<=0.4, Type<=2) [RHS<=0]` | #17976, #18133 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17978 `Fe <- (Al<=0.5, Na<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #18022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17987, #18130, #18148, #18149 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17988, #18069, #18138 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18097 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Na<=1.2) [RHS<=0]` | #17989, #18013, #18108 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18084 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #17990, #18172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17991 `Fe <- (Al<=0.2, ID<=12, Mg<=1.2) [RHS<=0]` | #18139 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #18014, #18112 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18036 `Fe <- (Na<=0, Si<=1.2, Type<=1) [RHS<=0]` | #18004, #18032, #18082 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18021 `Fe <- (Al<=0.2, K<=0.6, Si<=1.2, Type<=2) [RHS<=0]` | #18005 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18118 `Fe <- (Ca<=1, ID<=5, K<=0.7) [RHS<=0]` | #18027, #18120 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18121 `Fe <- (Ca<=2, ID<=4, Type<=0) [RHS<=0]` | #18028, #18119, #18165 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18101 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18044 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #18042, #18129, #18157 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #18045, #18173 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18063 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #18163 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18067, #18135 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18070 `Fe <- (Al<=0.3, ID<=7, Si<=1.2) [RHS<=0]` | #18145 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18090 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #18140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18166 `Fe <- (ID<=9, Na<=0.3, Si<=1.2) [RHS<=0]` | #18169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18184 `Type <- (Ba<=12) [RHS<=6]` | #18177, #18179, #18181, #18182, #18183 | sbilanciata × 5 |
| RHS=Type, soglia 6 | #18178 `Type <- (Na<=1.2) [RHS<=6]` | #18180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196, #18199 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18197, #18200 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #18194 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #18189, #18201 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18213, #18216 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #18209 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #18217, #18220 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 3 | #18226 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #18222 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18231 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #18228, #18229, #18237, #18242, #18246, #18247, #18256, #18265, #18267, #18268, #18270, #18271, #18272, #18278, #18282, #18292, #18295, #18300, #18301, #18302, #18304 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18254 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #18285 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18255 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #18289 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18348, #18349, #18350, #18361 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18308 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #18335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18309, #18324, #18409 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18455 `Type <- (ID<=7, Na<=0.5, Si<=1.2) [RHS<=1]` | #18310, #18329, #18344, #18431, #18443 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18446 `Type <- (ID<=8, Na<=0.3, Si<=1.2) [RHS<=1]` | #18311, #18330, #18345, #18432 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18433 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #18312, #18336 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18404 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #18313, #18328, #18340, #18343, #18421, #18425, #18430 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18346 `Type <- (Ba<=1, ID<=3, Na<=0.8) [RHS<=1]` | #18314, #18332, #18434, #18454 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18315 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #18320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18347, #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18414, #18417, #18440, #18442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18358, #18370, #18435 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416, #18441 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18327 `Type <- (ID<=3, K<=0.3, Na<=1.2) [RHS<=1]` | #18352, #18357 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18339, #18371, #18444 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394, #18415, #18429, #18445 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18420 `Type <- (ID<=1, Mg<=1) [RHS<=1]` | #18341, #18364, #18385, #18406 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18351 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.7, Si<=1.2) [RHS<=1]` | #18381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411, #18412 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18388, #18396 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18438 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18359, #18367 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18449 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #18360, #18410, #18426, #18437, #18439 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424, #18456 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18373 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #18392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18375 `Type <- (Al<=0.2, ID<=12, K<=0, Na<=0.7) [RHS<=1]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18376 `Type <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18377 `Type <- (Al<=0.1, ID<=12, K<=0, Na<=1.2) [RHS<=1]` | #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18378 `Type <- (Al<=0.4, ID<=12, K<=0, Na<=0.5) [RHS<=1]` | #18393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18399 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #18401, #18402 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18413 `Type <- (Al<=0.5, ID<=12, Si<=0) [RHS<=1]` | #18453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18738 `Type <- (Ca<=2, ID<=1, Na<=0.7) [RHS<=0]` | #18460, #18496, #18579, #18610, #18626, #18629, #18638, #18648, #18704, #18723 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18628 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #18461, #18611, #18739 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18630, #18714, #18740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18464 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #18631, #18715, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18706 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #18465, #18511, #18512, #18513, #18529, #18705, #18730 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18613, #18633, #18639, #18717, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18470, #18567 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #18468 `Type <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #18607 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471, #18484, #18501, #18594 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18632 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #18474, #18479, #18489, #18519, #18590, #18601, #18662 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18500, #18599 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18477 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #18485, #18491, #18492, #18502, #18503, #18508, #18582, #18595, #18602, #18625, #18693 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18478 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18486, #18504, #18600 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18493 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #18526, #18691 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18497, #18499, #18580, #18581, #18647 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18498 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18555 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18577 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #18507, #18680, #18719, #18722 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18525 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #18622, #18624, #18689, #18690 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18528 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #18533 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18724 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #18554, #18556 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18573 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #18663, #18713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18583 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #18729, #18732, #18733 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18597 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18634 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #18656, #18694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18650 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #18659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18672 `Type <- (Al<=0.3, ID<=8, Mg<=0.2, Si<=0) [RHS<=0]` | #18700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18721 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #18681, #18682 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18710 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #18726, #18727, #18728, #18731 | condizione ridondante × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=10) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10756 | `Ca <- (K<=1.2) [RHS<=10]` | 2252 |
| 10758 | `Ca <- (Type<=4) [RHS<=10]` | 1832 |

Copertura: Cov(A→B) = 79.91%, Cov(B→A) = 97.60%; il minimo è 79.91%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 9614 regole riduce il termine quadratico di circa **3.8 volte** ((18747/9614)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4951 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_2/soglia_12/rfd_potate_glass_107_2_soglia_12.csv`
