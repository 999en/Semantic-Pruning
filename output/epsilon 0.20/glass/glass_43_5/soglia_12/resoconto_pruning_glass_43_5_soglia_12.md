# Potatura semantica delle RFD — glass_43_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_43_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 9552 |
| RFD rimosse | 9195 |
| Riduzione | 49.0% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 9552 |
| Cluster con più di una RFD | 1985 |
| Cluster da una sola RFD | 7567 |
| RFD con donor set vuoto (non fuse) | 6625 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.85x |

## Lettura del risultato

La riduzione è 49.0% (9195 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1985 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=1. Cluster di 16 regole; rappresentante scelta: #7488 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7454 | `K <- (Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2, Type<=2) [RHS<=1]` | 5 | 486 | 1.6522 | 0.1552 | sbilanciata (somma distanze 1.6522 contro 1.1944) |
| 7488 | `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | 5 | 529 | 1.1944 | 0.0000 | **rappresentante** |
| 7552 | `K <- (Al<=0.8, Ba<=0, Ca<=5, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | 6 | 524 | 1.1924 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #7552 ha 6 attributi LHS contro 5 di #7488, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 33 regole; rappresentante scelta: #14691 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 14186 | `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | 5 | 8 | 3.3889 | 0.1250 | sbilanciata (somma distanze 3.3889 contro 0.6250) |
| 14689 | `Ca <- (Al<=0.5, ID<=10, K<=1.2, Mg<=0.1, Si<=0.3) [RHS<=1]` | 5 | 7 | 3.5000 | 0.1250 | sbilanciata (somma distanze 3.5000 contro 0.6250) |
| 14691 | `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | 5 | 8 | 0.6250 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #14691 ha la somma di distanze minima (0.6250). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #14689 (3.5000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #14 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #29, #52, #127, #170, #175, #201, #202, #207, #217 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #49, #63, #261, #293 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #16 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #51, #177, #212 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #95 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #24, #25, #31, #32, #108, #120, #123 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #65 `Na <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #26, #27, #78, #83, #104 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #58 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #28, #62 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #30, #141, #206, #281, #282 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #46, #234 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #236 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #38 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #122, #278 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #244 `Na <- (Al<=0.7, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.2]` | #41, #47, #55, #113, #117, #128, #245 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #240 `Na <- (Al<=0.2, ID<=3, K<=0, Si<=0.9) [RHS<=1.2]` | #42, #45, #109, #242, #256 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #97 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #48, #219 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #50 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #93, #115 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #56 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #59 `Na <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #82 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #61, #126, #200 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71, #203 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #79 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #148, #159, #183, #197, #199, #290 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #94 `Na <- (Ca<=1, ID<=3, K<=0, Mg<=1.2) [RHS<=1.2]` | #110, #121 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #101 `Na <- (Ca<=4, K<=0, Si<=0, Type<=1) [RHS<=1.2]` | #139, #149, #151, #160, #179, #181, #198, #274, #291 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #134 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #116, #246 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #277 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #193, #269, #270, #284, #286 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #155, #158, #287 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #150 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #161, #178 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #167 `Na <- (Al<=0.1, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.2]` | #182, #223 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #260 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196, #275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #209, #259, #280 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #210 `Na <- (Al<=1.1, Ca<=1, ID<=2, Mg<=1.2, Si<=0.7) [RHS<=1.2]` | #214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #401 `Na <- (ID<=12, Mg<=0, Si<=0.1) [RHS<=1.1]` | #294 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #344, #354, #376, #399 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #297 `Na <- (Al<=0.5, ID<=12, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #305 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #299, #355, #356, #377, #381 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #341, #374, #384 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #313 `Na <- (Al<=0.1, K<=0, Si<=0) [RHS<=1.1]` | #302, #316, #321, #327, #332, #335, #337, #362, #366, #389, #394, #397, #398, #402 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #364 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #325 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #365 `Na <- (Al<=0.1, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #367 `Na <- (Al<=0.3, Ca<=3, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #368, #403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #404 `Na <- (Al<=0.4, K<=0.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #371, #405 | sbilanciata × 2 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #412, #415, #431, #437, #440, #444, #446, #450, #451 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1 | #453 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434 | condizione ridondante × 4 |
| RHS=Na, soglia 1 | #420 `Na <- (Ca<=2, ID<=5, K<=0, Si<=0.1) [RHS<=1]` | #416, #454 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #430 `Na <- (ID<=7, K<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #417 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #435, #447 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #425 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #426, #429, #439, #443, #449, #452, #455 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #438 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #500 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #463, #465, #478, #484, #493, #495, #498 | condizione ridondante × 7 |
| RHS=Na, soglia 0.9 | #482 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #464, #466, #470, #490 | condizione ridondante × 4 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #494, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #474 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #483 `Na <- (ID<=4, K<=0.2, Mg<=0, Si<=0.1) [RHS<=0.9]` | #489 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #544 `Na <- (Al<=0.5, ID<=4, Mg<=0, Si<=0.1) [RHS<=0.8]` | #518 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #585 `Na <- (Al<=0.1, ID<=8, Si<=0) [RHS<=0.7]` | #565, #579, #580, #583, #593, #594 | condizione ridondante × 6 |
| RHS=Na, soglia 0.6 | #618 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #598, #599, #601, #612, #613, #615, #619, #620, #624, #633, #635 | condizione ridondante × 11 |
| RHS=Na, soglia 0.6 | #602 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.6]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #645 `Na <- (Al<=0.1, ID<=9, K<=0.1, Mg<=0.1, Si<=0) [RHS<=0.5]` | #646, #647, #649, #657 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.4 | #680 `Na <- (Al<=0.1, ID<=11, Mg<=0, Si<=0) [RHS<=0.4]` | #678 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #700 `Na <- (Al<=0.1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #691 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #707 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=1.2]` | #753, #754 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #725 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #712, #713, #714, #728, #729, #730, #731, #789, #790, #791, #793, #794, #797, #807 | condizione ridondante × 14 |
| RHS=Mg, soglia 1.2 | #716 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #734 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #739 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #792 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #749 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #773, #783, #787, #803 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #778 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #766 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #767, #768, #769, #774 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.2 | #804 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #786 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #822 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #836, #837, #839, #842, #896 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.1 | #829 `Mg <- (Al<=0.5, Ca<=1, ID<=12, Na<=1.2, Si<=0) [RHS<=1.1]` | #900, #901 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #832 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #830 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867, #918 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #876, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860, #894, #906 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1009 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1015, #1098, #1112 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #922 `Mg <- (Al<=0.8, Ba<=0, Ca<=1, Na<=1, Si<=0, Type<=0) [RHS<=1]` | #923, #1072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1101 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.1, Type<=3) [RHS<=1]` | #927, #1102 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #963, #965, #969, #974, #985, #992, #1030, #1053 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #991 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #994 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #996, #1039, #1066 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1064, #1067, #1111 | condizione ridondante × 6 |
| RHS=Mg, soglia 1 | #999 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1000 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1116 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #1078, #1079, #1080, #1087 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1392 `Mg <- (Al<=0.5, ID<=12, K<=0.1, Si<=0) [RHS<=0.9]` | #1122, #1123, #1157, #1169, #1211, #1212, #1214, #1241, #1267, #1268, #1269, #1298, #1303, #1306, #1307, #1310, #1337, #1405 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1154 `Mg <- (Al<=0, ID<=12, K<=0, Na<=1.1) [RHS<=0.9]` | #1125, #1156, #1160, #1166, #1183, #1232, #1345, #1347, #1375, #1382, #1383, #1390, #1393 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.9 | #1128 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #1193, #1439 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1134 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1357 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1148, #1266, #1373 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1192 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1404 `Mg <- (Al<=0, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.9]` | #1189, #1190, #1304 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1206 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1209 `Mg <- (Al<=0.2, ID<=12, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1221, #1222 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1311, #1312 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1217 `Mg <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1319, #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1396 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #1218 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1219 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1220, #1316, #1317 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1223 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1224 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #1276, #1277, #1389, #1391, #1394, #1402, #1408, #1422 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.9 | #1231 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #1237, #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1351 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=1, Si<=0.4) [RHS<=0.9]` | #1248, #1249, #1250, #1251, #1264, #1265, #1362, #1430 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1314 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1279 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1289, #1344 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1300 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1339, #1397 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1438 `Mg <- (Ca<=1, ID<=9, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1334, #1335, #1336, #1440, #1441 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1413 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1444 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #1467, #1507, #1518, #1566, #1570, #1575, #1590, #1596, #1623, #1654, #1655 | sbilanciata × 6; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1595, #1630, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #1462 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #1492, #1495, #1512 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #1463 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #1493, #1516 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1464 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #1496 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1465 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1484 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1489 `Mg <- (Al<=0.1, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.8]` | #1474 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1520 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #1490, #1542, #1565, #1635, #1658 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1506 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1632 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #1649, #1656 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #1639 `Mg <- (Ca<=1, K<=0.3, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668, #1790 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1703 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1747, #1748 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1780 `Mg <- (Al<=0, ID<=4, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #1699, #1789, #1791 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1710, #1740, #1755, #1771, #1772, #1779, #1782, #1792 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #1784 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1712 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #1724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1713 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #1738, #1775 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1717 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #1785, #1787, #1788 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894, #2043 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #2034 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #1895, #1936, #2015, #2023, #2026 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017, #2044 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1965 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #1902, #1915, #1941, #1949, #1951 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #2042 `Mg <- (Al<=0, Ca<=1, ID<=3, Na<=0.2) [RHS<=0.5]` | #1931, #1992, #2057 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #1935, #1946, #2052, #2056 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1944 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #1945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1947, #2055 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2107, #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2109 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.4]` | #2126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2110 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2193, #2196, #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2158 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #2183 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2170, #2211 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2189, #2198, #2208 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #2215 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2197 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2205 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #2202, #2219 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2232, #2233, #2265 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #2309 `Mg <- (Al<=0, ID<=4, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #2251 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2263 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2297 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2294 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #2278, #2279, #2315 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #2355 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #2330 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2429 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2411, #2425, #2458, #2488, #2492 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2412 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.4, Type<=4) [RHS<=1.2]` | #2415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2523 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.2]` | #2413 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2443 `Al <- (Ca<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #2414, #2460, #2463 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2419 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #2453 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2487 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2420, #2427, #2471, #2473, #2499, #2509, #2515 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2502 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2422 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #2470, #2504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501, #2508, #2510, #2512 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2464, #2469, #2503, #2514 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2428 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2430, #2462, #2490 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493, #2496, #2527 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2533 `Al <- (Na<=0.1, Si<=1.2, Type<=0) [RHS<=1.2]` | #2437, #2468, #2480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2445 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=1.1) [RHS<=1.2]` | #2457, #2459, #2489 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2485, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2474, #2484, #2532 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2536, #2582, #2621, #2647, #2648, #2682, #2695, #2698 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2539, #2546, #2733, #2735 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2600 `Al <- (Ca<=0, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2537, #2547, #2601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2538, #2544, #2684, #2686 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2575 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2541, #2549, #2551, #2569, #2583, #2593, #2603 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #2543 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=1.1]` | #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2548, #2550, #2570, #2617, #2678, #2679 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2668 `Al <- (Ca<=1, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2556, #2565, #2580, #2616, #2630, #2631, #2632, #2645, #2669, #2690, #2699, #2708 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2568, #2628, #2673, #2692, #2700, #2703, #2710 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2726 `Al <- (ID<=9, Na<=0.2, Si<=1.2) [RHS<=1.1]` | #2561, #2651 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2562, #2607, #2653, #2655, #2657, #2670, #2671, #2719 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2627 `Al <- (K<=0.5, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2585, #2590, #2694 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2709 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2646, #2683, #2728 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2677 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2571, #2618 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2634 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2659, #2661, #2737 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2574, #2663, #2666, #2696 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581, #2697, #2730 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2589 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #2597, #2629, #2644, #2706 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 1.1 | #2592 `Al <- (Ba<=1, K<=0.4, Mg<=0.2, Na<=0, Type<=4) [RHS<=1.1]` | #2596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2595 `Al <- (Ca<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.1]` | #2702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2608 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2739, #2756, #2758, #2760, #2793, #2831, #2853, #2883, #2885, #2893, #2916, #2952, #2958, #2959, #2968, #2985, #3000, #3019 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2740, #2759, #2794, #2861, #2913, #2960, #2967, #2984, #3001 | condizione ridondante × 9 |
| RHS=Al, soglia 1 | #2986 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2741, #2838, #2894 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3006 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2802, #2837, #2868, #2927, #2941 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2882 `Al <- (Ca<=1, ID<=11, K<=0.7, Na<=0.3) [RHS<=1]` | #2744, #2801, #2836, #2859, #2867, #2925, #2939, #2940, #2997 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745, #2797, #2884, #2890, #2938, #3005, #3021 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2768, #2923, #2982, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2747, #2805, #2845, #2852, #2857, #2858, #2866, #2914, #2922, #2947, #2949 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2748, #2752, #2803, #2809, #2830, #2846, #2848, #2869, #2901, #2902, #2908, #2910, #2933, #2956, #2957, #2978, #2981, #3017 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2751 `Al <- (Ba<=1, K<=0.4, Na<=0, Si<=0.3) [RHS<=1]` | #2771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2800, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755, #2860 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2757, #2917, #2936, #2970, #3022 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2777 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821, #2888 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2774 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2816, #2975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2786 `Al <- (Ca<=1, K<=0, Mg<=0, Na<=0.3) [RHS<=1]` | #2780, #2813, #2820, #2828 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2785 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.1) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2791, #2792, #2823, #2915 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2795 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2924, #3002, #3007 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2844, #2855, #2897, #2919, #2950, #2972, #3003 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2799 `Al <- (Ca<=1, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #2798, #2806, #2807, #2851, #2854, #2865, #2948 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2998 `Al <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=1]` | #2810, #2849, #2850, #2903 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2812 `Al <- (Ca<=0, ID<=12, Si<=0.6) [RHS<=1]` | #2988 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2873 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #2815, #2990 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2832 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #2839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3009 `Al <- (Ba<=1, ID<=6, Na<=0.7, Si<=0.4) [RHS<=1]` | #2833, #2834, #2840, #2961, #2962, #2963, #2964, #3010 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2841 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #2843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2954, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2920 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=1]` | #2896, #2898 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2926, #3008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004, #3023 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3063, #3164, #3186, #3251, #3395 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3064, #3166, #3172, #3188, #3253, #3396 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3029 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3066, #3171, #3197, #3272, #3276, #3306, #3379, #3380, #3403 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3031 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #3056, #3057, #3067, #3162, #3234, #3248, #3291, #3294, #3330, #3377, #3425 | condizione ridondante × 11 |
| RHS=Al, soglia 0.9 | #3032 `Al <- (ID<=9, K<=0.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #3182, #3333 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3033 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #3189, #3334 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3181 `Al <- (Ca<=1, ID<=12, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3034, #3035, #3113, #3178, #3190, #3192, #3204, #3335, #3336, #3371 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3038, #3039, #3193, #3233, #3237, #3243, #3321, #3338, #3409 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3445 `Al <- (Ca<=3, ID<=7, Na<=0) [RHS<=0.9]` | #3042, #3053 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3071, #3392, #3405 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3045, #3046, #3112, #3121, #3122, #3278, #3304, #3307 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3275 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3047, #3048, #3058, #3060, #3114, #3115, #3262, #3271, #3311, #3312, #3314 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3075, #3086, #3109, #3207, #3283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3051 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #3085, #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3345 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059, #3062, #3316 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3061, #3264, #3315 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3120, #3123, #3124, #3159, #3221, #3299, #3305, #3378 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238, #3260, #3308, #3447 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069, #3081, #3090, #3439 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3089, #3119, #3132, #3156, #3209, #3215, #3280, #3297, #3309, #3341, #3352, #3368, #3376, #3402, #3406, #3412 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3091 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3093, #3134, #3219, #3324, #3381 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3092, #3096, #3111, #3137, #3138, #3139, #3140, #3169, #3180, #3187, #3229, #3252, #3269, #3273, #3288, #3319, #3323, #3382, #3387 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3094 `Al <- (Ba<=1, Mg<=0, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3135, #3136, #3261, #3303, #3386 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3095, #3098 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3097 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #3383, #3388 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3148 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #3104, #3107, #3110, #3155, #3228, #3281 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3125 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #3105, #3108, #3220 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3216, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3344, #3347, #3408, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202, #3203, #3417 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3131, #3290, #3358, #3418 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3144, #3212, #3214, #3292 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3151, #3157, #3282, #3438 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3397 `Al <- (Ca<=0, ID<=12, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #3163, #3255, #3257, #3301, #3313, #3399, #3400, #3401 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3165 `Al <- (ID<=7, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3295 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3167, #3170 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3168 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3194 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3174, #3175, #3195, #3267, #3268, #3270 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3176, #3340 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3235 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #3179, #3183, #3185, #3191, #3263, #3265, #3337, #3339, #3446, #3448 | condizione ridondante × 10 |
| RHS=Al, soglia 0.9 | #3198 `Al <- (Ba<=0, ID<=8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3372, #3373 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3356 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3328 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3231, #3404, #3419, #3420 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3239, #3332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3250 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #3325, #3326 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3277 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #3317 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3422, #3444 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3357, #3359 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451, #3588 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3537 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #3452, #3619, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3477 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #3453, #3482, #3511, #3527, #3534, #3558, #3589, #3590, #3602, #3603, #3605, #3719, #3729 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3460, #3462, #3463, #3473, #3518, #3543, #3544, #3580, #3622, #3636, #3712, #3713, #3754 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3493, #3599, #3711, #3726 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3541, #3617, #3669 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3476, #3478, #3524, #3563, #3618, #3658, #3659, #3684, #3687, #3699, #3700, #3701, #3710, #3720, #3721, #3722 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3498, #3512, #3528 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3484, #3539, #3575, #3577, #3634, #3648, #3650, #3653, #3679, #3681, #3689, #3715 | condizione ridondante × 12 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3488, #3509, #3510, #3525, #3526, #3591, #3592, #3724 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3490, #3497, #3513, #3515, #3531, #3560, #3593, #3595 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3496, #3514, #3516, #3530, #3532, #3533, #3562, #3594, #3596, #3672, #3723, #3728 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3500 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3704, #3706, #3707, #3708, #3709, #3730 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3501 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3747 `Al <- (Ca<=2, ID<=12, Na<=0) [RHS<=0.8]` | #3502, #3598, #3607, #3732 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3508 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #3611, #3635, #3641, #3651, #3654 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3538 `Al <- (ID<=1, K<=1.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #3613, #3642, #3645, #3665, #3691, #3702, #3735, #3739 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3629 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3564, #3656, #3662, #3666, #3736 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3570 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #3631, #3646, #3675 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3627 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3664, #3734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3772, #3777, #3780, #3843, #3869, #3870, #3880, #3939, #3955, #3999, #4001, #4035, #4059 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3760, #3815, #3893, #3896, #3910, #3923, #4074, #4076, #4078 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #3763 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.7]` | #3841, #3915, #3920 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3766, #3774, #3785, #3803, #3806, #3855, #3901, #3926, #3946, #3951, #3960, #3986, #4007, #4014 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #3879 `Al <- (ID<=12, K<=1.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3767, #3773, #3775, #3804, #3909, #3963, #3965 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #4037 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3771, #3881, #3907, #3957, #3964, #3992, #4060, #4077, #4099 | condizione ridondante × 9 |
| RHS=Al, soglia 0.7 | #3776 `Al <- (ID<=7, K<=0.3, Mg<=1.2, Si<=0) [RHS<=0.7]` | #3877 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3792, #3864, #3865 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3904 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #3793, #3809, #3821, #3856, #3857, #3866 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3808 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #3795, #3807, #3820, #3859, #3860, #3861 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3805, #3922, #3971, #4012, #4058 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3811 `Al <- (Ba<=0, Ca<=1, ID<=12, Na<=0) [RHS<=0.7]` | #3852, #3872, #3928, #3930, #3979, #4000 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3813, #3814, #3832, #3882, #3895, #3908, #3941, #3988, #4034, #4038, #4071, #4075, #4085 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3989, #4050 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3822 `Al <- (Ca<=2, ID<=12, Na<=0, Si<=0.7) [RHS<=0.7]` | #4083, #4084 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3980, #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4089, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3911, #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3833, #3995, #4040, #4044, #4048, #4088 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4031 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3844, #3883, #3884, #3938, #3952, #3990, #4003, #4041 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4052 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3845, #3998 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3853 `Al <- (Ba<=0, ID<=7, K<=1.2, Na<=0, Type<=0) [RHS<=0.7]` | #3873, #4022 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3891 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #3862 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3874 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #3899, #3959 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3916, #3921, #3924 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3886, #3890, #3905, #3970, #3975 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3918, #3972 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3894 `Al <- (ID<=8, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3903, #3925, #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #4080 `Al <- (Fe<=0, ID<=1, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.7]` | #3944, #3950 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3993 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3994, #4042 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3997 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4029 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #4004 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4015 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #4057 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4222 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #4100, #4103, #4106, #4167, #4200, #4382, #4392, #4393, #4396, #4398, #4435, #4441, #4470, #4472 | condizione ridondante × 14 |
| RHS=Al, soglia 0.6 | #4172 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #4101, #4102, #4134, #4179, #4180, #4195, #4196, #4201, #4264, #4295, #4307, #4308, #4309, #4323, #4334, #4342, #4346, #4390 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4216 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4104, #4225, #4368 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4218 `Al <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.6]` | #4105, #4226, #4274, #4397, #4438, #4471 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4115 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #4109, #4117, #4128, #4161, #4189, #4193, #4246, #4290, #4345, #4355, #4452, #4457 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4125, #4127, #4129, #4130, #4138, #4157, #4159, #4261, #4289, #4297, #4381, #4405, #4439 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4131 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #4320 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4169, #4190, #4317, #4322, #4399, #4427, #4469, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4139, #4198, #4291, #4294, #4306, #4406, #4416, #4428, #4429, #4448 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413, #4418 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408, #4436 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4202 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4292 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.6]` | #4162, #4191, #4273 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4310 `Al <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4181, #4303, #4305, #4316, #4339, #4352, #4458, #4460 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4337 `Al <- (Ba<=0, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4183, #4184, #4187, #4335, #4338, #4343 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4217 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4185, #4230, #4231, #4235, #4245, #4311, #4312, #4313, #4336, #4354, #4358, #4359, #4365, #4407, #4419, #4422, #4430, #4431, #4433, #4442, #4459 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4186, #4237, #4266, #4344, #4366, #4367 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4447 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4194, #4197 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4199 `Al <- (Ba<=0, ID<=5, K<=0.3, Na<=0.1, Si<=1) [RHS<=0.6]` | #4213, #4244 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4232, #4238, #4362, #4370, #4420 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4233 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4239, #4267, #4268 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4234, #4240 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4315 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4247 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4363, #4426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4277, #4296, #4446 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4544 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4481, #4692, #4715, #4743, #4756 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4538 `Al <- (Ca<=2, ID<=10, Mg<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #4483, #4546, #4609, #4713, #4734, #4759 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4510, #4511, #4553, #4731 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4620 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #4509, #4541, #4564, #4683, #4703, #4752, #4758 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4563 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #4515, #4570, #4578, #4581, #4623, #4639, #4647, #4652, #4653, #4667, #4668, #4681, #4690, #4735, #4757, #4760, #4765, #4788, #4789 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #4531 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4613, #4702, #4708, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #4732 `Al <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0.5]` | #4558, #4560, #4679, #4766 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #4646 `Al <- (ID<=1, K<=0, Na<=0.9, Si<=0.3) [RHS<=0.5]` | #4572, #4573, #4619, #4661, #4666, #4685, #4701, #4718, #4787 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4651 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #4574, #4691 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4654 `Al <- (ID<=6, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.5]` | #4660, #4669, #4711 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4742 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #4670, #4693 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4680, #4684, #4786 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4794 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #4791, #4869, #4876, #4879 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4885, #4906, #4930, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4818 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #4850, #4851, #4894, #4945, #4946 | condizione ridondante × 5 |
| RHS=Al, soglia 0.4 | #4821 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #4854, #4881, #4888, #4892, #4959 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4964 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #4999, #5006 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5158 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #5122, #5232, #5423, #5501, #5539 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125, #5258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5127 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.2]` | #5178, #5187, #5215, #5432, #5433, #5455 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5271, #5335, #5355, #5381 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5296 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5131, #5148, #5152, #5220, #5237, #5248, #5302, #5324, #5341, #5343, #5359, #5363, #5364, #5366, #5367, #5368, #5392, #5414, #5449, #5470, #5507, #5518 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5201, #5238, #5304, #5399 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5538 `Si <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=1.2]` | #5135, #5136, #5247, #5305, #5337 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5402, #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5150, #5303, #5340, #5342, #5401 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5151, #5287, #5317, #5318, #5323, #5357, #5362, #5365, #5437, #5445, #5446, #5448, #5461, #5463, #5488 | condizione ridondante × 15 |
| RHS=Si, soglia 1.2 | #5154 `Si <- (Al<=0.3, Ca<=1, ID<=10, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5508 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #5155, #5200, #5202, #5280, #5344, #5345, #5510, #5511, #5516, #5531, #5532, #5533, #5534 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189, #5380 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160, #5214, #5233, #5264, #5265, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5163 `Si <- (Ba<=0, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5244, #5267, #5336, #5385, #5411, #5499, #5520 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5170, #5171, #5261, #5270, #5273, #5320, #5377, #5386, #5404, #5436, #5476, #5519 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5174, #5371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5500 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5190, #5308 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5249, #5301, #5360, #5391, #5397, #5468, #5469, #5526 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5297, #5370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5236, #5395, #5523 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5239, #5251 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5241, #5410, #5434, #5478 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5266 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5283, #5339, #5348, #5416, #5419 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5294, #5356, #5384, #5474 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307, #5393 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5421 `Si <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=1.2]` | #5316, #5487 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5398 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5438, #5440 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5405 `Si <- (Al<=0.1, K<=0.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #5407, #5477 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5553, #5634, #5638, #5643, #5644, #5682, #5696, #5703, #5715, #5716, #5749, #5818, #5847, #5851 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5554 `Si <- (Al<=0.4, Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5753, #5761, #5815 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5559, #5722, #5725, #5760, #5799 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5653, #5683, #5828 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5579, #5580, #5582, #5590, #5593, #5595, #5600, #5732, #5736, #5737, #5743 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5577 `Si <- (Ca<=1, ID<=12, Mg<=0.8, Na<=0.2) [RHS<=1.1]` | #5744 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5601 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5742 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5731, #5830, #5853 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5819 `Si <- (Al<=0.1, Ca<=4, ID<=1, Mg<=0.3) [RHS<=1.1]` | #5620, #5808 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5624, #5627 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5626 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5658, #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5629, #5659, #5692, #5758, #5772, #5801, #5802 | condizione ridondante × 7 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5723, #5757 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657, #5795, #5842 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5718, #5719 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5713 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5717 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5803 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5805 `Si <- (Al<=0.1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.1]` | #5775 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6119, #6167, #6168, #6169 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5860 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #6130, #6135, #6146 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5867 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5870, #5983, #6077, #6082, #6136, #6137, #6141, #6217, #6220 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #6018 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5878 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #5918, #5919 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5894 `Si <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883, #5900, #5901, #5914, #6122 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5907 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5887 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #5952, #6112 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5897, #5922, #6104, #6109, #6110, #6118, #6123, #6165, #6255, #6267, #6279 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5898 `Si <- (Ca<=1, ID<=6, Mg<=0.8, Na<=0.2) [RHS<=1]` | #5916, #6085 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6238 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6246 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5921 `Si <- (ID<=3, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5947, #5948, #5950, #5953, #6057, #6064, #6080, #6090, #6092, #6189, #6212 | condizione ridondante × 11 |
| RHS=Si, soglia 1 | #5924 `Si <- (ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #5942, #5944, #5974, #6026, #6054, #6059, #6061, #6066 | condizione ridondante × 8 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #5954, #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5955 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6086, #6254 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6113, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6252 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #6236, #6237 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6506 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #6294, #6337, #6356, #6375, #6416, #6469, #6545, #6563 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6300, #6317, #6478 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6302 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6312, #6313, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6329 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #6390, #6427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6330 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #6355, #6377, #6419, #6431 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418, #6426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6368 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6398, #6399, #6456, #6461, #6464, #6468, #6499, #6505, #6521, #6524, #6528, #6529 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #6373 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6410, #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6425 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6483 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6575, #6576, #6593, #6595, #6602, #6623, #6626, #6627, #6628, #6637, #6667, #6669, #6694, #6699, #6707, #6718, #6721, #6742, #6744, #6745, #6770, #6773, #6788, #6789, #6790, #6798, #6800, #6840, #6868, #6872, #6874, #6877, #6879, #6882 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852, #6855 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6625, #6633, #6638, #6691, #6723, #6729, #6835, #6884 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6629 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #6630, #6668, #6702, #6708, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6634 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #6796, #6797, #6839 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6671 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #6703, #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6692 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #6727, #6836 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6784 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0, Mg<=0.1, Na<=0.6) [RHS<=0.8]` | #6799, #6802, #6844 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6928 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #6940, #6948, #6949 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997, #7044, #7045, #7047 | condizione ridondante × 5 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7096, #7102, #7108, #7128, #7143 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7278, #7303 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7251 `K <- (Al<=0.8, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7270, #7276 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7279 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7259, #7263, #7275 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7258, #7267, #7268, #7269 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7260 `K <- (Al<=0.6, Ca<=3, Si<=0) [RHS<=1.2]` | #7264, #7297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7261 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #7273, #7274 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7262 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #7290, #7293, #7294, #7296 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7277 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7265 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7286, #7288, #7299, #7300 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7343 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7386 `K <- (Ba<=0, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #7306, #7382 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7314, #7334, #7336, #7340, #7404, #7425, #7429 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #7310 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #7329, #7427 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7416 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #7311, #7380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7417 `K <- (Ca<=1, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7367, #7392, #7413 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7313, #7322, #7323, #7324, #7325, #7342, #7366, #7369, #7370, #7376, #7384, #7389 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7333, #7335 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7424 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #7317, #7318, #7319, #7419 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7414 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #7320 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7321, #7326, #7345, #7378, #7390, #7391, #7415 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7328, #7344, #7365, #7377, #7379, #7385 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7426 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7331, #7428 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7353, #7383, #7421 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7337 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #7338, #7354 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7349 `K <- (Al<=0.4, Ca<=3, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7348, #7350, #7398, #7399, #7400 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #7368 `K <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #7351 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7381 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7405 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7361 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.2) [RHS<=1.1]` | #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7363, #7372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7387 `K <- (Ba<=0, Na<=0.7, Si<=0.1) [RHS<=1.1]` | #7393 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7395 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.1) [RHS<=1.1]` | #7396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7402 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #7403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7420, #7423 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7434 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7433, #7474, #7498, #7500, #7515, #7516, #7548, #7565, #7568, #7578, #7583 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=K, soglia 1 | #7488 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | #7435, #7454, #7489, #7490, #7529, #7532, #7540, #7542, #7546, #7550, #7551, #7552, #7553, #7554, #7569 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7462, #7463, #7528, #7560, #7585, #7587 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7437, #7440, #7443, #7464, #7470, #7513, #7537 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475, #7502, #7510, #7584 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7491 `K <- (Al<=1.1, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=1]` | #7441, #7536 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447, #7497 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7563 `K <- (Ca<=1, Na<=0.9, Si<=1.2, Type<=2) [RHS<=1]` | #7444, #7446, #7482, #7494, #7561 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7453, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7501 `K <- (Ba<=0, Ca<=2, ID<=8, Type<=0) [RHS<=1]` | #7448, #7472, #7473, #7476, #7499, #7514, #7517, #7566, #7567 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 1 | #7588 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #7449, #7479, #7480, #7580 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7526, #7558, #7559, #7573, #7574, #7581, #7592 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7452, #7579, #7591 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7531 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.2, Si<=0.6) [RHS<=1]` | #7455, #7534 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456, #7465, #7466 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459, #7495, #7503, #7518, #7576 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460, #7544 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7509 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7521 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.2) [RHS<=1]` | #7477, #7483, #7484, #7520, #7523, #7530, #7541, #7575 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7487 `K <- (Al<=1.1, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=1]` | #7486, #7555, #7557 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7564, #7571, #7572 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7524 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #7535 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7577, #7582 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7743 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #7596, #7602, #7634, #7635, #7643, #7645, #7652, #7653, #7672, #7687, #7726, #7736, #7742, #7756 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7597, #7615, #7617, #7628, #7673, #7697, #7698, #7699 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #7642 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #7598, #7639, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7600, #7611, #7627, #7663, #7664, #7676, #7691, #7709, #7720 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7607, #7608, #7609, #7610, #7612, #7614, #7638, #7655, #7686, #7688, #7713, #7744 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7723 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #7613, #7657, #7711, #7712, #7718, #7721, #7724 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7616 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7618, #7661, #7662, #7685, #7700, #7706, #7734, #7735, #7754 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #7751 `K <- (Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7690, #7710, #7747, #7750 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7622, #7623, #7692, #7746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7715 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=2) [RHS<=0.9]` | #7624, #7636, #7637, #7654, #7714, #7717, #7737, #7739, #7755 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7630, #7656, #7666, #7668, #7670, #7696, #7719, #7729, #7731 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7741 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7632, #7640, #7641, #7669, #7722, #7730 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7682 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #7646, #7648, #7671, #7678, #7680, #7702 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7647 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.9, Type<=4) [RHS<=0.9]` | #7681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7740 `K <- (Ba<=1, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=0.9]` | #7649, #7650, #7683, #7703, #7704, #7705, #7716 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7725 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #7749, #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #7727 `K <- (Al<=1.2, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #7732, #7733, #7738 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8142 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #7760, #7761, #7762, #7784, #7787, #7800, #7829, #7888, #7893, #7935, #7957, #7958, #7969, #7971, #7996 | condizione ridondante × 15 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7872 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #7764 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #7947, #7980, #8078, #8103 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7766, #7791, #7794, #7795, #7798, #7880, #7894, #7934, #7966, #8000, #8003, #8080, #8109 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7789, #7869, #7870, #7871, #7874, #7890, #8004, #8026, #8027, #8033, #8090 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7770, #7972 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7772, #7812, #7840, #7843, #7879, #7912, #7915, #7918, #7985, #8045, #8055, #8091, #8114, #8128, #8131, #8157 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7878 `K <- (Ca<=1, ID<=12, Si<=0.5) [RHS<=0.8]` | #7773, #7779, #7781, #7838, #7844, #7987, #7989, #8044, #8115, #8116, #8118, #8134 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7837, #7920, #8062, #8063, #8092, #8093, #8098, #8119 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #7992, #8023 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7876 `K <- (Ca<=0, ID<=12, Si<=1) [RHS<=0.8]` | #7778, #7877, #7927, #7940, #7941, #8054, #8057, #8064, #8112, #8117, #8127, #8130, #8132, #8154 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7862, #7865, #7904, #7928, #7929, #7939, #8043, #8133 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #8041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8083 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=4) [RHS<=0.8]` | #7785, #7954, #8100 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7786 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #7788, #8074, #8111 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7889 `K <- (Al<=1.1, Ba<=0, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=0.8]` | #7790, #7830, #7900, #7998 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #7955 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #7792 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7956 `K <- (Al<=0, Ca<=1, Na<=1.2, Type<=4) [RHS<=0.8]` | #7793 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7799, #7895, #8001, #8002, #8007, #8009, #8014 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7801, #7863, #7922, #8094, #8149 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #7802, #8037, #8150 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916, #7945, #7982 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7856, #7860, #7905, #7973, #8035, #8146, #8147 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7917 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7807, #7809, #7810 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7808, #7886, #7898, #7993, #8069, #8070 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7811, #7988, #7990 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #8082, #8086, #8087 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #8101 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8075 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #7820, #7821, #7835, #7995 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7825, #7827, #8024 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8122 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #7826, #7949, #7963, #8015, #8106, #8145 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7828, #7854, #7965, #7967, #7968, #7975, #8040, #8104, #8143 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7832, #7833, #7875, #8025 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #7841, #7853, #8095, #8096 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7913, #7919, #7944, #7986, #8046, #8049, #8050, #8061 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #8158 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #7847, #7852, #7861, #7937, #8060 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7859 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #8079, #8110 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7881, #7960, #8011, #8072, #8073 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7882, #7887, #7961 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7884 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #7997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7885 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #7964, #7994, #8017, #8067 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8006 `K <- (Al<=0.3, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7891, #7892, #7959, #7970, #8005 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #8010 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #7896, #8008, #8012 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7897 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #7899, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7907, #7909, #8032, #8081 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7903 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7914 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=0.8, Type<=1) [RHS<=0.8]` | #8051, #8097 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924, #8047, #8125 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7925 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=1.1) [RHS<=0.8]` | #8048 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #8126 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8085, #8123, #8124 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8102 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #7946, #7953, #8077, #8084 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7979 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.2) [RHS<=0.8]` | #7976, #8016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7978 `K <- (Ba<=0, Ca<=5, Mg<=0.4, Na<=0.8, Si<=1) [RHS<=0.8]` | #7984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7999 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #8013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8076, #8107, #8108, #8140 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8121 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=1) [RHS<=0.8]` | #8021, #8105, #8120, #8144 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8066 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #8113, #8129 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #8139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8244 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #8159, #8279, #8513, #8619, #8630, #8631, #8708 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8160, #8161, #8165, #8234, #8235, #8304, #8383, #8556, #8574 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8162, #8166, #8200, #8236, #8303, #8382 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8555 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8440 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8381 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8167, #8380, #8557 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8168, #8171, #8172, #8173, #8198, #8201, #8202, #8204, #8205, #8206, #8207, #8208, #8218, #8262, #8288, #8300, #8305, #8306, #8334, #8341, #8342, #8343, #8351, #8352, #8390, #8412, #8413, #8414, #8437, #8441, #8443, #8489, #8490, #8504, #8506, #8516, #8519, #8521, #8571, #8575, #8576, #8577, #8611, #8622, #8666, #8693, #8695, #8714, #8717, #8727, #8730, #8731, #8732, #8750, #8759, #8760 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8169 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.2) [RHS<=0.7]` | #8558 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8344, #8346, #8452, #8469, #8476, #8659 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8345 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8177, #8453 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8179, #8347, #8348, #8451, #8468, #8477, #8561, #8660 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370, #8373, #8424 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8439 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #8182, #8263, #8294, #8406, #8479, #8716 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8212, #8290, #8292, #8293, #8460, #8503, #8623, #8668, #8694, #8718, #8734 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8239, #8360, #8667, #8733 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8438 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #8185, #8211, #8225, #8240, #8264, #8296, #8407, #8416, #8431, #8455, #8475, #8495, #8520, #8564, #8612, #8664, #8669, #8696, #8713, #8719, #8735 | condizione ridondante × 15; sbilanciata × 6 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8386, #8593 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8560 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.7]` | #8187, #8189, #8213, #8417, #8418, #8461 | sbilanciata × 6 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8188, #8191, #8197, #8238, #8335, #8356, #8367, #8415, #8467, #8508, #8624, #8661, #8663 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8217, #8257, #8281, #8282, #8597, #8600, #8604 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8584, #8636, #8645 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8196, #8371, #8372, #8398, #8401, #8423, #8425, #8444, #8539, #8572, #8598, #8720, #8767, #8768 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8203, #8224, #8617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8209 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8518, #8563, #8567, #8665 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8265 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8214, #8297, #8494, #8499, #8728 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8215, #8483, #8536, #8606, #8676, #8677, #8691, #8711, #8740 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8216, #8221, #8277, #8285, #8349, #8484, #8533, #8601, #8634, #8662, #8737, #8766 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8270 `K <- (Al<=0.4, Ca<=0, Si<=0.2) [RHS<=0.7]` | #8219, #8581, #8726 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8753 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8222, #8492, #8592 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8298 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #8223, #8350, #8458, #8565, #8751 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228, #8233 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8627 `K <- (Ca<=0, Na<=0.4, Type<=0) [RHS<=0.7]` | #8237, #8280, #8283, #8528, #8579, #8580, #8583, #8761 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8701 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.2) [RHS<=0.7]` | #8241, #8704 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8242 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #8243, #8628, #8629, #8702, #8703, #8707 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8247, #8312, #8313, #8742 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8324, #8422, #8445, #8446, #8450, #8639, #8646, #8709 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8522, #8748 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8256, #8273, #8449, #8524, #8531, #8541, #8552, #8553, #8749 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8744 `K <- (Ca<=0, Na<=0.5, Si<=1.1) [RHS<=0.7]` | #8251, #8317, #8322, #8448, #8510, #8608, #8638, #8721, #8722 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8523, #8526, #8697, #8746 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8315 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8253, #8375, #8485, #8545, #8551, #8554, #8640, #8673, #8710, #8769 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8747 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.7]` | #8258, #8272, #8544, #8607, #8698 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8512 `K <- (Ca<=2, Mg<=1.2, Si<=0) [RHS<=0.7]` | #8259, #8321, #8404, #8428, #8635, #8637, #8642, #8650, #8653, #8712, #8715, #8724, #8745, #8764 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8408, #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8318, #8319 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311, #8689 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8316, #8320, #8323, #8527, #8741 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8286, #8596, #8632, #8651 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8276 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8409, #8411, #8421, #8426, #8427, #8430, #8674, #8675, #8699, #8700 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8338, #8340, #8363, #8514, #8517, #8729 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8310 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #8301, #8385, #8396, #8472, #8655 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8543 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=0.7]` | #8302, #8538, #8550, #8573, #8602 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8309 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.2) [RHS<=0.7]` | #8389, #8393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8684 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8314, #8369, #8374, #8633, #8644, #8765 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8325 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331, #8403, #8436 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8355 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8336, #8362, #8459, #8566, #8618, #8658 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8337 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8364, #8365 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8339 `K <- (Al<=0.1, Ca<=1, ID<=12, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8353 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8456, #8656 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8657 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8464, #8466 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8615 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=12, Na<=0.6) [RHS<=0.7]` | #8366 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8368 `K <- (Al<=0.2, Ba<=1, Ca<=1, Na<=0.8, Si<=1.2) [RHS<=0.7]` | #8547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8376, #8537, #8540, #8595, #8670, #8671, #8672, #8685 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8379, #8591 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8621 `K <- (Al<=1, Ca<=1, ID<=1) [RHS<=0.7]` | #8387, #8758 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8392, #8442 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8429 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #8410 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8419 `K <- (Al<=0, Ba<=0, Mg<=1.2) [RHS<=0.7]` | #8610, #8643, #8683, #8688 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8509 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #8432, #8678 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8434 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8435 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #8488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8447, #8482, #8486, #8525, #8542, #8588, #8590, #8647, #8686 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8462 `K <- (Ba<=0, ID<=7, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8457, #8585 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8463 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8474, #8493 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8481 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #8546 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8500 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #8752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8625 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8507 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=0.2) [RHS<=0.7]` | #8754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8648, #8687, #8725 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8679 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #8586, #8587 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8613 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8614 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=11, Na<=0.6) [RHS<=0.7]` | #8616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8705 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9174 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #8770, #9073, #9104 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9658 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9275, #9318, #9319, #9529 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #8898, #9007, #9692 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8908, #8911, #8912, #8915, #8923, #8937, #8961, #8970, #8981, #9033, #9039, #9043, #9136, #9173, #9287, #9290, #9413, #9491, #9492, #9497, #9498, #9499, #9501, #9502, #9558, #9567, #9571, #9572, #9574, #9597, #9598, #9617, #9623, #9655, #9656, #9663, #9670, #9672 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.6 | #8778 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8785, #8905, #9345, #9512, #9537 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8782, #8811, #8882, #8885, #8887, #8953, #8979, #9035, #9099, #9395, #9507, #9511, #9536, #9659 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9107, #9108, #9416, #9429, #9510, #9665 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9074, #9683 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9673 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8786, #8788, #9065, #9225, #9235, #9245, #9249, #9518 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8787, #8793, #9056, #9364 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8790 `K <- (Al<=0.5, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8789, #8803, #9367 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8792 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8900, #9055, #9057, #9471, #9473 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8795, #8802, #8862, #8901, #9012, #9058, #9086, #9517 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8796 `K <- (Al<=0.7, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9223, #9365, #9366 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8797 `K <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9217, #9219 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8799 `K <- (Al<=0.8, ID<=12, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9062, #9218, #9248, #9369 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9096 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8902, #9063 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164, #9216, #9368 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9122 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #8804, #8955, #9481, #9485, #9525, #9527, #9544 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9118 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #8805, #8927, #8933, #8956, #8973, #9117, #9438, #9482, #9483, #9484, #9524, #9545 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8806, #8972, #8974, #9402, #9409, #9452 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8807 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.2) [RHS<=0.6]` | #8837, #9407, #9589 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8809, #8877, #8881, #9036, #9101, #9168 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8810 `K <- (Al<=0, Ba<=0, Mg<=1.2, Na<=0.5) [RHS<=0.6]` | #8873, #9032, #9100, #9344, #9543, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313, #9594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8813, #8886, #8921, #9273, #9281, #9333, #9650, #9664, #9666 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #8814, #8820, #8824, #8938, #9237, #9390, #9457, #9559 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8835, #9214 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8861, #9053, #9076, #9213, #9519, #9522, #9542, #9581, #9621 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8818 `K <- (Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #9583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8940, #8994, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #9115, #9447, #9585 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9612 `K <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0.2) [RHS<=0.6]` | #8825, #8827, #8860, #9001, #9154, #9155, #9204, #9206, #9356, #9358, #9401 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9163, #9226 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #8828, #8857, #8859, #9009, #9011, #9285, #9371, #9372, #9383, #9398, #9400 | condizione ridondante × 11 |
| RHS=K, soglia 0.6 | #9357 `K <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #8829, #8992, #9153, #9162, #9205 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9002 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #8830, #8831, #8832, #9156, #9157, #9158, #9160, #9212, #9378, #9379, #9380, #9561, #9562, #9582, #9608, #9627, #9628 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9600 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #8833, #8836, #8995, #8998, #9000, #9159, #9209, #9210, #9229, #9296, #9359, #9373, #9384, #9579 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #9580 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #8834, #9202 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9119, #9120, #9410, #9437 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9593 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8840, #9124, #9125, #9310, #9393, #9411, #9442 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9476 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #8841, #8843, #8844, #8848, #8851, #8852, #8855, #8868, #8869, #8941, #8942, #8943, #8993, #9021, #9022, #9077, #9116, #9151, #9190, #9238, #9242, #9294, #9295, #9403, #9461, #9463, #9480, #9541, #9564, #9565, #9575, #9576, #9584, #9603, #9604, #9606, #9611, #9701, #9706 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8842 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #8883, #9023, #9109, #9707 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9577 `K <- (Ca<=1, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8845, #9605 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8849 `K <- (Ca<=1, ID<=4, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #8846, #8889, #8890, #9004, #9084, #9207, #9389, #9454, #9458, #9474, #9687 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8847, #8891, #8939, #9161, #9200, #9208, #9222, #9385, #9455, #9563, #9566, #9578 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9003, #9080 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #9085, #9386 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8854 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #9388 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8856 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #8987, #9091, #9250 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9010 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.2) [RHS<=0.6]` | #8858, #9286, #9399 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8863 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #9029, #9139, #9191, #9192, #9300, #9337, #9427, #9526, #9631 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8976 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #8864, #8865, #8960, #8964, #8980, #9184, #9186, #9267, #9276, #9277, #9280, #9339, #9405, #9417, #9418, #9419, #9420, #9421, #9426, #9443, #9448, #9488, #9489, #9490, #9569, #9573, #9618, #9619, #9671, #9677, #9682 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9435 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8932, #8958, #9556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9392 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #8870, #8989, #9220, #9460, #9464, #9613, #9704 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9689 `K <- (Ba<=0, ID<=5, Na<=1.1, Si<=0.2) [RHS<=0.6]` | #8871, #9232, #9432 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9494 `K <- (Al<=0, Ca<=1, Si<=1.2, Type<=3) [RHS<=0.6]` | #8874, #9493 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8875 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=1.2, Type<=0) [RHS<=0.6]` | #8878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #8880, #9069, #9103 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8925 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #8884, #8920, #8969, #9031, #9037, #9128, #9181, #9187, #9189, #9269, #9297, #9298, #9334, #9341, #9351, #9353, #9354, #9504, #9535, #9657, #9669 | condizione ridondante × 21 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8888, #9228, #9614 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #9690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8894 `K <- (Al<=0.2, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #9251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9020 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #8896, #8990, #9059, #9243, #9257 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8899 `K <- (Al<=1.2, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8909 `K <- (Ca<=0, Mg<=0.4, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #8910, #8936, #9408, #9412, #9587, #9591 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8913 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #9547, #9639 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #8916, #9307, #9316, #9394 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #9548, #9638 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9038, #9131, #9177, #9503, #9538 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9555 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9325, #9643 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #8926, #9194, #9299, #9336, #9340, #9444, #9630 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9546 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8928, #8931, #8957, #9434, #9523 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9017 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.1, Si<=1) [RHS<=0.6]` | #8929, #9302, #9439, #9633 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #8930, #8934, #9016, #9018, #9303, #9304, #9441, #9634, #9635, #9637 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #9113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9114, #9433 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959, #9414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9150, #9176, #9179, #9265, #9534, #9551, #9554 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8963, #8968, #8983, #9072, #9552 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9540 `K <- (Al<=0.3, Ba<=2, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #8965, #9044, #9335, #9645, #9652 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8967 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.6]` | #9311, #9347, #9450 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9172 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #8971, #9140, #9142, #9145, #9146, #9170, #9171, #9528, #9550, #9557 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8977 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #9282, #9406, #9676 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9175, #9415, #9422, #9430 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9134 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9183, #9424 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8996 `K <- (Al<=0, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.6]` | #9293, #9462, #9602, #9610 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9006 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #9089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #9014, #9110, #9508 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9019 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0, Si<=1) [RHS<=0.6]` | #9312, #9314 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9047 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9075 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #9050, #9370, #9381, #9465, #9466, #9467, #9514, #9520, #9625 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9211, #9361, #9382, #9468, #9515, #9626 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9376 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9052, #9097, #9215, #9360, #9362, #9469 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9060, #9061, #9246, #9247, #9686 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066, #9067 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9068, #9640 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9516 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9259 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9093, #9685 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9321 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9105, #9106, #9320, #9322, #9324 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9123, #9309, #9440, #9592 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9133 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #9674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9141, #9143, #9169, #9178, #9530, #9549, #9553 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9330 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9144, #9148, #9149, #9326, #9329, #9531, #9532, #9533, #9644, #9647, #9648, #9651 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=K, soglia 0.6 | #9355 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #9152, #9203, #9374, #9560, #9629 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9196 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #9197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9240 `K <- (Al<=0, Ca<=1, ID<=5, Na<=0.8) [RHS<=0.6]` | #9241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9263 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9252, #9700 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9459, #9693 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9255, #9694 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9404 `K <- (Ba<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #9271 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9284 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9306 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #9301, #9308, #9632, #9636 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9348 `K <- (Ba<=0, Ca<=5, Mg<=0, Na<=0.8, Si<=0.8) [RHS<=0.6]` | #9350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9539 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9423, #9428 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9601 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9649 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9711 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #9781, #9797, #9798, #9870, #9871, #9878, #9914 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9773 `K <- (Al<=0, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.5]` | #9713, #9714, #9715, #9716, #9784, #9785, #9817, #9823, #9824, #9825, #9837, #9884, #9949, #9973, #9974, #9975 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9746, #9815, #9838, #9842, #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9719, #9755, #9834, #9902, #9912 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9721, #9744, #9745, #9754, #9807, #9899, #9900, #9905 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9925, #9928, #9936, #9955 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9724 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #9782, #9786, #9864 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9731 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #9725, #9726, #9740, #9741, #9756, #9761, #9762, #9779, #9789, #9792, #9826, #9863, #9868, #9869, #9880, #9888, #9894, #9896, #9918, #9919, #9922, #9939, #9940 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9732 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #9766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9733 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9751, #9801, #9808, #9811, #9832, #9848, #9849 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9799 `K <- (Ca<=0, ID<=1, Mg<=0) [RHS<=0.5]` | #9735, #9736, #9752, #9802, #9819, #9861, #9877, #9882, #9883, #9890, #9891, #9892, #9893, #9897, #9910, #9911, #9971 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9742, #9886 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9747 `K <- (Al<=0, Ba<=0, ID<=8, Mg<=0.1, Na<=1.1) [RHS<=0.5]` | #9750, #9788, #9839, #9907, #9908 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9950 `K <- (Al<=0, Ca<=1, ID<=5, Na<=1.1) [RHS<=0.5]` | #9749, #9787, #9816, #9906 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #9969 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #9757 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9763 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #9777, #9780, #9879, #9920, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9764 `K <- (Ca<=0, Mg<=0, Na<=1.2, Type<=0) [RHS<=0.5]` | #9765, #9775, #9783 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9768 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #9927, #9953, #9954 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9769 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #9962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9770 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #9803, #9820, #9944, #9963 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9772 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #9930, #9960 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9800 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0) [RHS<=0.5]` | #9889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9840 `K <- (Al<=0.2, Ca<=1, ID<=8, Na<=0.1, Si<=1.2) [RHS<=0.5]` | #9913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9959 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9843, #9858, #9924, #9931, #9935 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #9981, #10079, #10085, #10105, #10106, #10108, #10116, #10122, #10142 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10037 `K <- (Ca<=1, Mg<=0, Na<=0, Si<=0.7) [RHS<=0.4]` | #9982, #10001, #10002, #10038, #10040, #10041, #10043, #10047, #10054, #10072, #10073, #10076, #10110, #10123, #10127, #10130, #10131, #10132, #10133, #10134, #10141, #10144, #10145, #10147, #10148, #10156 | a parità di distanza, si tiene la prima nell'ordine del file × 15; condizione ridondante × 11 |
| RHS=K, soglia 0.4 | #10026 `K <- (Ca<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=0.4]` | #9983, #10019, #10068, #10112, #10119 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #9998 `K <- (Ca<=0, ID<=4, Mg<=0, Na<=0.7) [RHS<=0.4]` | #9986, #9990, #9999, #10013, #10023, #10027, #10028, #10029, #10031, #10032, #10033, #10061, #10062, #10063, #10067, #10136, #10138, #10160, #10176, #10177, #10178 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.4 | #9993 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #10075, #10111 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #10022 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.7, Si<=0.2) [RHS<=0.4]` | #10092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10171 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #10034, #10165 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #10035 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #10066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #10168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10088 `K <- (Al<=0.1, Mg<=0, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.4]` | #10107 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10167 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #10094, #10100, #10151, #10164 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #10102 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.6, Si<=0.7, Type<=0) [RHS<=0.4]` | #10118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10103 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0.4]` | #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10193 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10183, #10211, #10298, #10311 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10187, #10223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10200 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #10189, #10190, #10209, #10226, #10299 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #10192 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10222 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10195 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.3]` | #10214, #10217, #10228, #10230, #10280, #10288 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #10198 `K <- (Al<=0, Ba<=0, ID<=12, Mg<=0, Type<=0) [RHS<=0.3]` | #10218, #10295 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10210, #10300, #10306, #10319 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10227 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #10276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10232 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #10236, #10267 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10233 `K <- (Al<=0, Ba<=0, ID<=4, Si<=0.2) [RHS<=0.3]` | #10277, #10305, #10324 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10251 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10310, #10318 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10338, #10339, #10344, #10346, #10379, #10381, #10383, #10398, #10403, #10405, #10408, #10516, #10517, #10532 | condizione ridondante × 15 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10340, #10384, #10518, #10525, #10537, #10550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10353 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0) [RHS<=0.2]` | #10401, #10409, #10410, #10411, #10414, #10416, #10417, #10418, #10445, #10448, #10450, #10455, #10456, #10457, #10467, #10478, #10480, #10481, #10482, #10483, #10485, #10486, #10487, #10488, #10491, #10496, #10497, #10499, #10504, #10510, #10512, #10528, #10529, #10530, #10531 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.2 | #10505 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #10449, #10451 | condizione ridondante × 2 |
| RHS=Ca, soglia 11 | #10749 `Ca <- (RI<=1.2) [RHS<=11]` | #10750, #10751, #10752 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 10 | #10756 `Ca <- (K<=1.2) [RHS<=10]` | #10754, #10755 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10763 `Ca <- (K<=1.2, Type<=3) [RHS<=9]` | #10770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10787 `Ca <- (Al<=1.2, Na<=0.9) [RHS<=8]` | #10774 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10778 `Ca <- (K<=1.2, Na<=1.2) [RHS<=8]` | #10788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10782 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10785 `Ca <- (Al<=1.2, Ba<=0, Na<=1.2) [RHS<=8]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10795 `Ca <- (Al<=0.8, Na<=1.2, Si<=1.2) [RHS<=7]` | #10851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10796 `Ca <- (Al<=1.2, Mg<=1.2, Na<=1.2) [RHS<=7]` | #10830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10852 `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10800, #10824 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10822 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #10801, #10819, #10820 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10803, #10806, #10842, #10843, #10844 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10804 `Ca <- (Ba<=0, K<=1.2, Si<=0.7) [RHS<=7]` | #10823, #10845 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10835 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #10814, #10817 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10858 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #10818 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10821 `Ca <- (ID<=12, K<=0.3) [RHS<=7]` | #10837 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10826 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #10827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10828 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #10829, #10864 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10863 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10853 `Ca <- (Al<=0.1, ID<=12) [RHS<=7]` | #10856 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10855 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #10861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10867 `Ca <- (Al<=0.8, Na<=1.2, Si<=0.5) [RHS<=6]` | #10956 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #11006 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10894, #10910, #10967 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10873 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10874 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #10875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10884 `Ca <- (Al<=1.2, Ba<=1, Mg<=1.2, Si<=1.2) [RHS<=6]` | #10883, #10935, #10943, #10966, #10979 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #10973 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #10886, #10892, #10936, #10944, #10945, #10947, #10948, #10969, #10974, #10977, #10998 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10888 `Ca <- (Al<=0.8, K<=1.2, Na<=1.2, Si<=0.9) [RHS<=6]` | #10887, #10889, #10890 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10891 `Ca <- (Al<=0.8, K<=1.2, Na<=0.5, Si<=1.2) [RHS<=6]` | #10946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10940 `Ca <- (ID<=12, K<=1.2, Na<=1, Si<=1.2) [RHS<=6]` | #10897, #10923, #10982 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10994 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10900, #10984, #11000 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10901 `Ca <- (Ba<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10906 `Ca <- (Al<=0.2, Si<=1.1, Type<=1) [RHS<=6]` | #10942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10988 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10915 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=6]` | #10953 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10916 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2) [RHS<=6]` | #10934, #10938, #10950, #10964, #10981, #10986 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10920 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #10976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10921 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #11008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10922 `Ca <- (Ba<=0, Na<=0.3, Si<=1.2) [RHS<=6]` | #10975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10965 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10941 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951, #10952, #10954, #10955, #10963, #11007 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10999 `Ca <- (Al<=0.1, Na<=0.4) [RHS<=6]` | #10958 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10968 `Ca <- (Al<=0.2, Ba<=2, K<=0.8, Si<=1.1) [RHS<=6]` | #10991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10970 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #10997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #11001 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11087 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #11011 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11012 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11013 `Ca <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=5]` | #11283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11014, #11016 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11100 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #11027, #11149, #11204 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11028, #11130 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11227 `Ca <- (K<=1.2, Na<=0.8, Si<=0.1) [RHS<=5]` | #11029, #11056, #11133, #11184, #11195, #11228, #11289 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11030 `Ca <- (Al<=0.1, Na<=0.3, Si<=1.2) [RHS<=5]` | #11099 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11032 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11177, #11239 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11175 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #11033, #11034 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11036, #11051, #11052, #11095, #11144, #11152, #11171, #11178, #11202, #11240, #11267, #11285, #11286, #11287 | condizione ridondante × 14 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11156 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11054, #11104 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11042 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #11043, #11079, #11081, #11101, #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154, #11206 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11219, #11220, #11222, #11223, #11263 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11143 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #11046, #11212, #11215, #11264 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11047, #11199, #11200, #11211 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11050 `Ca <- (ID<=12, K<=0.3, Si<=1.2) [RHS<=5]` | #11174 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11145 `Ca <- (K<=1.2, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=5]` | #11053, #11094, #11146, #11147, #11150, #11266 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11057 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11058, #11065, #11134 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11230 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #11059, #11068 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11063 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.2) [RHS<=5]` | #11077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11066 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11067 `Ca <- (Al<=0.7, K<=1.2, Na<=0.9, Si<=0.2) [RHS<=5]` | #11188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11069, #11189, #11224 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11070, #11073, #11074, #11234 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11233 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #11071, #11072, #11075, #11235, #11236 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11080, #11120 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11082 `Ca <- (K<=0.5, Na<=0.2, Si<=0.7, Type<=0) [RHS<=5]` | #11093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11084, #11085, #11122, #11163, #11164, #11169 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11086 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11250 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #11090, #11243 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11092 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11157, #11259, #11260 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11109 `Ca <- (K<=0.4, Na<=0) [RHS<=5]` | #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11132, #11225, #11291 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11112 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Si<=0.6) [RHS<=5]` | #11253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11161, #11268, #11284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11165 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11129 `Ca <- (Al<=0.3, ID<=8, Si<=1.2) [RHS<=5]` | #11272, #11273 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11265 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11137 `Ca <- (ID<=12, K<=0.2, Mg<=1.2) [RHS<=5]` | #11270 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11141 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11179 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.5, Type<=4) [RHS<=5]` | #11151, #11216 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11172 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #11274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11173 `Ca <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.8) [RHS<=5]` | #11262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11190 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11201 `Ca <- (Al<=1.2, Mg<=1.2, Na<=0.5, Type<=4) [RHS<=5]` | #11221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11217 `Ca <- (Al<=1.2, ID<=10, Mg<=1.2) [RHS<=5]` | #11218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11248 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11244, #11247 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11276 `Ca <- (Al<=0.4, ID<=11, Na<=0.6, Si<=1.2) [RHS<=5]` | #11271 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11275 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11482 `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2, Type<=1) [RHS<=4]` | #11293, #11308, #11323, #11332, #11334, #11373, #11385, #11413, #11414, #11433, #11434, #11435, #11443, #11444, #11446, #11447, #11474, #11484, #11514, #11594 | condizione ridondante × 10; sbilanciata × 10 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11298 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #11407, #11523, #11602 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11409, #11518, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 4 | #11301 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #11347, #11489 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11302 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #11410, #11520, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586, #11589 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11338 `Ca <- (Al<=1, Ba<=1, Mg<=1.2, Si<=0.5) [RHS<=4]` | #11309, #11333, #11381, #11451, #11485, #11596 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | #11310, #11324, #11352, #11380, #11383, #11386, #11544, #11595, #11597 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11382, #11401, #11450, #11555, #11588 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11314, #11539, #11542 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11469, #11528, #11530, #11552 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11316 `Ca <- (Mg<=1.2, Si<=1.2, Type<=0) [RHS<=4]` | #11527 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11411 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #11317, #11375, #11445, #11508, #11529, #11553, #11554 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11472 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #11321, #11363 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11326, #11327, #11400 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11328, #11398 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11593 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11329, #11590 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11330 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #11335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11331 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #11591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11337 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #11336, #11379, #11384, #11387 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11522 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #11339, #11408, #11486, #11517 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11342 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Si<=0.5) [RHS<=4]` | #11361, #11432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11345 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #11455 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11499 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.2, Type<=1) [RHS<=4]` | #11346, #11416 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11491 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #11350, #11367, #11454, #11516 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11477 `Ca <- (ID<=12, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11353 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #11424, #11427 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11359 `Ca <- (K<=0.2, Na<=1, Si<=1.1, Type<=0) [RHS<=4]` | #11354, #11362 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11426, #11428, #11429 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11360, #11378, #11422 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11365, #11376, #11464, #11575, #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11415 `Ca <- (Al<=0.1, K<=1.1, Na<=1, Si<=0.4, Type<=2) [RHS<=4]` | #11366, #11423 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11551 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11372, #11388, #11412, #11509, #11573, #11608 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #11437 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #11374, #11438 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11377 `Ca <- (Al<=0.1, K<=0.3, Na<=0.1, Type<=0) [RHS<=4]` | #11488, #11598 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11395 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=1) [RHS<=4]` | #11535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11449 `Ca <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=4]` | #11399, #11402, #11448, #11473, #11493, #11556, #11584 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11404 `Ca <- (Al<=0.8, ID<=12, Si<=0) [RHS<=4]` | #11406, #11580, #11582 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11430 `Ca <- (Al<=0.4, K<=0.3, Na<=1.1, Si<=0.6, Type<=0) [RHS<=4]` | #11419, #11431 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11436 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=4]` | #11532, #11534, #11546, #11563, #11569 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11441 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11560 `Ca <- (Al<=0.4, K<=1, Mg<=1.2, Na<=1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11558, #11564, #11567 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11600 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.4, Type<=3) [RHS<=4]` | #11453, #11601 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11465 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #11578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11510 `Ca <- (Al<=1.2, Mg<=1.2, Si<=1.2, Type<=1) [RHS<=4]` | #11468, #11496, #11512, #11557 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11475 `Ca <- (ID<=12, K<=0.3, Na<=1.1, Si<=1.2) [RHS<=4]` | #11476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11494 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #11479 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11492 `Ca <- (Al<=1.2, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=4]` | #11481 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515, #11599 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11583 `Ca <- (Ba<=1, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11531, #11545, #11585 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11533, #11550, #11565, #11566 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11536 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.2) [RHS<=4]` | #11537, #11540, #11541, #11577 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11561 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11549 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11613, #11616, #11622, #11840, #11909, #12107, #12246, #12256, #12340 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11905, #12199, #12352, #12359, #12382 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #12026, #12042, #12459 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11982 `Ca <- (Al<=0.1, K<=1.1, Mg<=1.2, Na<=1) [RHS<=3]` | #11618, #11675, #11681, #11936, #11937, #11967, #12073, #12433, #12487, #12488 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11619, #11624, #11908, #12097, #12102, #12103, #12253, #12281 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11984 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11620, #11626, #11640, #11914, #11962, #12022, #12096, #12217, #12222, #12248 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12276 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11625, #11989, #12018, #12227 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12161 `Ca <- (Al<=0.1, ID<=12, K<=0.2, Na<=1.2) [RHS<=3]` | #11629, #12180, #12405, #12408, #12411, #12412, #12413 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11669 `Ca <- (ID<=12, K<=1.2, Mg<=1, Si<=1.1) [RHS<=3]` | #11631, #11670, #11671 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11632 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #11784 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11634 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #11780, #12229 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11635, #11845, #12387, #12392, #12393 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11758, #11761, #11916, #11920, #11923, #11942, #11944, #11955, #11956, #12027, #12126, #12129, #12378, #12381, #12383, #12386, #12395, #12400, #12451, #12462, #12463, #12464 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12370, #12390, #12398 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11674 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #11641, #11664, #11762, #11795, #11931, #11934, #11948, #12176, #12374, #12385 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12311 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=1) [RHS<=3]` | #11643, #12159, #12315, #12322 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11644 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.2, Si<=0.5) [RHS<=3]` | #11707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12422 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #11645, #11646, #11648, #11649, #11710, #11711, #11873, #12002, #12007, #12228, #12324, #12469 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #11647, #12312, #12419 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11650, #11712, #12309, #12317, #12318, #12470, #12472 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12316 `Ca <- (ID<=10, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=3]` | #11651 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11653 `Ca <- (ID<=12, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #11804, #12008 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11655 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #11656, #12006 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11954 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #11658 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11663, #11665, #11667, #11728, #11752, #11753, #11996, #11998, #12128 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733, #11883, #12120, #12216, #12280, #12491 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #12498 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12074 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #11676, #11680, #11949, #12080 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11678 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12014 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11679, #11700, #11702 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11682, #12489 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12060, #12061, #12070, #12164, #12187, #12420, #12424 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11881 `Ca <- (K<=0.9, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=3]` | #11686, #11726, #11742, #11888, #11889, #12189, #12203, #12239, #12240, #12482 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11687, #11688, #11689, #11693, #11696, #11705, #12194, #12195, #12339 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #11892 `Ca <- (Al<=1.2, Ba<=2, Mg<=0.1, Na<=1, Type<=1) [RHS<=3]` | #11690, #11692, #11890 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11691, #11775, #11834, #12023, #12100 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12079 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #11694, #12072, #12077, #12082, #12190, #12432 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11695, #11699, #11764, #11768, #11778, #11860, #11861, #12279 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11697, #11833, #11858, #11870, #12017, #12099, #12346 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11698, #11706, #12094, #12192, #12200, #12341, #12343, #12344, #12348 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11704, #11871, #11885, #11943, #11945 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11957 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703, #12131 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11708 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11709 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172, #12270 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173, #12174 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11718 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #11717, #11743, #11744 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11720 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11721 `Ca <- (Al<=0.3, K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #11722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12142 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #11723, #11737 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11725 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11727, #12135 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #11730, #11732, #12125 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731, #12157, #12162, #12163, #12308, #12319, #12320, #12414 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11735 `Ca <- (Al<=0.6, K<=0.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11946 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.3, Si<=0.1) [RHS<=3]` | #11738, #11811, #11935, #11947, #12269, #12403 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11921 `Ca <- (Al<=0.5, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11928, #12137, #12140, #12147 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11745 `Ca <- (Al<=0.2, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11746, #11760, #12178, #12389, #12452, #12465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #11933, #12148 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11748, #11917, #11932, #12149 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #11755 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11756 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12290 `Ca <- (K<=0.9, Mg<=1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11763, #11770, #11771, #11772, #11777, #11835, #11847, #11849, #11850, #11852, #11853, #11854, #11855, #12033, #12091, #12272, #12337, #12338 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11765, #11857, #11940, #12034, #12046, #12076 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12273 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.7, Si<=0.9) [RHS<=3]` | #11766, #11769, #11773, #11810, #11812, #11818, #11822, #11823, #11826, #11827, #11836, #11842, #11851, #11856, #11865, #11872, #11876, #11879, #11880, #11886, #11887, #12021, #12095, #12151, #12153, #12154, #12156, #12266, #12267, #12268, #12284, #12431 | condizione ridondante × 23; sbilanciata × 9 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11767, #11838, #12277, #12292, #12438 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11774 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=3]` | #11832, #12106, #12345, #12349 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #11839, #11868, #12025, #12293 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12127 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11782, #12231 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11783 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12402 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11785, #12481 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11786, #11792, #11793, #12049 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11787 `Ca <- (Al<=1.2, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=3]` | #11789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11797, #11803, #12003, #12004 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #11802 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #11805 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11807 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #12360, #12399 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12365 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #11809, #11901, #12093, #12355, #12363, #12364, #12384, #12439, #12466 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12225 `Ca <- (K<=0.2, Mg<=1.2, Na<=1, Type<=2) [RHS<=3]` | #11813, #11814, #11817, #11848, #11866, #11878, #11895, #11898, #11903, #11907, #11975, #12152, #12219, #12243, #12244, #12251, #12252, #12254, #12255, #12263, #12271, #12295, #12330, #12333, #12372, #12437, #12485, #12486 | condizione ridondante × 23; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11815, #11821, #11841, #11904, #11966, #11972, #11980, #11985, #11987, #12226, #12241, #12242, #12434, #12444, #12445, #12446 | condizione ridondante × 10; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11816, #11897, #11902, #11906, #11978, #11981, #11992, #12245, #12247, #12262, #12336, #12373, #12436, #12440 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #11819, #11844, #11977, #12150, #12197 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11831 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #11820, #11824, #11863, #12201, #12494 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #12283 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=1) [RHS<=3]` | #11825, #11961, #11965, #11990, #12265 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11828, #11829, #11843, #11862, #11864, #11877, #12285, #12484, #12492, #12493, #12495 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830, #11859, #11867, #11869, #12045, #12342 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12105, #12278, #12347 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12394 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.2, Type<=3) [RHS<=3]` | #11846 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12016 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11882, #11941, #12078 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11913, #11971, #11973, #12047, #12202, #12218, #12260, #12435, #12441, #12442, #12443, #12447, #12490 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12249 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11893 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #11894, #11896, #11899, #11910, #11911, #11912, #12327, #12328, #12329, #12331, #12332, #12334, #12335 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #11900, #12083, #12084, #12085, #12087, #12088, #12089, #12090 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #11915, #12250, #12257, #12258, #12259, #12261 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958, #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12175 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11924 `Ca <- (Al<=0.2, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #12453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12221 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=3]` | #11960, #11979 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11963 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11983, #11991 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12054 `Ca <- (ID<=12, K<=0.9, Mg<=1, Na<=1.2) [RHS<=3]` | #11964, #12055, #12057, #12058, #12110, #12235, #12237, #12238 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12206 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=3]` | #11988, #12294, #12354 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #12086, #12092, #12215, #12264, #12448 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11997 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #11999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12001 `Ca <- (Al<=0.2, K<=0.1, Si<=0.4, Type<=0) [RHS<=3]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12009 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #12011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #12031, #12134, #12207, #12307, #12314, #12396, #12477 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12039 `Ca <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12496, #12497 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #12101, #12458, #12460, #12461 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12428 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #12043, #12044, #12155, #12193, #12196, #12198, #12204, #12205, #12430 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #12052, #12056, #12109, #12236 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #12064, #12325, #12409 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12062 `Ca <- (ID<=4, K<=1.2, Si<=0.2) [RHS<=3]` | #12071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12066 `Ca <- (ID<=12, K<=0.5, Si<=0) [RHS<=3]` | #12181, #12188, #12406, #12425, #12426 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #12185, #12418, #12421, #12423 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #12186, #12471 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #12455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12114 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.2, Na<=1.1) [RHS<=3]` | #12112, #12113, #12115 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12116 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #12118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12158 `Ca <- (Al<=0.2, ID<=3, K<=0.3, Na<=0.3) [RHS<=3]` | #12323, #12407, #12410, #12473 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12165 `Ca <- (Al<=0.9, ID<=12, K<=0.1, Na<=0.8) [RHS<=3]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12167 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.2, Na<=1.2, Type<=0) [RHS<=3]` | #12168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12301 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #12179, #12182, #12415, #12468 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12183 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #12416, #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12479 `Ca <- (ID<=12, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #12304, #12480 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12313 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=3]` | #12326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12379 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #12351, #12353, #12380, #12388 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12369 `Ca <- (Al<=0.8, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12508, #12529, #12541, #12542, #12543, #12562, #12599, #12600, #12604, #12606, #12608, #12609, #12628, #12629, #12638, #12646, #12652, #12677, #12783, #12785, #12819, #12822, #12833, #12840, #12841, #12842, #12843, #12846, #12865, #12945, #12948, #13074, #13108, #13109, #13110, #13115, #13203, #13284, #13314, #13315, #13389, #13424, #13433, #13464, #13465, #13466, #13572, #13583, #13604, #13605, #13615, #13618, #13642, #13643, #13648, #13650, #13654, #13659, #13660, #13686, #13690, #13713, #13727, #13743, #13754, #13786, #13801, #13872, #13909, #13910, #13967, #13971, #13972, #13973, #13976, #13978 | condizione ridondante × 74; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #12523, #12549, #12653, #12836, #13362, #13611, #13616, #13644, #13647, #13883, #13960, #13977 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #12504, #12851, #13361, #13947 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13639 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #12820, #13532, #13876, #13961, #14050 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12506, #12510, #12526, #12566, #12640, #12642, #12654, #13546, #13695, #13696, #13697, #13700, #14017 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #13107, #13869, #13871 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13612 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #12511, #12551, #12556, #12644, #12649, #12651, #12804, #12845, #13104, #13263, #13264, #13625, #13657, #13968, #13970, #14018 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12793 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #12515, #12516, #12792, #12795 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12517, #12524, #12527, #13303, #13545 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #13942, #14062, #14063, #14065 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12519, #12807 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12811 `Ca <- (Al<=0.8, ID<=6, Mg<=1.2, Na<=0.2) [RHS<=2]` | #12522, #12812, #12813 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12528 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #12794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #12947, #13335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12532, #12705, #12734, #12735, #12736, #12737, #12753, #12757, #13035, #13036, #13148, #13214, #13332, #13491, #13492, #13493, #13518, #13635, #13756, #13783 | condizione ridondante × 18; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #12533, #12614, #12621, #12917, #12957, #13247, #13317, #13416, #13517, #13898, #14040, #14090 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #12618, #12619, #12964, #13201, #13485, #13529, #13902, #13925, #13938, #14003 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12536 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #12690, #13219, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #12727, #13006, #13212, #13222, #13325, #13397, #13637, #13785, #13792, #13907, #13908 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #12546 `Ca <- (Al<=0.8, Ba<=1, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12818, #12831, #12834, #13285, #13286, #13296, #13888, #13983 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12547 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12832, #13981, #14095 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12548 `Ca <- (Al<=0.8, Ba<=0, ID<=7, Mg<=1.2, Si<=0.3) [RHS<=2]` | #12835, #12838, #13304, #13982 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13354 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #12550, #12552, #12573, #12574, #12575, #12577, #12578, #12631, #12632, #12633, #12837, #12839, #13066, #13100, #13101, #13236, #13254, #13287, #13340, #13341, #13342, #13343, #13344, #13345, #13348, #13349, #13365, #13875, #13877, #13944, #13950, #14054, #14064 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #13689 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #12553, #12555, #12560, #13103, #13260, #13410, #13550, #13745, #14020 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13436 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #12554, #13428, #13437, #13438, #13442, #13448, #13556, #13687, #13744 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12557 `Ca <- (ID<=12, K<=1.1, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #12558, #13694, #13699, #13750 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13701 `Ca <- (Al<=0.7, ID<=11, K<=0.4, Mg<=0.9, Na<=0.5) [RHS<=2]` | #12559, #12564, #12589, #13553, #13703, #13704, #13706, #13708, #13711, #13753 | sbilanciata × 8; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #12561, #12563, #12586, #12823, #12824, #13693, #13746 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13555 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #12565, #12645, #13710 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12567, #12580, #12695, #12710, #12726, #12745, #12746, #13277, #13306, #13379, #13388, #13401, #13582, #13623, #13638, #13737, #14056 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #12603 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #12568, #12569, #12613, #12615, #12623, #12692, #12750, #12763, #12764, #12768, #12868, #12891, #12929, #12931, #12932, #12950, #12951, #12963, #12967, #12968, #12969, #13005, #13079, #13143, #13180, #13181, #13224, #13227, #13230, #13231, #13233, #13242, #13266, #13268, #13371, #13375, #13385, #13422, #13427, #13505, #13506, #13527, #13578, #13579, #13594, #13596, #13661, #13667, #13668, #13669, #13670, #13671, #13672, #13795, #13797, #13805, #13806, #13936, #13940, #13956, #13986, #14014, #14034, #14035, #14041, #14042, #14066, #14088, #14089 | condizione ridondante × 69 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12570, #12571, #12760, #12761, #12829, #13564 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13274 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #12572, #12611, #12713, #12779, #12780, #12784, #12830, #13054, #13064, #13316, #13329, #13574, #13575, #13589, #13590, #13592, #13597, #13599, #13912, #13913, #13990, #13991 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581, #13363, #13887, #14057 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12582 `Ca <- (Ba<=1, ID<=1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13071, #13255, #13364, #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12588 `Ca <- (ID<=12, K<=0.3, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12585, #12587, #13890, #13891 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #12590, #12591, #12592, #12593, #13810 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12617, #12622, #12769, #13250, #13310, #13311, #13524, #13528, #13565, #13573, #13666, #13764, #13905, #13933 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #12598, #12776, #14053 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12612, #12668, #12669, #12867, #12869, #12893, #12894, #12918, #13022, #13139, #13140, #13141, #13463, #13473, #13512, #13591, #13837 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #12680, #12712, #12720, #12887, #12914, #13137, #13164, #13166, #13846, #13852, #14070 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #12625, #12936, #13370, #13423, #13531, #14091 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12630 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #13649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12637 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #12634, #13653 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12635 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #12648, #13652, #13655, #13656 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12636 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13651 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13870 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #12650 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #12714, #12728, #12912, #12913, #13037, #13051, #13052, #13053, #13127 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12656, #12732, #13031, #13038, #13490, #13817, #13853 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13508 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #12657, #12658, #12666, #12674, #12731, #12733, #12739, #12743, #12749, #12900, #12902, #12903, #13034, #13043, #13050, #13055, #13056, #13121, #13123, #13157, #13171, #13172, #13174, #13175, #13488, #13495, #13500, #13501, #13503, #13504, #13856, #13857 | condizione ridondante × 18; sbilanciata × 14 |
| RHS=Ca, soglia 2 | #13989 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #12659, #12660, #12683, #12716, #12717, #12730, #13019, #13020, #13047, #13471, #13486, #13513, #13678, #13823, #13824, #13825, #13826, #13827, #13828, #13833, #14087 | condizione ridondante × 21 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12661, #12662, #12665, #12703, #12708, #12715, #12725, #12738, #12755, #12890, #12910, #12935, #13017, #13018, #13028, #13058, #13059, #13062, #13125, #13126, #13128, #13133, #13159, #13398, #13399, #13402, #13403, #13404, #13462, #13467, #13510, #13514, #13820, #13839, #13842, #13861 | condizione ridondante × 36 |
| RHS=Ca, soglia 2 | #13818 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #12663, #12664, #12667, #12675, #13819 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12670, #12881, #12883, #13136, #13138, #13147, #13477, #13516, #13521, #13530, #13845 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13243 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #12671, #13239, #13848 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12672, #13046 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #12673, #13025, #13041 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12676 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12954, #13077 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12678, #13073, #13075, #13076, #13085, #13088, #13089, #13092, #13093, #13098, #13114, #13116, #13117, #13118, #13149, #13151, #13152, #13154, #13158, #13160, #13161, #13162, #13163, #13177, #13179, #13191, #13192, #13390, #13400, #13763, #13779, #13780, #13782, #13849, #13855, #13862, #13867 | condizione ridondante × 37 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #12899, #13396 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13987 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12685, #12693, #12700, #12989, #13196, #14082 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13630 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #12682, #13063, #13205, #13207, #13220, #13519, #13771, #13831, #13832, #13916 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12684, #12857, #13197, #13204, #13216, #13454, #13829, #13830, #13834, #14011 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #12686, #13099, #13190, #13733, #13778, #13790 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #12856, #13479 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12688 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #12718, #12874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12689 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=1.2, Type<=5) [RHS<=2]` | #13221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12691, #12706, #12751, #12754, #13394, #13858 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13931 `Ca <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12962, #12974, #12998, #13001, #13083, #13193, #13228, #13232, #13985 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13090 `Ca <- (K<=1.1, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12696, #12699, #13153, #13178, #13850 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13033, #13040, #13122, #13173, #13487, #13507 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12977 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.2, Si<=1.2, Type<=0) [RHS<=2]` | #12707, #12978 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13091 `Ca <- (K<=0.4, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12709, #12990, #13097 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12711 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=1.1) [RHS<=2]` | #12942, #13859, #13860 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12877 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12719, #12723, #12921, #12926, #12933, #13169, #13395, #13475 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14039 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #12995, #14047 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12722 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.2, Si<=1.2) [RHS<=2]` | #13393 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13334 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12729, #12756, #13200, #13202, #13322, #13324, #13376, #13484, #13509, #13634, #13636, #13757, #13758, #13760, #13761, #13762, #13772, #13777, #13923, #13924, #13927, #13997, #14002 | condizione ridondante × 20; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #12923, #12940, #12941, #12943, #13057, #13170, #13176, #13187, #13499, #13502 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #12752 `Ca <- (Ba<=1, K<=1, Mg<=0.7, Na<=0.1, Si<=1.1) [RHS<=2]` | #12994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12758 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12771, #12774, #12786 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12781 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #13620, #14071, #14077 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #12788, #12789, #13086, #13094, #13312, #13586, #13587, #13770, #14078, #14079, #14080 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12791 `Ca <- (ID<=12, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #13106, #13347, #13353, #13366, #13538, #13577, #13603 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #13294, #13429, #13440, #13535, #13683, #13738 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12803, #13945 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #13808 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13812 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #12808, #12816, #13809, #13811, #13814 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12814 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=2]` | #13815 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13807, #13813 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13641 `Ca <- (ID<=1, K<=0.3, Si<=1.1, Type<=0) [RHS<=2]` | #12821, #12848, #12849, #12850, #13069, #13256, #13282, #13406, #13533, #13974, #13979, #13980, #14051, #14092, #14093, #14094 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #12825, #12828, #13889 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13300 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=2]` | #12826, #12827, #13298 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12853 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #12854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13007, #13009 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008, #13027, #13844 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12862 `Ca <- (Al<=1.1, K<=0, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12863, #12864, #13010, #13011 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12872 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #12870, #12897, #12915, #12916, #12925, #13012, #13023, #13042, #13129, #13131, #13146, #13186, #13835, #13838, #14067 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12873, #13142, #13144, #13496, #13665, #13679, #14074 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #13024, #13048, #13840, #13866 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12888 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #12878, #12889, #13135, #13457, #13476, #13515 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13481 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #12880, #12884, #12885, #13478, #13847 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #12882, #12937, #13480, #13482 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #12892, #13014, #13015, #13188 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030, #13851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12905 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #12906, #12907, #12908, #12909, #13013, #13124, #13189, #13863 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13588, #13662, #13822 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #12919, #13044, #13061, #13167, #13208, #13378, #13632, #13917, #13919, #13920, #13921, #13922, #13996, #13998, #14009 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045, #14010 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13244 `Ca <- (Al<=0.2, K<=0.4, Mg<=1, Si<=0.2) [RHS<=2]` | #12922, #13522, #14049 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12924 `Ca <- (Al<=0.7, K<=1, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=2]` | #13026, #13182, #13183, #13184, #13185, #13593, #13595, #13598, #13663, #13674, #13675, #13676, #14068, #14072 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12938 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #13120, #13865 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #12939, #13271, #13321, #13993 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14044 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=2]` | #12946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13893 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12953 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12955 `Ca <- (Al<=0.5, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #12959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12956, #12983, #12985 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13934 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=2]` | #12958, #12966, #13029, #13248 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13381 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.1, Si<=0.6) [RHS<=2]` | #12961 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13932 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12971, #12972 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13937 `Ca <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13939 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #12975, #12991, #13906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #12996, #13150, #13821 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12987, #12988, #13078, #13195, #13425, #13426, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13326 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12992, #12993, #13211, #13276, #13331, #13380, #13391, #13900, #14004 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13372 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080, #13794, #13798, #14027 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13049, #13215, #13319, #13631, #13784, #13911, #13914, #13918, #13926, #13995, #14005, #14007, #14008 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13168 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #13060, #13854 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13367 `Ca <- (Al<=0.7, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #13065 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13874 `Ca <- (ID<=2, K<=0.3, Na<=1.2, Si<=0.2) [RHS<=2]` | #13067, #13253, #13959 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13081 `Ca <- (K<=0.5, Mg<=1.2, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #13082, #13084, #13087, #13095, #13119 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13356 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #13102, #13339, #13357, #14059, #14060 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #13105, #13283 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13494 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13132, #13841 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13134 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=4) [RHS<=2]` | #13843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13769 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13155 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13736 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #13199, #13755, #13773, #13774, #13791 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13218, #13628, #13729, #13775, #13789 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13731, #13776, #13788 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13217, #13459, #13461, #14012 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13472, #14013, #14026 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13323, #13759, #13766, #13915, #13994, #13999, #14000 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #13273, #13629, #13633, #13765, #13767, #14006 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13275 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #14001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13278, #13281, #13288, #13289, #13547, #13551, #13558, #13705, #13712, #13751, #13752 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13432 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #13279, #13295, #13534, #13681, #13740 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13280 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=1.2, Si<=1) [RHS<=2]` | #13290, #13698, #13714 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13291, #13355 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13724 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #13293, #13726, #13955 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13299, #13557, #13748, #13749 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13301 `Ca <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.2, Si<=1.2) [RHS<=2]` | #13536, #13684, #13739 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13302, #13885, #13966, #13984 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13439 `Ca <- (ID<=10, K<=1.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305, #13307, #13431, #13548, #13560 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #14031 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13541 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13435 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #13443, #13542 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #13445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13446 `Ca <- (ID<=7, K<=0.4, Mg<=1.2, Na<=1) [RHS<=2]` | #13544, #13559, #13715, #13716 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13892 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #13451 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13453 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13470 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #13483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13497 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=2]` | #13864 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14028 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13498 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13537 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13554, #13685, #13709 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13741 `Ca <- (Ba<=1, ID<=12, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13540, #13543, #13682, #13691, #13692, #13742, #13747 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13549 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=2]` | #13702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13552 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=1) [RHS<=2]` | #13707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13680 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #13600, #13601, #13664, #13673 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #13873, #13975 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13901 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #14032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13949 `Ca <- (Al<=0.2, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=2]` | #13951, #13953, #13954 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14099, #14112, #14125, #14177, #14212, #14253, #14255, #14256, #14375, #14407, #14523, #14563, #14599, #14626, #14631, #14633, #14634, #14675, #15163, #15217, #15330, #15347 | condizione ridondante × 20; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15595 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #14100, #14102, #14103, #14104, #14130, #14132, #14134, #14141, #14158, #14162, #14163, #14180, #14191, #14192, #14193, #14198, #14202, #14203, #14209, #14219, #14221, #14251, #14263, #14264, #14266, #14272, #14281, #14296, #14298, #14302, #14327, #14328, #14329, #14330, #14366, #14367, #14369, #14370, #14371, #14372, #14373, #14378, #14384, #14385, #14386, #14394, #14406, #14448, #14449, #14460, #14461, #14463, #14464, #14465, #14468, #14477, #14478, #14479, #14480, #14482, #14487, #14488, #14497, #14518, #14520, #14527, #14530, #14532, #14538, #14549, #14551, #14553, #14554, #14555, #14556, #14572, #14576, #14578, #14587, #14591, #14595, #14618, #14623, #14636, #14638, #14643, #14647, #14649, #14652, #14654, #14655, #14670, #14671, #14672, #14683, #14686, #14688, #14692, #14695, #14697, #14703, #14704, #14705, #14708, #14709, #14710, #14711, #14712, #14733, #14769, #14877, #14917, #14933, #14955, #14964, #14971, #15014, #15017, #15019, #15022, #15077, #15089, #15095, #15097, #15104, #15111, #15172, #15180, #15181, #15183, #15193, #15219, #15221, #15227, #15228, #15229, #15231, #15232, #15234, #15235, #15236, #15247, #15326, #15332, #15338, #15349, #15351, #15410, #15412, #15429, #15430, #15439, #15452, #15485, #15498, #15499, #15503, #15504, #15545, #15548, #15549, #15550, #15551, #15552, #15554, #15556, #15559, #15563, #15574, #15575, #15600, #15602, #15603, #15604, #15608, #15613, #15614, #15615, #15616, #15650, #15652, #15661, #15666, #15675, #15679, #15682, #15683, #15687, #15690, #15697, #15713, #15715, #15716, #15717, #15727, #15731, #15735, #15738, #15739, #15761, #15763, #15767, #15768, #15769, #15773, #15774, #15786, #15790, #15791, #15792, #15797, #15803, #15805, #15807, #15808, #15810, #15828, #15844 | condizione ridondante × 218 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14105, #14135, #14138, #14146, #14267, #14316, #14319, #14365, #14388, #14399, #14495, #14693, #15202, #15213, #15215, #15240, #15241, #15245, #15248, #15267, #15274, #15277, #15298, #15299, #15300, #15306, #15310, #15771, #15775 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14108, #14111, #14113, #14142, #14151, #14187, #14201, #14232, #14234, #14241, #14252, #14254, #14278, #14308, #14374, #14377, #14379, #14380, #14392, #14398, #14404, #14502, #14508, #14525, #14535, #14550, #14558, #14597, #14600, #14611, #14630, #14632, #14694, #14700, #15175, #15205, #15214, #15225, #15230, #15242, #15243, #15246, #15261, #15263, #15264, #15301, #15435, #15437, #15500, #15515, #15558, #15564, #15565, #15599, #15749, #15758, #15766, #15778, #15785 | condizione ridondante × 51; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14110, #14117, #14119, #14121, #14122, #14144, #14145, #14165, #14167, #14176, #14189, #14205, #14260, #14309, #14310, #14312, #14314, #14503, #14561, #14628, #14635, #14644, #14701, #14702, #15327, #15542, #15606, #15677, #15736 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 11; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14114, #14269, #14397, #14500, #15239, #15520, #15780, #15781 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15312 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #14115, #14116, #14120, #14127, #14129, #14137, #14143, #14168, #14172, #14173, #14188, #14217, #14243, #14245, #14311, #14317, #14318, #14393, #14501, #14562, #14568, #14596, #14614, #14646, #14663, #14664, #14665, #14666, #14673, #14674, #14681, #14696, #15174, #15190, #15191, #15249, #15250, #15279, #15777 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14118, #14128, #14136, #14139, #14218, #14224, #14248, #14250, #14286, #14289, #14313, #14498, #14514, #14521, #14559, #14579, #14586, #14592, #14593, #14616, #14622, #14624, #15173, #15177, #15185, #15186, #15197, #15204, #15226, #15255, #15273, #15674, #15678 | condizione ridondante × 33 |
| RHS=Ca, soglia 1 | #14276 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #14124, #14133, #14140, #14147, #14149, #14150, #14200, #14226, #14228, #14233, #14315, #14391, #14505, #14506, #14534, #14590, #14625, #15187, #15192, #15194, #15196, #15223, #15233, #15254, #15259, #15262, #15269, #15271, #15315, #15343, #15345, #15601 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #14898, #14921, #15377, #15393, #15706, #15815, #15816 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15093, #15371, #15392, #15415, #15619, #15620, #15651, #15814, #15836 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14690 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14166, #14231, #14259, #14560, #14573, #14580, #14609, #14613, #15722, #15732 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14169 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #14170, #14171, #14174, #14175, #14208, #14210, #14211, #14213, #14214, #14216, #14564, #14565, #14566, #14567, #14648, #14657, #14659, #14660, #14661, #14662, #14713, #14714, #14715, #14721, #15329, #15424, #15454, #15507, #15508, #15543, #15555, #15605, #15607, #15610, #15617, #15737 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14247, #14541, #14542, #14544, #14545, #14677, #14682 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #14182, #14222, #14540, #14698, #14699, #14725, #14726, #15176, #15199, #15256, #15757, #15915 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #15505 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14183, #14190, #14204, #14409, #14410, #14411, #14537, #14539, #14669, #14706, #14722, #14723, #14724, #14993, #15030, #15166, #15168, #15171, #15222, #15270, #15321, #15322, #15423, #15518, #15521, #15663, #15754, #15755, #15772, #15782, #15787, #15788, #15848, #15910, #15911, #15912, #15913 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #15341 `Ca <- (ID<=2, K<=0.3, Mg<=0.3, Na<=1.2) [RHS<=1]` | #14184, #14197, #14223, #14238, #14244, #14297, #14517, #14606, #14684, #15182, #15188, #15189, #15212, #15257, #15265, #15342, #15756, #15909 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14185 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14546, #14547, #14685 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14691 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14186, #14240, #14249, #14282, #14284, #14285, #14510, #14513, #14543, #14608, #14610, #14689, #14716, #14717, #14718, #14719, #14720, #15509, #15510, #15511, #15512, #15609, #15611, #15729, #15733, #15740, #15741, #15752, #15753, #15907, #15908, #15914 | condizione ridondante × 27; sbilanciata × 5 |
| RHS=Ca, soglia 1 | #15547 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14194, #14287, #14292, #14300, #14301, #14585, #14627, #14639, #14640, #14641, #15693 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #14199, #14257, #14637, #15560, #15561 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14225 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #14230, #14239, #14242, #14283, #14519, #14552, #14607, #14612, #14620, #15612, #15719, #15720, #15728, #15734 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14235, #14277, #14279, #14280, #14295, #14299, #14499, #14507, #14509, #14511, #14516, #14589, #14602, #15258, #15325, #15748, #15750 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15335 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14229, #15028, #15220, #15426, #15431, #15432, #15433, #15436, #15501, #15506, #15557, #15577, #15664, #15665, #15779 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15266 `Ca <- (Ba<=0, ID<=7, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #14258, #14294, #14515, #14548, #14645, #15179, #15201, #15203, #15206, #15210, #15211, #15224, #15686, #15688, #15691 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14262, #14490, #14888, #14889, #14894, #15463 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15148 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #14265, #14332, #14334, #14343, #14344, #14357, #14358, #14363, #14470, #14481, #14489, #14491, #14766, #14774, #14775, #14777, #14791, #14839, #14852, #14857, #14895, #14919, #14979, #14980, #14985, #15033, #15043, #15047, #15051, #15060, #15061, #15132, #15291, #15359, #15367, #15372, #15382, #15419, #15471, #15472, #15473, #15475, #15530, #15531, #15578, #15625, #15628, #15635, #15653, #15694, #15821, #15868, #15871, #15878 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14273 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14271, #14408, #14533, #14994, #15167, #15309, #15438, #15669, #15853 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14403, #15304, #15314, #15350, #15670, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15572 `Ca <- (K<=0.1, Mg<=1.2, Na<=0, Type<=0) [RHS<=1]` | #14288, #14457, #14462, #14512, #15015, #15016, #15021, #15268, #15272, #15681 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14531 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14290, #14389, #14405, #14583, #14598, #15252, #15295, #15434 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14291 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14570, #15328 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14581 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=1, Na<=0.4, Si<=0.5) [RHS<=1]` | #14293, #14305, #14582, #14615, #14617, #15714, #15718, #15730 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14335 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14338, #14802, #15406 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14412, #14476, #14735, #14743, #14893, #15465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #14349, #14415, #14426, #14436, #14440, #14891, #14897, #14901, #14918, #14935, #14966, #14974, #15462, #15464, #15474, #15476, #15477, #15482, #15491, #15699, #15700, #15701, #15702, #15793, #15794, #15795 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15130 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #14341, #14350, #14359, #14455, #14765, #14773, #14778, #14785, #14797, #14827, #14833, #14837, #14841, #14846, #14861, #14862, #14863, #14865, #14869, #14871, #14872, #15007, #15009, #15010, #15131, #15137, #15161, #15362, #15375, #15533, #15592, #15708, #15709, #15710, #15831, #15832, #15833, #15834, #15837, #15874, #15887, #15888, #15893, #15898, #15901 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=Ca, soglia 1 | #14346 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14356, #15379, #15800 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900, #15050, #15885 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14758 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #14351, #14353, #14763, #14799, #14906, #15038 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14794 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14352, #14443 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14354 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14442, #14760, #14907, #15040 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14772, #15117, #15389, #15541, #15656, #15895 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414, #14939, #14975, #15366, #15384, #15618 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14958 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #14416, #14423, #14431, #14433, #14435, #14915, #14924, #14972 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14417, #14441, #14905, #14925, #14970, #15480 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14835 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #14418, #14912, #14929, #14931, #14942 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14419, #14932, #15479 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14977 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #14422 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14945 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #14424, #14425, #14949, #14968 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14956 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.5) [RHS<=1]` | #14427, #14429, #14960, #14962 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #14438, #14439, #14910, #14989, #15378, #15380, #15481, #15532, #15622, #15705, #15811 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14753, #14788, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15861 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14445, #14446, #14982, #15066, #15390 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14967, #14976, #14988, #14990, #15376, #15385, #15469, #15478, #15486, #15645 | condizione ridondante × 9; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15827 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14450, #14854, #14856, #14859, #14873, #14878, #15124, #15528, #15867 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15538, #15633, #15648, #15649 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #15024, #15069, #15094, #15621 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14575 `Ca <- (Al<=0.6, ID<=10, K<=0.1, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14571, #14574, #15721, #15723, #15724, #15726 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14601 `Ca <- (Al<=0.9, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=1.2) [RHS<=1]` | #14588, #14619, #14621, #15685, #15689, #15692 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15676 `Ca <- (Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=0.3, Si<=0.6) [RHS<=1]` | #14629, #15680, #15684 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793, #15409 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #15865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14739, #14740, #14887, #14890 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14741 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14781, #14867, #14884, #15031, #15065 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14751 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.2, Na<=0.1, Si<=0.4) [RHS<=1]` | #15804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14764, #14770, #14771, #14790, #14798, #14832, #14834, #14840, #14843, #14845, #14914, #15075, #15116, #15118, #15119, #15157, #15381, #15387, #15388, #15402, #15421, #15644, #15655, #15657, #15896 | condizione ridondante × 25; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14754 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14780, #14783, #14913, #14920, #15064, #15067, #15468, #15636 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14755, #14756, #14811, #14928, #14987, #15039 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15891 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #14757, #14761, #14815, #14844, #14904, #14908, #14927, #15894, #15900, #15905 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14830 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14768, #14973 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15063, #15386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #14946, #15404 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14902, #14903, #14947, #15484 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14801 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14806, #15405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14809 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14813, #15408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #14842, #15399, #15640 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14817 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14818 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.4, Si<=0.5) [RHS<=1]` | #14940 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14824 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #14909, #14923, #14934, #14936, #14944, #14951, #14957, #14961, #14978 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15414 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #14826, #15115, #15418, #15654 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15585 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #14850, #15041, #15042, #15044, #15045, #15046, #15048, #15049, #15073, #15133, #15534, #15535, #15536, #15540, #15587, #15623, #15624, #15626, #15627, #15629, #15869, #15870, #15877, #15879, #15880, #15883, #15884, #15889, #15890 | sbilanciata × 15; condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14851, #14866, #14868, #14874, #14885, #15397, #15639 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15825 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14855 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14860 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15798 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #14896, #15703, #15799 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15570 `Ca <- (K<=0, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=1]` | #14926 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14950, #14954 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14952 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14969 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #15070, #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15483 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14986, #15489, #15490 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #14992, #15170, #15244, #15422, #15742, #15747, #15751, #15849 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15027, #15122, #15571, #15579, #15581, #15881, #15882, #15902, #15904, #15906 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14997 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #14996, #15005, #15102, #15106, #15110, #15120 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15000 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #15583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15001 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15035, #15121 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15128 `Ca <- (K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15003, #15037, #15873, #15903 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15057, #15059, #15086, #15087, #15875, #15886 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15013, #15023, #15088, #15109, #15112, #15899 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15026, #15101, #15103, #15105 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15036 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15052, #15056 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15068 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15054, #15091 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15078 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15055, #15113, #15647 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15058 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15079, #15082, #15634, #15646 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15081 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15076, #15641 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15080 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15361 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #15134, #15365, #15586 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15200, #15207, #15218, #15725 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #15253, #15428, #15562, #15576 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15288 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #15293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15395, #15824 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15529 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15537, #15631 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15826 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #15839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15872 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15858, #15897 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #15996 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #15920, #15921, #15923, #15969, #15976, #15984, #15990, #15991, #15992, #15993, #15995, #15997, #16000, #16001, #16008, #16012, #16013, #16015, #16023, #16034, #16035, #16036, #16039, #16041, #16042, #16043, #16044, #16048, #16049, #16051, #16052, #16058, #16061, #16063, #16064, #16073, #16076, #16077, #16078, #16079, #16080, #16081, #16082, #16083, #16084, #16085, #16094, #16095, #16100, #16103, #16105, #16110, #16111, #16113, #16115, #16116, #16117, #16118, #16119, #16120, #16124, #16125, #16126, #16138, #16141, #16142, #16156, #16161, #16164, #16169, #16174, #16175, #16193, #16194, #16216, #16217, #16218, #16224, #16226, #16229, #16231, #16238, #16247, #16248, #16249, #16250, #16251, #16280, #16281, #16282, #16283, #16284, #16285, #16286, #16287, #16289, #16329, #16333, #16334, #16336, #16337, #16339, #16343, #16344, #16345, #16348, #16351, #16356, #16357, #16361, #16362, #16363, #16365, #16366, #16369, #16372, #16373, #16376, #16377, #16378, #16379, #16380, #16381, #16384, #16385, #16390, #16391, #16392, #16393, #16394, #16411, #16428, #16430, #16443, #16448, #16453, #16465, #16467, #16492, #16493 | condizione ridondante × 124; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #15924, #15926, #15931, #15952, #15956, #15960, #15967, #15978, #15985, #15986, #16002, #16029, #16030, #16090, #16098, #16149, #16150, #16155, #16168, #16170, #16171, #16188, #16189, #16190, #16191, #16207, #16209, #16223, #16225, #16233, #16237, #16259, #16271, #16279, #16300, #16314, #16323, #16338, #16359, #16360, #16364, #16368, #16383, #16387, #16388, #16395, #16414, #16432, #16441, #16458, #16466, #16468, #16480, #16494 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16133 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #15957, #15979, #16148, #16228, #16330, #16426 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #16483 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #15980, #16239, #16486 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16050 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16062, #16121, #16152, #16192 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16060 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #16162, #16163, #16350, #16352, #16355, #16406, #16429 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16227 `Ca <- (Al<=0.1, ID<=2, K<=0.4, Mg<=0.1, Si<=1) [RHS<=0]` | #16153, #16154, #16160, #16232, #16331, #16332, #16349, #16412 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 3 | #16498 `Ba <- (Ca<=12) [RHS<=3]` | #16496, #16499, #16500, #16501, #16502, #16504 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16508 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #16528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16568, #16604, #16773 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16593, #16636, #16644, #16645, #16684, #16719, #16756, #16764, #16769, #16791, #16792, #16810 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16851 `Ba <- (Al<=0.1, K<=1.2, Mg<=1.2, Type<=1) [RHS<=2]` | #16519, #16659, #16790 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16798 `Ba <- (Al<=0.1, K<=0.7, Na<=1.2) [RHS<=2]` | #16520, #16521, #16523, #16662 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16573 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #16522, #16571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16525 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16679 `Ba <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #16529, #16638 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16602, #16603, #16666, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16826 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #16533, #16774, #16793, #16829 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16538 `Ba <- (Ca<=2, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #16535, #16541, #16627, #16642, #16646, #16647, #16749, #16754, #16782, #16808, #16811 | sbilanciata × 8; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16635, #16637, #16752, #16753, #16784, #16786, #16787 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #16542 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #16537, #16630, #16639, #16665 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16539 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #16671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16598, #16609 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16543 `Ba <- (Ca<=1, K<=0.7, Na<=1.2, Si<=0.5) [RHS<=2]` | #16544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16547 `Ba <- (Al<=0, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16599, #16657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16548 `Ba <- (Al<=0.5, K<=1.2, Na<=1, Si<=0.5, Type<=3) [RHS<=2]` | #16723 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16549 `Ba <- (Al<=0.5, K<=1, Na<=1, Si<=1.2, Type<=3) [RHS<=2]` | #16557, #16561, #16721, #16724 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16710 `Ba <- (K<=1.2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | #16550 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16554, #16563, #16655 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16707 `Ba <- (K<=1.2, Na<=1, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16566, #16664, #16709 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16689 `Ba <- (Al<=0.2, K<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #16555, #16654, #16658, #16685 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16562 `Ba <- (Al<=0.4, K<=1, Na<=1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16559 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16564, #16570, #16660, #16661, #16698, #16702 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16701 `Ba <- (Al<=0.4, K<=1.2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16567 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16795, #16796, #16802 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16575 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #16740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16607 `Ba <- (Al<=1, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=2]` | #16576, #16622, #16623, #16725, #16726 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16577 `Ba <- (Ca<=3, K<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #16633 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16818 `Ba <- (K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16600, #16605, #16672, #16728 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16716 `Ba <- (Ca<=4, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16580, #16675 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16825 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=2]` | #16581, #16589, #16621, #16805, #16831 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16582, #16608, #16755, #16777, #16781, #16788, #16852 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16583 `Ba <- (Al<=0.4, K<=1.2, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16588, #16610, #16628, #16629 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16587, #16611, #16626, #16634 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16594, #16601, #16606, #16731, #16819 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16595 `Ba <- (Ca<=2, ID<=12, Si<=0.7) [RHS<=2]` | #16597, #16821 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16612 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #16807 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16616, #16618, #16715 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16713 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16617 `Ba <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #16839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16776 `Ba <- (Al<=0.4, Ca<=3, Si<=0.1, Type<=4) [RHS<=2]` | #16624, #16772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16625, #16653 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16763 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.2) [RHS<=2]` | #16632, #16762, #16778 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16643 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16656, #16730 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16741 `Ba <- (Al<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16663 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16669 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16676 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #16677, #16683, #16761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16746 `Ba <- (Al<=0.1, Ca<=1, Mg<=1.2) [RHS<=2]` | #16678, #16720, #16767, #16809, #16830 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16680 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16681 `Ba <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=2]` | #16837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16686 `Ba <- (Al<=0.3, K<=1.2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16691, #16692 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16696 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #16693, #16695, #16722 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16801 `Ba <- (Al<=0.1, K<=1.1, Na<=0.6) [RHS<=2]` | #16694 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16705 `Ba <- (K<=0.7, Na<=1.2, Si<=1.2, Type<=4) [RHS<=2]` | #16712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16714, #16733 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16717 `Ba <- (Ca<=3, Mg<=1.2, Na<=0.2) [RHS<=2]` | #16738, #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748, #16836 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16783 `Ba <- (Ca<=3, ID<=12, K<=0.1) [RHS<=2]` | #16745, #16758 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16840 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #16750, #16751, #16785 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16770 `Ba <- (Al<=0.2, Ca<=2, K<=0.1) [RHS<=2]` | #16757, #16794 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16817 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16860, #16939, #17045, #17328, #17464 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #16951, #17053, #17065, #17235, #17305, #17543 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17247 `Ba <- (Al<=0.4, ID<=11, Na<=0.5, Si<=0.9) [RHS<=1]` | #16864, #16929, #16960, #17058, #17546 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #16934, #16963, #16968, #17060, #17073, #17250, #17252, #17395 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17242 `Ba <- (Al<=0.4, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #16866, #16935, #16981, #17071, #17239 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16869 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17514 `Ba <- (Ca<=1, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16868, #16988, #17480 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17156 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #16872, #17332, #17423, #17569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17203 `Ba <- (Al<=0, ID<=12) [RHS<=1]` | #16877, #16894, #17322, #17494 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17072 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.2) [RHS<=1]` | #16880, #16956, #16967, #17059, #17230, #17241, #17285, #17455 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17245 `Ba <- (Al<=0.4, ID<=11, Na<=0.4, Si<=1.2) [RHS<=1]` | #16881, #16882, #16959, #17284, #17396 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16883, #16899, #16940, #16974, #17265, #17330, #17412, #17416, #17417 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16885, #16886, #16907, #16927, #16972, #17024, #17025, #17027, #17029, #17030, #17032, #17033, #17034, #17035, #17036, #17037, #17038, #17039, #17040, #17041, #17042, #17043, #17116, #17117, #17118, #17119, #17120, #17121, #17122, #17123, #17125, #17126, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17159, #17160, #17161, #17162, #17163, #17164, #17165, #17166, #17167, #17168, #17169, #17170, #17171, #17172, #17173, #17174, #17176, #17178, #17179, #17180, #17181, #17182, #17194, #17195, #17196, #17198, #17199, #17200, #17201, #17266, #17267, #17268, #17300, #17301, #17302, #17324, #17325, #17327, #17345, #17358, #17359, #17360, #17361, #17362, #17363, #17364, #17365, #17366, #17367, #17368, #17369, #17370, #17371, #17372, #17373, #17375, #17377, #17378, #17379, #17380, #17420, #17421, #17444, #17445, #17449, #17450, #17451, #17457, #17458, #17459, #17465, #17466, #17467, #17470, #17472, #17474, #17520, #17560, #17561, #17562, #17563 | condizione ridondante × 112; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ba, soglia 1 | #17531 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #16888, #17151, #17263, #17273 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17108 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083, #17329, #17347, #17419, #17493 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17453 `Ba <- (K<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16898, #16912, #16948, #17014, #17046, #17212, #17499, #17500, #17502, #17506, #17507 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #16901, #17193, #17485 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16976, #16982, #17189, #17191, #17192, #17388 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17471 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #16903, #16920, #17271, #17552 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17110 `Ba <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1]` | #16905, #17205 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16944, #17004, #17317 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #16908, #16910, #17017, #17019 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #16909, #16914, #17112, #17113, #17209, #17357, #17490 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #17082, #17085, #17090, #17218, #17331, #17580, #17583, #17591 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #17213 `Ba <- (Al<=1.2, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #16915, #16973, #17145, #17589 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17020, #17044, #17557 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16922 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #16921, #17003, #17008, #17197, #17269, #17481, #17553, #17554 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #16924, #17007, #17022, #17104, #17135, #17136, #17140, #17185, #17270, #17381, #17469 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17001, #17002, #17009, #17312 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #16930, #17236, #17255, #17538 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17539 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #17540 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16978, #16979, #16980, #16984, #16985, #16986, #16998, #17054, #17063, #17070, #17150, #17152, #17187, #17211, #17221, #17257, #17306, #17351, #17524, #17532 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17581 `Ba <- (Al<=0.8, K<=1.2, Mg<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #16975, #17079, #17080, #17084, #17087, #17098, #17100, #17101, #17102, #17114, #17582, #17584, #17586, #17587, #17588 | sbilanciata × 9; condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17315 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16941, #16943, #17314, #17320 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17308, #17311 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16950 `Ba <- (Al<=0.8, ID<=2, Mg<=1, Na<=0.6) [RHS<=1]` | #17231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16952 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #17237, #17286, #17391, #17544, #17547, #17548 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16953 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #17233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17069 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.2) [RHS<=1]` | #16954, #17052, #17229, #17234, #17303, #17454, #17487, #17545 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17251 `Ba <- (Al<=0.8, ID<=7, Na<=0.4, Si<=1.2) [RHS<=1]` | #16955, #16964, #16966, #17550 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16957 `Ba <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17186, #17390, #17393 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17243, #17337 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16962, #17246, #17339 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17298 `Ba <- (ID<=10, K<=1.2, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16965, #17484 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16969 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #17348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16987, #16994, #17275, #17389, #17536, #17537 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17578 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #16990, #17228, #17425 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17254 `Ba <- (Al<=0.7, Ca<=1, ID<=12, Si<=0.4) [RHS<=1]` | #16991, #16997, #17067 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993, #17542 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16995, #16996, #17262, #17479 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #16999, #17149, #17219, #17527, #17528, #17533, #17551 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17006, #17011, #17398 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17555, #17567 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17462 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #17018, #17021, #17183, #17184 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17023 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1]` | #17309, #17441 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17050 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #17055, #17062, #17264, #17513, #17522 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17248 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.5) [RHS<=1]` | #17061 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17068 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.2) [RHS<=1]` | #17224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17585 `Ba <- (Al<=1, K<=1.2, Mg<=0, Si<=1.2, Type<=0) [RHS<=1]` | #17099 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115, #17568 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17147, #17206, #17214, #17294, #17319, #17440, #17508, #17564 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17534 `Ba <- (Al<=0.8, Ca<=4, ID<=10, K<=0) [RHS<=1]` | #17148 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #17188, #17274, #17340, #17384, #17392, #17394 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17207, #17353, #17442, #17460, #17496, #17517 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17289 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #17215, #17318 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17272 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17225 `Ba <- (Al<=0.4, Ca<=3, ID<=4, Na<=0.6) [RHS<=1]` | #17226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #17249, #17525 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17253 `Ba <- (Al<=0.7, Ca<=3, ID<=2, Si<=1.2) [RHS<=1]` | #17511, #17521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #17256, #17535, #17541 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17281 `Ba <- (Ca<=2, ID<=12, K<=0.7, Na<=0.1) [RHS<=1]` | #17341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17429 `Ba <- (ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #17282, #17342, #17530 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17410 `Ba <- (ID<=8, K<=0.1, Mg<=1.2) [RHS<=1]` | #17475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17488 `Ba <- (ID<=9, K<=1.2, Na<=0.8, Si<=0.9) [RHS<=1]` | #17489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17645, #17659, #17661, #17663, #17673, #17675, #17677, #17698, #17700, #17701, #17740, #17789, #17794, #17802, #17813, #17815, #17845, #17848, #17879, #17880, #17888 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17594 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #17598, #17667, #17672, #17689, #17692, #17695, #17732, #17734, #17787, #17869, #17870 | condizione ridondante × 11 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17596, #17597, #17612, #17690, #17693, #17696, #17750, #17788, #17805, #17810, #17866, #17868, #17873, #17883 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 0 | #17863 `Ba <- (Al<=0.3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0]` | #17599, #17670, #17731, #17735, #17856 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17610, #17634, #17635, #17664, #17843, #17890 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #17746 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.8) [RHS<=0]` | #17611, #17650, #17704, #17744, #17747, #17759 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17755, #17775, #17776 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17714, #17757, #17774 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17809 `Ba <- (Al<=0.1, ID<=10, K<=0, Si<=0.5) [RHS<=0]` | #17631, #17639, #17658, #17669, #17682, #17683, #17685, #17706 | condizione ridondante × 8 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17665 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17694, #17730, #17786 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17666, #17668, #17733, #17855 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17832 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #17705, #17709, #17728, #17822, #17823, #17836 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17711 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #17718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17713 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #17756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17871 `Ba <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17795, #17881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17894 `Fe <- (Ca<=12) [RHS<=1]` | #17892, #17893, #17895, #17896, #17897, #17898, #17900 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #17902 `Fe <- (Al<=0.2, ID<=12, Na<=1.2) [RHS<=0]` | #17982, #18015, #18016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #17952, #18017 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17906 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #18168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17907, #17913 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17908 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #18037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17914 `Fe <- (Al<=0.3, Na<=1.2, Si<=0.4) [RHS<=0]` | #17910, #17927 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17911 `Fe <- (Al<=0.5, Na<=0.8, Si<=0.2) [RHS<=0]` | #17928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18153 `Fe <- (Ca<=4, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #17999 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18152 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #17996 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17967, #17980, #18004, #18036 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17919 `Fe <- (Mg<=1.2, Si<=0.1, Type<=2) [RHS<=0]` | #17942, #17947, #18131 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #18132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18021 `Fe <- (Al<=0.2, K<=0.6, Si<=1.2, Type<=2) [RHS<=0]` | #17921, #18005, #18020 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #17951, #17958, #17969, #17971, #18047, #18057, #18093, #18095, #18103, #18127 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17925 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #18019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931, #18085 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18155 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #17932, #17933, #17937, #17955, #17963, #17965, #17977, #17985, #18006, #18105, #18111, #18116 | condizione ridondante × 12 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17986 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17945 `Fe <- (Al<=0.3, Mg<=1.2, Si<=0.4) [RHS<=0]` | #17940, #18043 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17941 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #17946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17943, #18041, #18054, #18104 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17944, #17962, #17976, #17987, #18107, #18130, #18133, #18134, #18136, #18147, #18148, #18149 | condizione ridondante × 12 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948, #18059 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #17949, #17968, #18077 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17956, #17957, #17970, #18045, #18122, #18123, #18126, #18128, #18173 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17972, #18046 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18024 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #17960, #18025, #18144 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18073 `Fe <- (Al<=0.3, ID<=12, Si<=0.4) [RHS<=0]` | #17961, #18023, #18142 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18075, #18083 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17978 `Fe <- (Al<=0.5, Na<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #18022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17979 `Fe <- (Al<=0.7, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #18117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17988, #18069, #18138 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18108 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.2) [RHS<=0]` | #17989, #18013, #18097, #18106 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081, #18084, #18172 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #17993, #18014, #18112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18096 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18080 `Fe <- (ID<=1, Mg<=1.2) [RHS<=0]` | #18011, #18055 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18070 `Fe <- (Al<=0.3, ID<=7, Si<=1.2) [RHS<=0]` | #18026, #18145 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18163 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #18027, #18118, #18120 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18165 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #18028, #18091, #18119, #18121 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18101 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18038 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #18151 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18042, #18044, #18052, #18067, #18129, #18135, #18157 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18051, #18124, #18143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18139, #18141 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18090 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #18140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18166 `Fe <- (ID<=9, Na<=0.3, Si<=1.2) [RHS<=0]` | #18169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18179 `Type <- (Ca<=12) [RHS<=6]` | #18177, #18181, #18182, #18183, #18184 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18195, #18197, #18200 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194, #18201 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #18202 `Type <- (Al<=0.4, Mg<=0.1, Na<=0) [RHS<=4]` | #18203, #18205, #18219 | condizione ridondante × 3 |
| RHS=Type, soglia 2 | #18284 `Type <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.2) [RHS<=2]` | #18232, #18233 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18306, #18350, #18419 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18346 `Type <- (Ba<=1, ID<=3, Na<=0.8) [RHS<=1]` | #18308, #18314, #18332, #18335, #18434, #18454 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18309 `Type <- (Al<=1, ID<=3, Na<=1.2) [RHS<=1]` | #18409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18310 `Type <- (Al<=1.2, ID<=7, Na<=0.5) [RHS<=1]` | #18329, #18344, #18361, #18431, #18443, #18455 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18311 `Type <- (Al<=1.2, ID<=8, Na<=0.3) [RHS<=1]` | #18330, #18336, #18345, #18432, #18446 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18313, #18328, #18340, #18343, #18404, #18425, #18430 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18347, #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18417, #18440 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18324 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18384 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #18327, #18352, #18357 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18339, #18371 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18375, #18378 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18341 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #18364, #18385, #18406, #18420 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18359 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18360, #18414, #18429, #18437, #18445 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18389 `Type <- (Al<=0.4, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #18400 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18399 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #18401, #18402 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18410 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #18426, #18439, #18449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18411 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #18412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18442 `Type <- (Al<=0.2, ID<=9, Na<=0.7, Si<=0.8) [RHS<=1]` | #18444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18610, #18629, #18638, #18738 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #18461 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #18611, #18630 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18466, #18613, #18639, #18714, #18717, #18740, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #18464 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #18490, #18504, #18631, #18715, #18718 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18599 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18486 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=0]` | #18596, #18600 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18626 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #18496, #18579, #18648, #18704, #18723 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18497, #18499, #18580, #18581, #18647, #18710, #18726, #18727, #18728, #18731 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18724 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #18554, #18556 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18593 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18633 `Type <- (ID<=2, K<=1.2, Na<=0.2) [RHS<=0]` | #18739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18634 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #18656, #18694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18716 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #18736 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 17891 | `Fe <- (Mg<=1.2) [RHS<=1]` | 729 |
| 17900 | `Fe <- (Type<=12) [RHS<=1]` | 1428 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 51.47%; il minimo è 51.47%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 9552 regole riduce il termine quadratico di circa **3.9 volte** ((18747/9552)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6625 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_5/soglia_12/rfd_potate_glass_43_5_soglia_12.csv`
