# Potatura semantica delle RFD — glass_43_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_43_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 8796 |
| RFD rimosse | 9951 |
| Riduzione | 53.1% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 8796 |
| Cluster con più di una RFD | 2181 |
| Cluster da una sola RFD | 6615 |
| RFD con donor set vuoto (non fuse) | 5607 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.54x |

## Lettura del risultato

La riduzione è 53.1% (9951 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2181 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 6 regole; rappresentante scelta: #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16556 | `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.6, Type<=4) [RHS<=2]` | 5 | 258 | 0.4873 | 0.1183 | sbilanciata (somma distanze 0.4873 contro 0.2681) |
| 16622 | `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | 5 | 281 | 0.2681 | 0.0000 | **rappresentante** |
| 16725 | `Ba <- (Al<=0.4, Ca<=2, K<=0.8, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | 6 | 279 | 0.2681 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #16725 ha 6 attributi LHS contro 5 di #16622, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 19 regole; rappresentante scelta: #17324 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17324 | `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | 3 | 5 | 0.6000 | 0.0000 | **rappresentante** |
| 17327 | `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | 3 | 4 | 3.2000 | 0.2000 | sbilanciata (somma distanze 3.2000 contro 0.6000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #17324 ha la somma di distanze minima (0.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17327 (3.2000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #222 `Na <- (Al<=0, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1.2]` | #21, #105, #250 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #104 `Na <- (Al<=0.8, ID<=12, K<=0, Mg<=0, Si<=0.6) [RHS<=1.2]` | #26, #27, #78, #82 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #58 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #28, #62, #114, #118 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #49 `Na <- (ID<=1, K<=0.4, Mg<=0, Si<=1) [RHS<=1.2]` | #29, #51, #52, #127, #170, #175, #177, #201, #202, #207, #212, #217 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #206, #260, #281 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #42, #46, #129, #234, #277 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130, #235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #94, #110, #121, #135, #236 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #37, #38, #55, #116, #117, #134, #245, #246 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #41, #47, #56, #113, #122, #244, #278 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #97 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #48, #219 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #61, #126, #209, #214 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #261, #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66, #208 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #150 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #69, #70, #158, #161, #178, #189 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #106 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #79, #80 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #221 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #276, #290 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #101 `Na <- (Ca<=4, K<=0, Si<=0, Type<=1) [RHS<=1.2]` | #149, #151, #160, #181, #188, #198, #291 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #141, #282 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #168, #169, #269, #270, #284, #285, #288, #289 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #155, #287 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #200, #210, #259, #280 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196, #275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #273 `Na <- (Al<=0, K<=0.1, Si<=0.4, Type<=1) [RHS<=1.2]` | #193, #286 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #218 `Na <- (Al<=0.2, ID<=12, Mg<=0, Si<=0.4) [RHS<=1.2]` | #203 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #294 `Na <- (ID<=12, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #297, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #299, #344, #354, #355, #356, #373, #381, #399 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #302 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #337, #394, #397 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.1 | #304 `Na <- (Al<=0, Ca<=2, K<=0.5, Si<=0.1) [RHS<=1.1]` | #311, #314, #315, #318, #322, #336, #386, #396 | a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Na, soglia 1.1 | #305 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #343, #376, #377, #379 | sbilanciata × 4 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #349, #375 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #326 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #327 `Na <- (Al<=0.3, Mg<=1.2, Si<=0, Type<=0) [RHS<=1.1]` | #329, #366, #398 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #388 `Na <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=1.1]` | #331, #361, #372, #400 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #368, #371, #403, #404, #405 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #412, #415, #416, #420, #431, #437, #444, #446, #450, #451, #454 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #430, #435, #447 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1 | #422 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #426 `Na <- (K<=0, Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #423, #429 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #427 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #424 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #438 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #464 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #466, #470, #489, #490 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #494, #496, #497 | sbilanciata × 4 |
| RHS=Na, soglia 0.9 | #500 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #478, #484, #495, #498 | condizione ridondante × 4 |
| RHS=Na, soglia 0.9 | #501 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #485 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #515 `Na <- (Al<=0.3, K<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #520 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=0.8]` | #522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #551 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #524, #534, #549 | condizione ridondante × 3 |
| RHS=Na, soglia 0.8 | #528 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #558, #562 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #529 `Na <- (Al<=0.4, Ba<=0, K<=0, Si<=0, Type<=0) [RHS<=0.8]` | #561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #569 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #593 `Na <- (Al<=0.4, K<=0, Mg<=0.1, Si<=0, Type<=0) [RHS<=0.7]` | #574 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #602 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.6]` | #603, #605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.5 | #649 `Na <- (Al<=0.1, ID<=11, K<=1.2, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #706, #713, #726, #728, #730, #731, #746, #791, #802 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #716 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #707, #708, #709, #748, #753, #754, #760, #781, #786, #804, #809 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.2 | #801 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #712, #714, #789, #790, #794, #807 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.2 | #800 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #715, #742, #795 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #725 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #733, #735, #739, #747, #779, #780 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.2 | #732 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #749, #787 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #766, #768, #778 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #797 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1.2]` | #755, #756, #757, #758 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #773 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=2) [RHS<=1.2]` | #774, #783 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #850 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1, Type<=4) [RHS<=1.1]` | #810, #815, #874 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #824 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #811, #813, #814, #834, #836, #849, #872, #895 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.1 | #851 `Mg <- (Al<=0.2, Ca<=0, Na<=0.3, Si<=0.9, Type<=4) [RHS<=1.1]` | #812, #854 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #822 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #842, #848, #855, #866, #890, #904 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #828 `Mg <- (Al<=0.3, Ca<=0, ID<=4, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #835, #839, #870, #873, #896 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #832 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #830, #891 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867, #918 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #876, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #846 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #894 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #905 `Mg <- (Ca<=0, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1.1]` | #853, #856, #865 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #916 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #859, #860, #906 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #869 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #879, #881, #883 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1009 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #921 `Mg <- (Al<=0.1, ID<=2, Na<=0.7) [RHS<=1]` | #999 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #986 `Mg <- (Al<=0.8, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=1]` | #922, #923, #1072 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #930 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #958, #967, #1017, #1056, #1069, #1078, #1087, #1116 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #936 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #938, #981, #1010, #1011, #1026, #1027, #1028, #1045, #1046, #1048, #1051, #1060 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #937 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #1018, #1024, #1054, #1055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #943 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.2) [RHS<=1]` | #1063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #949 `Mg <- (Al<=0.2, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #977, #989, #990, #1003, #1006, #1007, #1043, #1059, #1062, #1103 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #954 `Mg <- (Al<=0.8, Ca<=0, ID<=12, Na<=0.6, Si<=0.6) [RHS<=1]` | #955, #956, #1016, #1021, #1041, #1068, #1070, #1080, #1108, #1120 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #991 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1064 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #1008 `Mg <- (Ca<=0, K<=0.4, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #1057 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1015 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1079 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=1]` | #1025 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1067 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #1111 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1381 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1126, #1169, #1413 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1420 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1128 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1249 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0.9]` | #1145 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1280 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.2) [RHS<=0.9]` | #1159, #1163, #1350, #1351, #1355, #1356, #1362, #1366, #1371, #1410, #1412 | condizione ridondante × 11 |
| RHS=Mg, soglia 0.9 | #1164 `Mg <- (Al<=0.2, Ca<=1, K<=0.1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #1168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1186 `Mg <- (Al<=0.2, Ca<=0, ID<=12, K<=0.3, Na<=0.6) [RHS<=0.9]` | #1170, #1171, #1172, #1173, #1175, #1187, #1225, #1226, #1227, #1264, #1265, #1291, #1292, #1293, #1294, #1295, #1297, #1299, #1327, #1328, #1329, #1330, #1374, #1435 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1182 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1240 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1204 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1398 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1217, #1319, #1423 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1218 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #1312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1339 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1219, #1220, #1316, #1317, #1324, #1397 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #1223 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1300, #1315 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270, #1314 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1321 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271, #1308, #1313 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1349 `Mg <- (Al<=0.1, Ca<=0, K<=0.4, Na<=0.4, Si<=0.5) [RHS<=0.9]` | #1430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1444, #1518, #1566, #1575, #1590, #1596, #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #1466 `Mg <- (Al<=0.1, ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #1496 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1506 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1467, #1507, #1623 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1485 `Mg <- (Al<=0.1, Ca<=0, ID<=12, K<=0.3, Na<=1) [RHS<=0.8]` | #1468, #1469, #1471, #1472, #1473, #1475, #1476, #1477, #1478, #1480, #1481, #1486, #1497, #1523, #1524, #1525, #1526, #1527, #1528, #1529, #1559, #1563, #1564, #1578, #1579, #1580, #1582, #1583, #1585 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.8 | #1548 `Mg <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #1610 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1597 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1639 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1632 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1649 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #1650, #1656 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668, #1740, #1755, #1779 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1717, #1748, #1758, #1787 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1793 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #1677, #1678, #1679, #1681, #1682, #1687, #1689, #1692, #1693, #1694, #1695, #1718, #1722, #1723, #1733, #1734, #1735, #1737, #1739, #1749, #1750, #1751, #1752, #1753, #1754, #1764 | condizione ridondante × 26 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1747 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.1) [RHS<=0.7]` | #1785, #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771, #1772, #1782, #1790 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #1781 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #1783, #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #1882 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #1806, #1807, #1814, #1815, #1819, #1823, #1824, #1825, #1827, #1831, #1834, #1835, #1838, #1846, #1857, #1869, #1870 | condizione ridondante × 17 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894, #2014 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #2039 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.6) [RHS<=0.5]` | #1906, #1907, #1910, #1911, #1916, #1922, #1927, #1929, #1930, #1933, #1937, #1939, #1940, #1952, #1953, #1956, #1957, #1958, #1963, #1970, #1973, #1974, #1975, #1982, #1985, #1986, #1988, #2006, #2007, #2008, #2009, #2010, #2019, #2040, #2045 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1935, #1946, #2055 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #2043, #2052, #2056 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.4 | #2118 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2086, #2119 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2154 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #2132, #2158, #2191, #2204, #2205, #2219 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2189, #2202, #2203, #2213, #2214 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2196 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2193 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #2215, #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2198, #2208 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2232, #2233, #2265 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #2300 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #2234, #2235, #2259, #2287, #2288 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.1 | #2381 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #2383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2409, #2412, #2413, #2415, #2431, #2432, #2433, #2459, #2493, #2496, #2521 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2421 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2422 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #2504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2426 `Al <- (Ba<=1, ID<=12, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2430 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #2490 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2436, #2444, #2445 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2482 `Al <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.2]` | #2435 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2533 `Al <- (Na<=0.1, Si<=1.2, Type<=0) [RHS<=1.2]` | #2437 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2524 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2464, #2479, #2502, #2503 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2527 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2468 `Al <- (K<=1.2, Na<=0.1, Type<=0) [RHS<=1.2]` | #2480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2471 `Al <- (Ba<=0, ID<=12, K<=1.2, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2474 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2481 `Al <- (Ba<=0, Si<=0.2, Type<=0) [RHS<=1.2]` | #2475 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2499 `Al <- (Ba<=2, ID<=12, K<=1.2, Na<=0.3, Type<=0) [RHS<=1.2]` | #2509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2510 `Al <- (Ba<=0, Ca<=5, Si<=0.6, Type<=0) [RHS<=1.2]` | #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2647 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2534, #2536 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2578 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #2535, #2538, #2539, #2543, #2544, #2546, #2548, #2550, #2552, #2570, #2571, #2581, #2597, #2621, #2697, #2716 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2654, #2667, #2724 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2557 `Al <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=1.1]` | #2584, #2673 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2559 `Al <- (ID<=7, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2562 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2627 `Al <- (K<=0.5, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2564, #2590, #2591 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2567 `Al <- (Ba<=2, ID<=7, K<=0.7, Na<=0.3) [RHS<=1.1]` | #2683 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2727 `Al <- (ID<=10, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2573, #2661, #2737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2574 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2728 `Al <- (ID<=7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2580 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2585, #2586, #2617, #2618, #2635, #2677, #2678, #2679 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2604, #2605, #2684 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2608 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2628 `Al <- (Ba<=1, ID<=12, K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=1.1]` | #2703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2721 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #2629, #2644, #2704, #2706 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2707 `Al <- (Ba<=0, ID<=8, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2630, #2645 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2631, #2632, #2690 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2634 `Al <- (K<=0.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #2659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2640 `Al <- (Ca<=1, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #2729 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2649, #2651, #2692, #2700 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2657 `Al <- (Ca<=1, ID<=12, K<=0.4, Si<=0.6) [RHS<=1.1]` | #2653, #2655, #2670, #2671, #2719 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2663 `Al <- (Ca<=5, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #2666, #2694, #2696 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.1 | #2668 `Al <- (Ca<=1, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2674 `Al <- (Ba<=0, Ca<=1, K<=0.5, Na<=0.1, Type<=2) [RHS<=1.1]` | #2676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2682 `Al <- (K<=0.7, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.1]` | #2695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2733 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #2735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2740 `Al <- (Ba<=1, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2739, #2741, #2838, #2840, #3001 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2891 `Al <- (ID<=9, K<=0.7, Mg<=1.2, Na<=0.2) [RHS<=1]` | #2743, #2837 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2744 `Al <- (ID<=12, K<=0.5, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1]` | #2859 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2745 `Al <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #2890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2896 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #2747, #2898, #2920, #2922 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2752 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #2803, #2810 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2856, #2946, #2951 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2755, #2825, #2883, #2885, #3019 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2756 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2758, #2916 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2757, #2917, #2970, #3022 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2986 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2759, #2794, #2894, #2960, #2984 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2938 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2767 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #2976 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2814 `Al <- (K<=0.4, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #2775, #2815, #2816, #2996, #3026 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2828 `Al <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1]` | #2779, #2780 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2788 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #2900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2790, #2805, #2845, #2857, #2858, #2947 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2791 `Al <- (Ca<=1, ID<=12, K<=0, Si<=0.6) [RHS<=1]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2985 `Al <- (Ca<=2, ID<=6, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2793, #2831, #2833, #2893, #2959, #2963 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2795 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2796, #2855, #2950 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2797, #3021 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2800 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #2899, #2921 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2836, #2867 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2868 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2973 `Al <- (Ca<=2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2974 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2948 `Al <- (Ca<=2, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2807, #2949 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2811 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #2821, #2888 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2813 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #2820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2961 `Al <- (ID<=6, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=1]` | #2832, #2834, #2964 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3002 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2839, #2841, #2843, #2844, #2926, #2940, #3003, #3008 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2842 `Al <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #2941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2865 `Al <- (Ca<=1, ID<=12, K<=0.5, Na<=0.7, Si<=0.4) [RHS<=1]` | #2851, #2852, #2866 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2853 `Al <- (Ba<=1, ID<=7, Na<=1, Si<=0.3, Type<=1) [RHS<=1]` | #2958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2860 `Al <- (Ba<=1, ID<=4, Si<=0.3, Type<=1) [RHS<=1]` | #2861, #2967 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2882 `Al <- (Ca<=1, ID<=11, K<=0.7, Na<=0.3) [RHS<=1]` | #2997 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2884 `Al <- (ID<=10, Mg<=1.2, Na<=0.1, Si<=1.2) [RHS<=1]` | #2992, #2994 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2913 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2897 `Al <- (Ca<=1, ID<=8, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=1]` | #2919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2934 `Al <- (K<=0.5, Mg<=1.2, Na<=0.1, Type<=0) [RHS<=1]` | #2905, #2932 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2923 `Al <- (K<=0.5, Si<=0, Type<=0) [RHS<=1]` | #2989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2936 `Al <- (ID<=8, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2987 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2968 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #2952, #2972 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2954 `Al <- (Ca<=1, Na<=0.1, Type<=0) [RHS<=1]` | #3024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3009 `Al <- (Ba<=1, ID<=6, Na<=0.7, Si<=0.4) [RHS<=1]` | #3000, #3010 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #3018 `Al <- (ID<=10, Na<=0.2, Si<=0.4) [RHS<=1]` | #3006 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3007 `Al <- (Ba<=0, ID<=8, Na<=0.4, Si<=0.6) [RHS<=1]` | #3011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3188 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3029 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3194 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3034 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3032, #3033, #3035, #3204 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3038, #3041 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3243, #3287 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3040, #3176, #3239, #3241, #3244, #3332, #3340 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416, #3419 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3121 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3045, #3046, #3061, #3122 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3060 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3048, #3058 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3394 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3215 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #3057, #3119, #3132, #3209, #3248, #3280, #3291, #3309, #3352, #3376, #3406, #3425 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #3173 `Al <- (ID<=7, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3250 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #3063, #3164 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3064 `Al <- (ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=0.9]` | #3166, #3172, #3253, #3396 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3123 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3403 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3066, #3170, #3171, #3175, #3270, #3272, #3379 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3069 `Al <- (ID<=8, K<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #3097, #3388 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3073 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3364 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3092 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3417 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #3095, #3187, #3190, #3192, #3195, #3196, #3197, #3333, #3336, #3380 | condizione ridondante × 10 |
| RHS=Al, soglia 0.9 | #3151 `Al <- (K<=0, Mg<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #3098, #3157, #3389 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3135, #3136, #3137, #3138, #3229, #3382, #3386 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3100, #3102, #3143, #3213, #3383 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3112 `Al <- (Ba<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3117 `Al <- (Ca<=0, K<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3118, #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3120 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #3299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3347, #3367 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3230 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202, #3203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3131 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3358, #3360, #3418 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3134 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3139, #3140, #3288, #3319, #3387 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3141 `Al <- (ID<=10, K<=0.4, Na<=0.8, Si<=0.3, Type<=0) [RHS<=0.9]` | #3212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3214, #3292 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3165, #3167, #3168, #3169, #3267, #3268, #3269 | sbilanciata × 7 |
| RHS=Al, soglia 0.9 | #3178 `Al <- (Ca<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3180, #3181, #3182, #3371 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3179 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3265 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3183, #3184, #3185, #3266, #3446, #3448 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3189 `Al <- (Ba<=0, ID<=9, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3191 `Al <- (Ba<=1, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3199, #3337, #3339 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3193 `Al <- (Ba<=1, ID<=12, Mg<=0.1, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3228 `Al <- (Ba<=0, K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=0.9]` | #3219, #3324 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3442 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #3225, #3240, #3242 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3226 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #3227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3422 `Al <- (ID<=4, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3232, #3233 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3237 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3290, #3295 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3252 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3312, #3314 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3261 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3271, #3273, #3275, #3278, #3302, #3303, #3304, #3307, #3316 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3264 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #3277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3276 `Al <- (Ca<=1, ID<=8, Mg<=0.3, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3306, #3315 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3344 `Al <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0.9]` | #3408, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3345 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3357 `Al <- (ID<=8, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=0.9]` | #3359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3414, #3426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3576 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.8]` | #3450, #3451, #3453, #3558, #3587, #3589 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3478, #3622, #3687, #3699, #3701, #3710, #3720, #3721 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3460 `Al <- (ID<=12, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #3462, #3463, #3712, #3713 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3465 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3461, #3468, #3472, #3521, #3711 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3469 `Al <- (ID<=9, K<=0, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #3473, #3657, #3714 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3615 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3584 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3512, #3528 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3511, #3527 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561, #3718 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3497, #3529, #3559 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3490, #3510, #3526, #3591, #3592, #3595 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3560 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3562 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3493 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #3571, #3599, #3604, #3717, #3726 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #3656 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #3494 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3514, #3530 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3507 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #3498, #3499, #3501, #3517, #3566, #3667, #3731, #3746 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3704 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3500, #3708, #3709 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3509 `Al <- (Ca<=2, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3515, #3525, #3531 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3513 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #3590, #3593 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3532 `Al <- (ID<=9, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.8]` | #3516, #3533 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3524 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #3601, #3602, #3603, #3605, #3606, #3608, #3700, #3719, #3722, #3723, #3724, #3727, #3728, #3729 | a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3618, #3659 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3537 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #3619, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3538 `Al <- (ID<=1, K<=1.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #3665, #3735, #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3543 `Al <- (ID<=1, K<=0.4, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3544 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.6) [RHS<=0.8]` | #3600, #3733 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3550 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3570 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #3631, #3646, #3675 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3588 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3594 `Al <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3627, #3664, #3734, #3748 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3629 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3662 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3636 `Al <- (ID<=12, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #3754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3639 `Al <- (Ca<=1, K<=0, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3642, #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3661 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3707 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3703 `Al <- (ID<=7, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3725 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3736 `Al <- (Ba<=1, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3895, #3907, #3908, #3964, #4059, #4071, #4075 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3758 `Al <- (Ba<=1, ID<=2, Mg<=0, Si<=0.1) [RHS<=0.7]` | #3778, #3818, #3893, #3923, #3989, #4050, #4074, #4078 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #4019 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #3761, #3838, #3876, #3956 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3766 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=0.7]` | #3774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3963 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3767, #3775, #3804, #3969, #3972 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #3805, #3806, #3807, #3808, #3901, #3906, #3912, #3913, #3914, #3922, #3926, #4077 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3772 `Al <- (ID<=12, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #4001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3777 `Al <- (ID<=1, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3813, #3881, #3882, #4037 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3780 `Al <- (ID<=1, K<=1.2, Mg<=0, Si<=0.2) [RHS<=0.7]` | #3814 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3986 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #3785, #3946, #3947, #3951 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3798 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #3839, #3889, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4007 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3815, #3896, #3910, #4076 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3941, #3988, #4034 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #3824, #4020, #4043, #4054, #4087, #4094 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3884, #3911, #4047, #4086 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #4048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4038, #4053, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3833 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #4044, #4088 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3837 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #3875, #3888 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3883, #3938, #3976, #4031 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3843 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #3939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4042 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3844 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3869 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #3870, #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3905 `Al <- (Ba<=1, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3874, #3885, #3890, #3899, #3959, #3970, #3975 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3878, #3894, #3903, #3974 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3879, #3892, #3909, #3919, #3925, #3965 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3886 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3891 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #3900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3897, #4002 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3953 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #4029, #4033 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3960 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #3971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4115 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #4169, #4217, #4230, #4231, #4232, #4235, #4238, #4277, #4399, #4407, #4410, #4415, #4417, #4418, #4419, #4420, #4422, #4427, #4430, #4431, #4433, #4436, #4442, #4446, #4447, #4469 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129, #4390 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4257 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #4128, #4159, #4299 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4143 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #4382, #4393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4172 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #4264, #4295 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4296 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4553, #4572, #4646, #4701, #4708, #4729 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4620 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #4509, #4531, #4564, #4619, #4661, #4702, #4718 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4728, #4730, #4758 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #4528 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #4541, #4703, #4719, #4736, #4752 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #4649 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4544, #4653, #4705, #4709, #4715, #4720, #4754, #4756 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4916, #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937, #4945, #4946 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5158 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #5122, #5123, #5124, #5165, #5166, #5232, #5329, #5515 | condizione ridondante × 8 |
| RHS=Si, soglia 1.2 | #5126 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5227 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5321 `Si <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=1.2]` | #5127, #5133, #5138, #5142, #5143, #5147, #5149, #5150, #5153, #5159, #5164, #5168, #5169, #5172, #5173, #5175, #5176, #5177, #5178, #5183, #5185, #5186, #5187, #5188, #5190, #5191, #5192, #5193, #5194, #5195, #5196, #5203, #5204, #5205, #5206, #5210, #5215, #5218, #5225, #5226, #5229, #5230, #5231, #5234, #5235, #5240, #5242, #5243, #5250, #5252, #5253, #5254, #5255, #5256, #5263, #5272, #5273, #5276, #5277, #5278, #5279, #5281, #5282, #5284, #5299, #5306, #5308, #5310, #5313, #5314, #5315, #5322, #5325, #5327, #5330, #5332, #5338, #5346, #5347, #5350, #5351, #5352, #5353, #5354, #5358, #5367, #5372, #5373, #5375, #5376, #5382, #5388, #5396, #5406, #5418, #5422, #5424, #5439, #5441, #5442, #5443, #5444, #5450, #5455, #5459, #5465, #5481, #5483, #5485, #5490, #5497, #5502, #5503, #5504, #5509, #5513, #5517, #5522, #5527, #5529, #5536, #5537, #5540, #5541, #5542, #5543 | condizione ridondante × 119; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 1.2 | #5493 `Si <- (Al<=0.6, Ca<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5128, #5309, #5328, #5452, #5505 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5335 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #5129, #5381 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5131, #5237, #5248, #5296, #5302, #5303, #5340, #5368, #5392, #5470, #5507, #5518 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5201, #5304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5135 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5136, #5247, #5305, #5337, #5524 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5426 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.2) [RHS<=1.2]` | #5137, #5160, #5213, #5233, #5425 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5311 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5139, #5161, #5184, #5428, #5431, #5494 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5209 `Si <- (Ca<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #5140, #5390, #5427 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5269 `Si <- (Al<=0, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #5141, #5145 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5148, #5152, #5324, #5341, #5342, #5343, #5359, #5363, #5366, #5402, #5449 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5146, #5156, #5181, #5334, #5374, #5429, #5453, #5458, #5491, #5506 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5287, #5446, #5448, #5463 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5154 `Si <- (Al<=0.3, Ca<=1, ID<=10, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531, #5533 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5157 `Si <- (Ba<=0, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5336 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5163, #5499 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5170, #5171, #5377, #5404, #5436, #5476 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5174, #5371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5179 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #5378, #5379, #5383, #5389, #5451, #5456, #5535 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5312 `Si <- (Al<=0.1, Ca<=0, Na<=0.3, Type<=4) [RHS<=1.2]` | #5182, #5430 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5236, #5245, #5249, #5357, #5445, #5461, #5468, #5469, #5523 | condizione ridondante × 9 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5199, #5317, #5318, #5323, #5362, #5365, #5437 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511, #5516 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5307, #5369, #5393, #5400 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5270, #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5223 `Si <- (Al<=0, Ca<=2, K<=0.3, Mg<=0.6, Na<=0.5, Type<=1) [RHS<=1.2]` | #5217, #5224 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5414 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #5220 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5221, #5222, #5262, #5268, #5413 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5380 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=1) [RHS<=1.2]` | #5228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5251 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5239, #5246, #5438, #5440 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5385, #5411, #5520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5257 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5259 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5412, #5521 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5519 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5355 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5271 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5285, #5326, #5339, #5394, #5432 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5489 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #5286, #5447, #5464, #5467 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5471, #5474 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5294 `Si <- (Al<=0.7, Mg<=0.2, Na<=0) [RHS<=1.2]` | #5356, #5384 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5349 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5420 `Si <- (ID<=12, Mg<=0.2, Na<=0) [RHS<=1.2]` | #5300, #5416, #5433, #5454, #5457, #5460, #5466, #5482, #5484, #5486, #5492, #5498, #5512, #5514, #5525, #5528, #5530 | condizione ridondante × 17 |
| RHS=Si, soglia 1.2 | #5301 `Si <- (ID<=4, K<=0.5, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5360, #5391, #5395, #5397, #5526 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5344 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5345, #5532, #5534 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5407, #5477 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5423 `Si <- (ID<=1, K<=1.2, Na<=0.2) [RHS<=1.2]` | #5501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5544 `Si <- (Al<=0, ID<=3, Na<=1.2) [RHS<=1.1]` | #5765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5546, #5608, #5763, #5806, #5844, #5850 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5547, #5548, #5549, #5550, #5551, #5553, #5556, #5557, #5566, #5568, #5570, #5571, #5573, #5576, #5578, #5583, #5585, #5586, #5592, #5596, #5604, #5607, #5611, #5613, #5616, #5618, #5622, #5628, #5636, #5641, #5646, #5647, #5648, #5649, #5652, #5655, #5660, #5662, #5664, #5666, #5668, #5670, #5672, #5674, #5677, #5680, #5684, #5686, #5689, #5691, #5693, #5694, #5695, #5699, #5700, #5701, #5704, #5706, #5708, #5710, #5711, #5721, #5730, #5738, #5740, #5747, #5750, #5752, #5770, #5774, #5778, #5779, #5783, #5784, #5785, #5786, #5787, #5788, #5789, #5790, #5792, #5793, #5794, #5805, #5807, #5810, #5812, #5813, #5816, #5817, #5820, #5821, #5822, #5823, #5824, #5825, #5827, #5831, #5832, #5833, #5834, #5835, #5837, #5839, #5840, #5841, #5845, #5856 | condizione ridondante × 106; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5632 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #5555, #5631, #5633, #5675, #5697, #5702, #5756, #5780, #5781, #5809 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5722, #5725, #5761 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640, #5775 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5683, #5828 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5733 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #5569, #5584, #5588, #5594, #5598, #5621, #5625, #5688, #5690, #5741, #5745, #5748, #5777, #5791, #5814, #5836, #5838 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5595, #5743 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5582, #5590, #5732, #5736 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5602, #5606, #5610, #5612, #5614, #5617, #5619, #5623, #5630, #5642, #5651, #5653, #5656, #5661, #5663, #5665, #5667, #5669, #5671, #5673, #5676, #5678, #5681, #5685, #5687, #5720, #5726, #5735, #5739, #5746, #5751, #5769, #5771, #5776, #5811, #5829, #5846, #5848, #5849, #5852 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5782 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #5587 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5601 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5599, #5742 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5705 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #5609 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830, #5853 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #5808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5624, #5627 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5634, #5638, #5696 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5643, #5644, #5703, #5749, #5818, #5851 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5728 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5658 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5659, #5758, #5772 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5767 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #5679 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5802 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753, #5799, #5815 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5714 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #5759 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5847 `Si <- (Al<=0.6, K<=0.3, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5715, #5716 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5717 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5803 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5723, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5842 `Si <- (Al<=0.1, Ca<=1, ID<=5, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #5773 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5826 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5796, #5797 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5857 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #5858, #5881, #5923, #5987, #5992, #6009, #6011, #6012, #6067, #6107, #6119, #6124, #6169, #6222 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5859, #5862, #5863, #5864, #5865, #5866, #5868, #5869, #5871, #5873, #5875, #5876, #5877, #5878, #5880, #5890, #5891, #5892, #5893, #5896, #5905, #5910, #5911, #5918, #5919, #5924, #5927, #5932, #5936, #5939, #5942, #5949, #5959, #5962, #5965, #5968, #5971, #5975, #5978, #5981, #5986, #5990, #5994, #5995, #6000, #6001, #6002, #6015, #6019, #6023, #6027, #6030, #6035, #6038, #6041, #6044, #6047, #6051, #6056, #6060, #6066, #6068, #6071, #6073, #6075, #6076, #6078, #6087, #6093, #6095, #6101, #6106, #6117, #6126, #6141, #6142, #6143, #6144, #6149, #6152, #6155, #6158, #6166, #6172, #6178, #6186, #6195, #6205, #6226, #6239, #6240, #6242, #6243, #6244, #6245, #6247, #6248, #6249, #6250, #6251, #6282, #6283 | condizione ridondante × 95; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 1 | #5860 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #6135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5996 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5861, #5982, #5993, #5998, #6003, #6032, #6033, #6049, #6069, #6070, #6072, #6074, #6147, #6175, #6177, #6197, #6228, #6229, #6232 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5867, #6130, #6146 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5870, #5983, #6077, #6136, #6217 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5917, #6014, #6253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6004 `Si <- (Al<=0, Na<=0, Type<=3) [RHS<=1]` | #5882, #5903, #5912, #5926, #5931, #5935, #5938, #5941, #5944, #5958, #5961, #5964, #5967, #5970, #5973, #5977, #5980, #5985, #5989, #6006, #6016, #6020, #6024, #6028, #6031, #6036, #6039, #6042, #6045, #6048, #6054, #6058, #6062, #6079, #6088, #6099, #6102, #6111, #6121, #6127, #6145, #6150, #6153, #6156, #6161, #6171, #6174, #6180, #6184, #6188, #6193, #6194, #6199, #6203, #6204, #6208, #6214, #6215, #6220, #6223, #6224, #6225, #6230, #6234, #6256, #6258, #6260, #6264, #6266, #6269, #6273, #6275, #6277 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6098 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #5884, #5951, #6005, #6065, #6182, #6211, #6262 | condizione ridondante × 7 |
| RHS=Si, soglia 1 | #6097 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #5885, #5886, #5956, #6008, #6115, #6185, #6261 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5887, #5897, #5922, #6118 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5888 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #5889, #5920, #6007, #6096, #6114, #6183, #6241, #6278 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #5948, #5952, #6080, #6090, #6112, #6113 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5940 `Si <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=1]` | #5899, #5925, #5930, #5934, #5937, #5943, #5957, #5960, #5963, #5966, #5969, #5972, #5976, #5979, #5984, #5988, #5991, #6013, #6018, #6021, #6025, #6029, #6034, #6037, #6040, #6043, #6046, #6050, #6055, #6059, #6063, #6084, #6089, #6100, #6105, #6116, #6125, #6132, #6148, #6151, #6154, #6157, #6162, #6168, #6173, #6179, #6187, #6190, #6196, #6200, #6206, #6209, #6227, #6231, #6235, #6257, #6259, #6263, #6265, #6268, #6272, #6274, #6276 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122, #6279 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5904 `Si <- (Al<=0.3, Ba<=1, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6086, #6238, #6254 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921, #5947, #5950, #6092 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6010 `Si <- (Al<=0, K<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5928, #6128 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6123 `Si <- (Al<=0.2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5945, #6052, #6255 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6026 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #5974, #6061 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6057 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6064, #6189, #6212 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #6081 `Si <- (K<=0.1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6129 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #6134, #6140 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6110 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.3) [RHS<=1]` | #6163, #6176, #6181, #6191, #6192, #6198, #6201, #6202, #6207, #6210, #6213, #6216, #6233, #6270, #6284 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6219 `Si <- (Al<=0, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1]` | #6131, #6138, #6139, #6271 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6133 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1]` | #6160 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6167 `Si <- (ID<=1, Mg<=1.2, Na<=0.1) [RHS<=1]` | #6218 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6252 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #6236, #6237 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6293 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #6285, #6286, #6287, #6288, #6289, #6290, #6291, #6292, #6295, #6296, #6297, #6299, #6304, #6308, #6310, #6314, #6315, #6316, #6320, #6322, #6324, #6327, #6329, #6331, #6333, #6336, #6339, #6341, #6344, #6346, #6348, #6351, #6353, #6357, #6359, #6361, #6365, #6367, #6370, #6372, #6378, #6380, #6382, #6384, #6388, #6390, #6392, #6395, #6397, #6400, #6402, #6404, #6406, #6408, #6411, #6419, #6422, #6427, #6429, #6431, #6433, #6437, #6441, #6442, #6443, #6444, #6445, #6448, #6449, #6450, #6453, #6454, #6455, #6457, #6458, #6461, #6462, #6463, #6465, #6466, #6467, #6472, #6475, #6476, #6477, #6478, #6479, #6480, #6482, #6485, #6486, #6487, #6488, #6489, #6490, #6491, #6492, #6493, #6495, #6496, #6497, #6498, #6500, #6501, #6502, #6503, #6504, #6508, #6510, #6514, #6515, #6516, #6517, #6518, #6519, #6520, #6521, #6524, #6525, #6531, #6532, #6533, #6534, #6535, #6537, #6538, #6539, #6560 | condizione ridondante × 124; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #6294 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #6313, #6373, #6410, #6469, #6484 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311, #6325, #6385, #6386, #6459, #6460 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6354, #6364, #6413, #6436, #6513 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6312, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6305 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6306, #6307, #6318, #6319, #6362, #6412, #6423, #6470, #6473, #6481 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #6309 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #6393, #6420 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6369 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #6317, #6321, #6323, #6326, #6328, #6330, #6332, #6335, #6338, #6340, #6343, #6345, #6347, #6349, #6352, #6355, #6358, #6360, #6363, #6366, #6371, #6377, #6379, #6381, #6383, #6387, #6389, #6391, #6394, #6396, #6401, #6403, #6405, #6407, #6409, #6414, #6421, #6424, #6428, #6430, #6432, #6434, #6438, #6439, #6509, #6511, #6512, #6522, #6523, #6526, #6527, #6530, #6540, #6541, #6542, #6543, #6544, #6546, #6547, #6548, #6549, #6550, #6551, #6552, #6553, #6554, #6555, #6556, #6557, #6558, #6559, #6562 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6334 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6398, #6399, #6440, #6464, #6499, #6505, #6528, #6529 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6368 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6425 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6446 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #6447, #6494 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6483 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6639 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #6564, #6565, #6566, #6567, #6568, #6569, #6570, #6571, #6572, #6573, #6577, #6578, #6579, #6580, #6581, #6582, #6583, #6584, #6585, #6586, #6587, #6588, #6589, #6590, #6591, #6592, #6594, #6596, #6597, #6598, #6601, #6603, #6604, #6605, #6606, #6607, #6608, #6609, #6610, #6611, #6612, #6613, #6614, #6615, #6616, #6617, #6618, #6619, #6620, #6621, #6622, #6636, #6640, #6641, #6642, #6643, #6644, #6645, #6647, #6648, #6650, #6651, #6652, #6653, #6654, #6655, #6656, #6657, #6658, #6660, #6661, #6662, #6663, #6664, #6665, #6666, #6670, #6671, #6673, #6675, #6677, #6678, #6679, #6680, #6681, #6682, #6683, #6684, #6685, #6686, #6687, #6688, #6689, #6690, #6693, #6695, #6696, #6697, #6698, #6701, #6703, #6704, #6705, #6706, #6709, #6710, #6711, #6712, #6713, #6714, #6715, #6716, #6717, #6724, #6729, #6730, #6731, #6732, #6733, #6734, #6736, #6737, #6738, #6739, #6740, #6741, #6743, #6746, #6747, #6748, #6749, #6750, #6751, #6752, #6753, #6754, #6755, #6756, #6757, #6758, #6759, #6760, #6761, #6762, #6763, #6764, #6765, #6766, #6767, #6768, #6769, #6772, #6774, #6775, #6776, #6778, #6779, #6781, #6784, #6799, #6802, #6805, #6807, #6809, #6812, #6813, #6814, #6815, #6816, #6817, #6818, #6819, #6821, #6823, #6825, #6827, #6830, #6832, #6834, #6837, #6838, #6841, #6843, #6844, #6845, #6846, #6847, #6849, #6851, #6853, #6854, #6857, #6858, #6859, #6860, #6861, #6862, #6863, #6864, #6865, #6866, #6867, #6869, #6870, #6871, #6873, #6875, #6876, #6878, #6880, #6883, #6884, #6885 | condizione ridondante × 213 |
| RHS=Si, soglia 0.8 | #6574 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #6600, #6659, #6672, #6700, #6719, #6783, #6831 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6595, #6626, #6692, #6694, #6721, #6727, #6798, #6836 | condizione ridondante × 9 |
| RHS=Si, soglia 0.8 | #6576 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6669, #6855 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6593, #6602, #6633, #6638, #6646, #6649, #6667, #6674, #6720, #6726, #6744, #6777, #6780, #6782, #6787, #6801, #6803, #6806, #6808, #6810, #6820, #6822, #6824, #6826, #6828, #6848, #6850, #6856 | condizione ridondante × 28 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6623, #6699, #6707, #6786, #6842, #6868, #6874, #6877 | condizione ridondante × 8 |
| RHS=Si, soglia 0.8 | #6624 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6631, #6632, #6635, #6722, #6725, #6791, #6792, #6793, #6794, #6795, #6811, #6829 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.8 | #6625 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6691, #6723, #6835 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6882 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.1) [RHS<=0.8]` | #6628, #6770 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6629 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #6668, #6702, #6708 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6804 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6634 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #6796, #6839 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6742 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6872 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6785 `Si <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6789 `Si <- (Al<=0.3, Ba<=0, ID<=8, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6790, #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.7 | #6886 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #6887, #6888, #6889, #6890, #6891, #6892, #6893, #6894, #6895, #6896, #6897, #6898, #6901, #6902, #6904, #6905, #6906, #6908, #6909, #6910, #6911, #6912, #6913, #6914, #6915, #6916, #6917, #6918, #6919, #6920, #6921, #6922, #6923, #6924, #6926, #6928, #6929, #6930, #6931, #6932, #6933, #6934, #6935, #6936, #6937, #6938, #6940, #6941, #6942, #6943, #6944, #6946, #6947, #6948, #6949, #6950, #6951, #6952, #6953, #6954, #6955, #6956, #6957, #6958, #6959, #6960, #6961, #6962, #6963, #6964, #6965, #6966, #6967, #6968, #6969, #6970, #6971, #6972, #6973, #6974, #6975, #6976, #6977, #6978 | condizione ridondante × 82; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #6927 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #6899, #6900, #6903, #6907, #6939 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #6979 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #6980, #6981, #6982, #6983, #6984, #6985, #6986, #6987, #6988, #6989, #6990, #6991, #6992, #6993, #6994, #6995, #6996, #6997, #6998, #6999, #7001, #7002, #7003, #7004, #7005, #7006, #7007, #7008, #7009, #7010, #7011, #7012, #7013, #7014, #7015, #7016, #7017, #7018, #7020, #7021, #7022, #7023, #7024, #7025, #7026, #7028, #7029, #7030, #7031, #7032, #7033, #7034, #7035, #7036, #7037, #7038, #7039, #7040, #7041, #7042, #7043, #7044, #7045, #7046, #7047, #7048, #7049, #7050, #7051, #7052, #7053, #7054, #7055, #7056 | condizione ridondante × 65; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 0.6 | #7019 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #7000, #7027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7061 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #7057, #7058, #7059, #7060, #7062, #7063, #7064, #7065, #7066, #7067, #7068, #7069, #7070, #7071, #7072, #7073, #7074, #7075, #7076, #7077, #7078, #7079, #7080, #7081, #7082, #7083, #7084, #7085, #7086, #7087, #7088, #7089, #7090, #7091, #7092, #7093, #7094, #7095, #7096, #7097, #7098, #7099, #7100, #7102, #7103, #7104, #7105, #7106, #7107, #7108, #7109, #7110, #7111, #7112, #7113, #7114, #7115, #7117, #7119, #7120, #7121, #7122, #7123, #7124, #7126, #7127, #7128, #7129, #7130, #7131, #7132, #7133, #7134, #7135, #7136, #7137, #7138, #7139, #7140, #7141, #7142, #7143, #7144, #7145, #7146, #7147, #7148, #7149, #7150, #7151, #7152, #7153, #7154, #7155, #7156, #7157, #7158, #7159, #7160 | condizione ridondante × 83; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=Si, soglia 0.5 | #7101 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.1) [RHS<=0.5]` | #7116, #7118, #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.4 | #7179 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #7161, #7162, #7163, #7164, #7165, #7166, #7167, #7168, #7169, #7170, #7171, #7172, #7173, #7174, #7175, #7176, #7177, #7178, #7180, #7181, #7182, #7183, #7184, #7185, #7186, #7187, #7188, #7189, #7190, #7191, #7192, #7193, #7194, #7195, #7196, #7197, #7198, #7199, #7200, #7201, #7202, #7203, #7204, #7205, #7206, #7207, #7208, #7209, #7210, #7211, #7212, #7213 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=Si, soglia 0.3 | #7214 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #7215, #7216, #7217, #7218, #7219, #7220, #7221, #7222, #7223, #7224, #7225, #7226, #7227, #7228, #7229, #7230, #7231, #7232, #7233, #7234, #7235, #7236, #7237, #7238, #7239, #7240, #7241, #7242, #7243, #7244, #7245 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #7246 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #7247, #7248 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7278, #7303 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7304 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7251, #7270, #7276, #7282 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7265, #7277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7259, #7260, #7262, #7263, #7264, #7275, #7281, #7290, #7293, #7294, #7296, #7297 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7261, #7273, #7274, #7286, #7288, #7299, #7300 | condizione ridondante × 7 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7268, #7269, #7302 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7280 `K <- (Ba<=1, Ca<=3, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #7292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7367 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7431 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #7308, #7315, #7317, #7318, #7319, #7327, #7337, #7338, #7354, #7419, #7424 | condizione ridondante × 11 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7380 `K <- (Ba<=0, Mg<=1.2, Si<=0.1) [RHS<=1.1]` | #7311, #7387, #7416 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7313 `K <- (Ba<=0, Ca<=2, Mg<=1.2, Na<=0.8) [RHS<=1.1]` | #7322, #7323, #7325, #7342, #7370, #7376, #7384, #7389 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #7314 `K <- (Ca<=2, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7336, #7340, #7404, #7425, #7429 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7414 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #7320, #7326, #7359 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7345 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=1.1]` | #7321, #7390, #7391 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7324, #7328, #7365, #7366, #7369, #7377, #7385 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7329 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7330, #7420, #7423 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7421 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7333 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.9) [RHS<=1.1]` | #7335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7344, #7378, #7379 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7350 `K <- (Al<=0.6, Ca<=3, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #7348, #7349, #7398, #7399, #7400 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7352 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #7355, #7381 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395, #7396, #7405 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #7360 `K <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=1.1]` | #7406, #7411 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7363 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #7372, #7402, #7410 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409, #7415 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7474 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=1.2) [RHS<=1]` | #7433, #7434, #7473, #7476, #7498, #7499, #7500, #7514, #7515, #7516, #7517, #7548, #7565, #7568, #7578, #7583 | condizione ridondante × 11; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7435, #7454, #7483, #7484, #7532, #7535, #7540, #7542, #7546, #7569 | condizione ridondante × 10 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7463, #7528, #7560, #7587 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #7437 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Type<=1) [RHS<=1]` | #7488, #7489, #7490, #7529, #7550, #7551, #7552, #7553, #7554 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475, #7577, #7582, #7584 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7536, #7556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7440, #7443, #7444, #7470, #7482, #7494, #7537, #7547, #7561, #7563, #7575 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7519 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7448 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.2) [RHS<=1]` | #7472, #7501, #7566, #7567 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7588 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #7452, #7480, #7580, #7591 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7453 `K <- (Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=3) [RHS<=1]` | #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7507 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #7455, #7531, #7534 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456, #7466 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7509 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #7461, #7486, #7487, #7506, #7555, #7557 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7524 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #7464, #7477, #7520, #7523, #7530, #7541 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7495 `K <- (Ba<=0, Na<=0.1, Si<=0.7, Type<=3) [RHS<=1]` | #7503, #7518, #7576 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7579 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7564, #7571, #7572 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7646 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.9, Type<=4) [RHS<=0.9]` | #7596, #7635, #7643, #7645, #7648, #7672, #7680, #7726 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7597, #7628, #7671, #7673, #7697, #7698, #7699 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #7639 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #7598, #7642, #7679, #7694 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7627, #7676, #7709 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7689 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #7601, #7631, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7602, #7607, #7608, #7609, #7612, #7614, #7624, #7636, #7637, #7638, #7654, #7655, #7686, #7688, #7713, #7714, #7715, #7716, #7717, #7736, #7737, #7739, #7740, #7743, #7744, #7755, #7756 | condizione ridondante × 26; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7687 `K <- (Ca<=1, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7610, #7615, #7617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7663, #7664, #7690, #7691, #7720, #7745, #7750 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7657 `K <- (Al<=1.2, Ca<=1, Mg<=1.2, Si<=0.5) [RHS<=0.9]` | #7613, #7632, #7640, #7712, #7718, #7721, #7723, #7724, #7732, #7738, #7741 | sbilanciata × 10; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7751 `K <- (Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7710, #7747 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7629, #7711 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7630, #7668, #7683, #7696 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7742 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7634, #7652, #7653 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7670, #7681, #7729 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7678, #7682, #7702, #7703, #7704, #7705 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7719 `K <- (Al<=0.3, Ca<=1, Si<=1, Type<=4) [RHS<=0.9]` | #7656, #7722, #7730, #7731 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #7725 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #7749, #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #7727 `K <- (Al<=1.2, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7758 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #7848 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7935 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #7761, #7762, #7957, #7958, #7969, #7971 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #7980, #8078 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7766, #7880, #7881, #7894, #7999, #8000, #8003, #8013, #8072, #8073 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7768, #7789, #7869, #7870, #7871, #7873, #7874, #7890, #8004, #8026, #8027, #8033, #8090 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7866 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7931 `K <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=0.8]` | #7771, #7790, #7830, #7889, #7900 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7772, #7811, #7812, #7840, #7843, #7850, #7912, #7915, #7918, #7985, #8045, #8091, #8131 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #7773 `K <- (Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7774, #7781, #7838, #7844, #7845, #7847, #7853, #7913, #7914, #7919, #7920, #7986, #7987, #7988, #7989, #7990, #8044, #8046, #8049, #8051, #8062, #8063, #8092, #8093, #8097, #8098, #8115, #8116 | condizione ridondante × 22; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #7775, #7936, #8082, #8086, #8087 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #7831, #7833, #7875, #7992 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7779, #7780, #7837, #7865, #7878, #7904, #7929, #8118, #8119, #8134 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7800 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #7784, #7787, #7829, #7888, #7893, #7996 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #8100 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.2) [RHS<=0.8]` | #7785, #7792 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7786 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7998 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #7788, #8074 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7793, #7858, #7956 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7885, #7976, #7979, #7994, #8001, #8002, #8007, #8009, #8016, #8017, #8067 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #7803, #7851, #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #7802, #8037, #8150 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8122 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #7804, #7916, #8022, #8106, #8145 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7856, #7860, #7905, #7973, #8035, #8146, #8147 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #8021 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #7807, #7810 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7808 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.8]` | #7809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #8101 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7820 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=1, Type<=0) [RHS<=0.8]` | #7834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7824, #7883 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7825, #7827, #7832, #8138 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7826, #7886, #7898, #7963, #7993, #8008, #8015, #8069, #8070 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7828, #7854, #7964, #7965, #7967, #7968, #7975, #7978, #8040 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #7835 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.2, Type<=0) [RHS<=0.8]` | #7995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #7841, #8095, #8096 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8050, #8060, #8061 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #8128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8157 `K <- (Ca<=1, ID<=7, Na<=1.2) [RHS<=0.8]` | #7852, #7879, #8055, #8114, #8158 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7939 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=1.1) [RHS<=0.8]` | #7861, #7862, #7928, #7937, #8043, #8133 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7922, #7923, #8094, #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7882, #7887, #7895, #7961, #8014 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8005 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #7891, #7970, #8011 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8006 `K <- (Al<=0.3, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7892, #7959 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7896 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #8010, #8012 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7897, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7907, #7909, #8032, #8081 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924, #7925 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7934 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=0.8]` | #7933, #7960, #7966 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8085, #8124 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7982, #7984 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #7946, #7953, #8077, #8102 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7955, #8083 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #8104, #8105, #8121, #8143, #8144 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #8024 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #8023, #8025 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047, #8048 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #8110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8705 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8159, #8244 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8161, #8234, #8235, #8556 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8162, #8236, #8301, #8303, #8382, #8385, #8388, #8392, #8396, #8472, #8655 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8574 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8166, #8442 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8177, #8345, #8346, #8452, #8453, #8469, #8476, #8659 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8179, #8347, #8348, #8451, #8468, #8471, #8477, #8561, #8660 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8231, #8370 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8263, #8294, #8406, #8439, #8479 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8184, #8190, #8192, #8212, #8239, #8290, #8360, #8456, #8457, #8459, #8460, #8462, #8585, #8656, #8658, #8667, #8668, #8733, #8734 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8185 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8211, #8224, #8225, #8240, #8264, #8296, #8299, #8407, #8431, #8438, #8455, #8475, #8495, #8500, #8520, #8564, #8612, #8617, #8669, #8713, #8735, #8752 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8187, #8189, #8191, #8197, #8210, #8213, #8238, #8367, #8461, #8467, #8562, #8661 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #8188 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=0.7]` | #8624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8282, #8604 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8636 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8398 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8203 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #8416, #8664, #8696, #8719 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8292 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #8209, #8362, #8518, #8563, #8566, #8567, #8618 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8265 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8214, #8223, #8297, #8298, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8216, #8221, #8277, #8285, #8349, #8484, #8533, #8601, #8634, #8662, #8737, #8766 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8597 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #8217, #8276, #8281, #8599, #8600 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8222, #8474, #8492, #8493, #8753 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8598 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=0.7]` | #8230, #8372, #8401, #8539, #8547, #8572, #8767, #8768 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8701 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.2) [RHS<=0.7]` | #8241, #8704 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8242 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #8628, #8702, #8703, #8707 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8243 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #8629 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8245 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #8246, #8259, #8271, #8321, #8404, #8428, #8487, #8501, #8512, #8635, #8637, #8642, #8650, #8652, #8653, #8712, #8715, #8740, #8745, #8762, #8764 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8422, #8450, #8639, #8709 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8449 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8249, #8250, #8255, #8256, #8748, #8749 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8258, #8697, #8698, #8746, #8747 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8253 `K <- (Ca<=1, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8640, #8710 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8408, #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8318, #8319, #8378, #8419, #8610, #8643, #8683, #8688 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311, #8373, #8424 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8544 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.7]` | #8272, #8302, #8523, #8526, #8543, #8550, #8573, #8602, #8607 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8531 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8273, #8481, #8524, #8541, #8546, #8552, #8553 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8274 `K <- (Ba<=0, Mg<=1.2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8286, #8596, #8632 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8409, #8411, #8421, #8426, #8427, #8675, #8699, #8700 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8619 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #8279, #8513, #8630, #8631 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8623 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8517 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8304 `K <- (Al<=1, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #8380, #8381, #8383, #8557 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8309 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.2) [RHS<=0.7]` | #8389, #8393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8310 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #8361, #8463, #8464, #8465, #8466, #8569, #8657 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8644 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #8314, #8369, #8374, #8633, #8684, #8765 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8324 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #8445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8325 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8335, #8356, #8415, #8663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8353 `K <- (Ca<=1, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8336, #8355, #8503, #8665, #8694, #8718 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8337, #8338, #8340, #8514, #8729 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8515 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=12, Type<=0) [RHS<=0.7]` | #8339, #8615 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8387 `K <- (Ca<=1, ID<=1, Si<=1.2) [RHS<=0.7]` | #8359, #8621, #8758 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8625 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=12, Si<=0.5) [RHS<=0.7]` | #8364, #8365, #8555, #8558 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8594 `K <- (Al<=0.1, Ba<=0, ID<=12, Si<=0.2) [RHS<=0.7]` | #8366 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8368, #8371, #8423, #8425, #8444, #8720 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8545 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8375, #8554 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8376, #8540, #8595, #8685 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8379, #8591 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8429 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #8410 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8417, #8560 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8434 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8755 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #8470 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8473 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #8613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8522 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542, #8586, #8588 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8551, #8673, #8769 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8502 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=1.2) [RHS<=0.7]` | #8614 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8648, #8687, #8725 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8686 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #8532, #8587, #8590, #8679 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8670, #8671, #8672 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8584 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8724 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #8692 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9104 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9318, #9319, #9324, #9529 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8773 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #9478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9692 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872, #9487 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8822, #8906, #8907, #8908, #8911, #8912, #8915, #8923, #8937, #8950, #8954, #8961, #8964, #8970, #8976, #8977, #8981, #8986, #9024, #9033, #9039, #9043, #9112, #9127, #9136, #9173, #9188, #9195, #9230, #9231, #9234, #9276, #9277, #9282, #9287, #9290, #9406, #9413, #9425, #9445, #9446, #9491, #9492, #9495, #9496, #9497, #9498, #9499, #9501, #9502, #9521, #9558, #9567, #9568, #9569, #9570, #9571, #9572, #9573, #9574, #9597, #9598, #9599, #9615, #9617, #9618, #9619, #9620, #9623, #9624, #9655, #9656, #9662, #9663, #9670, #9671, #9672, #9676, #9677, #9682 | condizione ridondante × 64; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9129, #9130, #9185 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9074, #9683 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8783 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #9673 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #8786, #9065, #9245 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8787, #8795, #8801, #8901, #8903, #9012, #9058, #9064, #9368 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8789 `K <- (Al<=0.2, ID<=8, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8794, #8900, #9055, #9057, #9470, #9471 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8800 `K <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8790, #8802, #8803, #8862, #8902, #9063 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8791 `K <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #8792, #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056, #9255, #9360, #9364 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9365 `K <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #8798, #9223, #9366 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8799 `K <- (Al<=0.8, ID<=12, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9218, #9369 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804, #8928, #8931, #8932, #9544, #9546, #9556 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8927 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #8805, #8933, #9545 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8807, #8810, #8837, #8873, #8874, #8875, #8878, #9029, #9032, #9100, #9139, #9292, #9300, #9407, #9427, #9451, #9493, #9494, #9526, #9537, #9543, #9588, #9589, #9631, #9668 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8809, #8877, #8881, #9036, #9041, #9101, #9168 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8813, #8886, #9273 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8814 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8824 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #8815, #8830, #8831, #8832, #8833, #8834, #8835, #8836, #8998, #9202, #9209, #9210, #9212, #9214, #9296, #9370, #9373, #9378, #9379, #9380, #9381, #9384, #9465, #9466, #9467, #9514, #9520, #9562 | condizione ridondante × 26; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8861, #8871, #9213, #9232, #9519, #9522, #9621, #9689 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #8819, #8898, #8940, #8994, #9007, #9433, #9456 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8820 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8938, #9390, #9457, #9559 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #8845, #9114, #9115, #9447, #9477, #9577, #9585, #9605 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #9383 `K <- (Al<=1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=0.6]` | #8825, #8826, #8828, #8857, #8859, #9203, #9204, #9206, #9226, #9371, #9372, #9374, #9398, #9400, #9560 | sbilanciata × 11; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #8827, #8860, #9401 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #8858, #8992, #9205, #9399 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9119, #9120, #9122, #9437, #9481, #9485, #9527 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9310, #9393, #9442 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8846 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #8847, #8849, #9084, #9161, #9566, #9578 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9080, #9228, #9614 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #8854, #9085, #9089 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8856 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #8987, #9091, #9250, #9261, #9697 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9434 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #8866, #8955, #8957, #8958, #9435, #9523, #9525 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #9069 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8879 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #9102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8880 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #9103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9657 `K <- (Ca<=1, Na<=0, Si<=1.2) [RHS<=0.6]` | #8882, #8885, #9035, #9099, #9511, #9535, #9536 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9048 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #8883, #9707 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8888, #9003, #9138 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8890 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #8889, #8891, #8939, #9004, #9200, #9207, #9208, #9222, #9385, #9389, #9454, #9455, #9458, #9474, #9563, #9687 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #8894, #8899, #9006, #9008, #9251, #9386, #9388, #9690 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9026 `K <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.6]` | #8896, #8990, #9020, #9243, #9257, #9260 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8897 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #9014, #9097, #9215, #9375, #9376, #9377, #9469, #9508, #9516 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #8914, #8935, #9196, #9547, #9548, #9638, #9639 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9038, #9131, #9177, #9333, #9503, #9538, #9650, #9666 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8921 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9281, #9664 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9144, #9147, #9148, #9531, #9532, #9555, #9651 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8971, #9142, #9145, #9146, #9170, #9172, #9550, #9557 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #8926, #8930, #8934, #9193, #9630, #9634, #9635, #9637 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9117 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #8956, #8973, #9118, #9438, #9482, #9483, #9484, #9524 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9150, #9176, #9329, #9534, #9551, #9554, #9647 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9268 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #8967, #9019, #9311, #9312, #9314, #9347, #9348, #9349, #9350, #9450 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9070, #9072, #9552 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9415, #9422 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9211, #9382, #9391, #9459, #9468, #9473, #9515 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9220 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9000 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.2) [RHS<=0.6]` | #9002, #9600 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9155 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9009, #9010, #9011, #9152, #9153, #9154, #9162, #9163, #9285, #9286, #9355, #9356, #9357, #9358, #9629 | sbilanciata × 10; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9013 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #9110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9303 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.9) [RHS<=0.6]` | #9016, #9018, #9301, #9304, #9305, #9306, #9441 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #9017 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.1, Si<=1) [RHS<=0.6]` | #9302, #9439 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9025 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #9135 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9335, #9540, #9645, #9652 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9045 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9107, #9108, #9416, #9429, #9510, #9665 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9046 `K <- (Al<=0.2, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9073, #9174 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #9224, #9686 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9050, #9075, #9159, #9229, #9359, #9625 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9052, #9054, #9079, #9361, #9362, #9626 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9053, #9542, #9581 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9060, #9061, #9246, #9247 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9062, #9066, #9248 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9067 `K <- (Al<=0.8, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.6]` | #9071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9068, #9640 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9086, #9096, #9367, #9517 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9225, #9235, #9249, #9518 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9095 `K <- (Ca<=2, ID<=1, Na<=0.8, Si<=0.2) [RHS<=0.6]` | #9699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9106 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9309 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9123, #9440 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9140, #9528 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9141, #9143, #9327, #9332, #9530, #9549, #9553, #9641 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9149 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #9533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9156, #9157, #9158, #9160, #9561, #9580, #9582, #9627, #9628 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9164 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9169, #9178 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9175 `K <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #9430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9179 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9252 `K <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9263, #9700 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #9307, #9316, #9394 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9284 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9340 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9299, #9444 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9326 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9330 `K <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9411 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #9593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9601 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9632 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9649 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9723, #9757, #9778, #9845, #9917, #9928, #9931, #9941, #9969 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9733, #9744, #9745, #9751, #9758, #9768, #9769, #9772, #9801, #9807, #9808, #9811, #9832, #9840, #9848, #9849, #9899, #9900, #9902, #9913, #9927, #9930, #9943, #9953, #9954, #9962 | condizione ridondante × 26 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9711, #9746, #9770, #9793, #9803, #9818, #9820, #9878, #9944, #9963 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9815, #9838, #9842, #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9719, #9721, #9754, #9755, #9834, #9856, #9905, #9912, #9960 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9843, #9844, #9858, #9924, #9925, #9935, #9936, #9955, #9959 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9889 `K <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0) [RHS<=0.5]` | #9724, #9782 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9795 `K <- (Al<=0.1, Mg<=0, Si<=0) [RHS<=0.5]` | #9727, #9774, #9828, #9851, #9860, #9866, #9873, #9875, #9885, #9887, #9898, #9903, #9904, #9933, #9937, #9957, #9967, #9968 | condizione ridondante × 18 |
| RHS=K, soglia 0.5 | #9734 `K <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9763, #9777, #9780, #9879, #9920, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9886 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #9976 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #10023, #10069, #10094, #10100, #10164, #10167, #10168, #10171 | condizione ridondante × 8 |
| RHS=K, soglia 0.4 | #9981 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #9986, #10085, #10088 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #10114 `K <- (Al<=0.1, Mg<=0, Si<=0, Type<=1) [RHS<=0.4]` | #9988, #9989, #10015, #10016, #10017, #10053, #10065, #10077, #10078, #10080, #10081, #10083, #10113, #10126, #10153, #10154, #10155, #10166 | condizione ridondante × 18 |
| RHS=K, soglia 0.4 | #9991 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #10058 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10165 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #10034 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10066 `K <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #10118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10079 `K <- (Al<=0.1, Mg<=0, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.4]` | #10122 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10116 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10183, #10193, #10210, #10211, #10251, #10298, #10300, #10306, #10310, #10311, #10318, #10319 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10196 `K <- (Ba<=1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #10184, #10186, #10191, #10212, #10221, #10268, #10269, #10270, #10283, #10285, #10287, #10291, #10292, #10301, #10312, #10313, #10316, #10317 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10187, #10223, #10225, #10232, #10267 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #10200 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #10189, #10190, #10209, #10226, #10299 | condizione ridondante × 5 |
| RHS=K, soglia 0.2 | #10493 `K <- (Al<=0.2, Mg<=0, Si<=0, Type<=0) [RHS<=0.2]` | #10332, #10351, #10373, #10375, #10415, #10452, #10453, #10454, #10484, #10502, #10505, #10514 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10333 `K <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #10449, #10451 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10344, #10346, #10381, #10383, #10398, #10403, #10405, #10408, #10516 | condizione ridondante × 10 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10340, #10384, #10518, #10525, #10537, #10550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #10646 `K <- (Al<=0.2, ID<=9, Mg<=0, Si<=0) [RHS<=0.1]` | #10576, #10582, #10583, #10590, #10619, #10647, #10657 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #10750 `Ca <- (Fe<=12) [RHS<=11]` | #10748, #10749, #10751, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10753 `Ca <- (Mg<=1.2) [RHS<=10]` | #10757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764, #10766 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10773 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10788 `Ca <- (Al<=1, Na<=1.2) [RHS<=8]` | #10774, #10781, #10787 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10776, #10782, #10783 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10785 `Ca <- (Al<=1.2, Ba<=0, Na<=1.2) [RHS<=8]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10830 `Ca <- (Al<=0.9, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10795, #10796, #10800, #10824, #10843, #10844, #10852, #10863 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10828 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #10798, #10826, #10827, #10829, #10864 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10803, #10806, #10842 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10804, #10807, #10823, #10845 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #10856 `Ca <- (Al<=0.2, ID<=12, K<=0.4) [RHS<=7]` | #10809 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10811 `Ca <- (ID<=6, Na<=1.1) [RHS<=7]` | #10812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10813, #10855 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10858 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #10818 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10820, #10822 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10837 `Ca <- (ID<=12, K<=0.4, Na<=0.8) [RHS<=7]` | #10840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905, #10958 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11004 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #10867, #10932, #10956, #10965 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975, #11006 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910, #10962, #10967 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10906, #10942, #10968, #10991 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10873 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #10959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10874 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #10931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10875 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #10880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10921 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #10878, #10901, #10933, #11008 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10882, #10900, #10923, #10940, #10984, #11000 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10973 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #10883, #10884, #10887, #10888, #10889, #10890, #10892, #10935, #10936, #10943, #10964, #10966, #10972, #10977, #10986 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10914 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #10885, #10903, #10960 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10963 `Ca <- (Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=6]` | #10886, #10915, #10951, #10954, #10955, #10969, #10974, #10976, #10998, #11005 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10891, #10920, #10946, #10952, #10953 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10994 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10988 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10916, #10934, #10938, #10941, #10950, #10981 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #10949, #11009 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10926, #10928 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10945 `Ca <- (Al<=1, Ba<=0, Na<=1.2, Si<=0.8) [RHS<=6]` | #10944, #10947, #10948, #10979, #10980 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #10970 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #10987, #10997 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11251 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11012 `Ca <- (Al<=0.4, ID<=4, Na<=1.2) [RHS<=5]` | #11157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11013, #11158, #11283 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11016 `Ca <- (Al<=0.1, ID<=12, Na<=0.6) [RHS<=5]` | #11014, #11086 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11017 `Ca <- (Al<=0.5, ID<=12, Na<=0) [RHS<=5]` | #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11031 `Ca <- (Al<=1, Mg<=1.2, Na<=0.3) [RHS<=5]` | #11018, #11166, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11021, #11028, #11029, #11056, #11130, #11195, #11227, #11228, #11289 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11025, #11109 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11027, #11204 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11032 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11177, #11239 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11094, #11145, #11147, #11171, #11175, #11202, #11240, #11266, #11267, #11285, #11286, #11287 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11036, #11051, #11052, #11053, #11095, #11144, #11146, #11150, #11152, #11178, #11219, #11220, #11222, #11223, #11263 | condizione ridondante × 15 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11054, #11104 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11042 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #11043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11154 `Ca <- (Al<=0.3, K<=0, Mg<=1.2) [RHS<=5]` | #11044, #11076, #11207 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11143 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #11046, #11059, #11068, #11151, #11179, #11212, #11215, #11216, #11230, #11264 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11224 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #11047, #11067, #11069, #11211 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11048, #11275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127, #11282 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11050, #11137 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183, #11193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11065 `Ca <- (Al<=0.7, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #11057, #11058, #11181, #11191 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #11182 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #11060, #11062, #11180, #11190, #11192 | sbilanciata × 5 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11063, #11070, #11071, #11073, #11074, #11075, #11077, #11226 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186, #11197 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11232 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #11066, #11187, #11198 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11235 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #11072, #11161, #11233, #11236 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11117 `Ca <- (Na<=0, Si<=0.7) [RHS<=5]` | #11078, #11097, #11203, #11242 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11112 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Si<=0.6) [RHS<=5]` | #11080 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11085, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11274 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11090 `Ca <- (Al<=0.1, K<=0.3, Na<=0.4, Type<=0) [RHS<=5]` | #11243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11091, #11092 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11107, #11259, #11260 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11110 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #11205 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11213 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11221, #11268, #11284 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11132, #11225, #11291 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11174 `Ca <- (ID<=12, K<=0.4, Na<=0.7, Si<=1.2) [RHS<=5]` | #11119, #11120, #11271 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11121, #11248 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11129, #11272, #11276 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11165, #11253, #11273 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11188, #11189, #11199, #11200, #11290 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11133 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #11184 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11134, #11292 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11138 `Ca <- (ID<=10, K<=1.2, Mg<=0.7) [RHS<=5]` | #11136, #11140, #11217, #11265 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11142 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.6) [RHS<=5]` | #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11218 `Ca <- (Al<=1, ID<=12, Mg<=1.2) [RHS<=5]` | #11168, #11270 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11194 `Ca <- (Al<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=5]` | #11249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11214 `Ca <- (Mg<=0.4, Na<=0.4, Si<=1.2) [RHS<=5]` | #11238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11229 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5) [RHS<=5]` | #11237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11246 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #11247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11447 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=4]` | #11293, #11308, #11310, #11324, #11352, #11373, #11380, #11383, #11386, #11402, #11413, #11433, #11434, #11435, #11443, #11444, #11446, #11449, #11468, #11473, #11474, #11481, #11482, #11483, #11484, #11492, #11496, #11510, #11512, #11514, #11544, #11557, #11594, #11595, #11597 | condizione ridondante × 19; sbilanciata × 16 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11296, #11307, #11321, #11363, #11409, #11472, #11518, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11407, #11412, #11509, #11523, #11602 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11301 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #11347, #11489 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11410 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11520, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11303 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #11350, #11454, #11491 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586, #11589 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11338, #11381, #11451, #11469, #11485, #11528, #11552, #11596 | condizione ridondante × 9 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11330, #11335, #11337, #11379, #11382, #11384, #11387, #11450, #11555 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11396 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #11317, #11339, #11411, #11445, #11508, #11517, #11522, #11529, #11553, #11554 | condizione ridondante × 10 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11332 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11323, #11334, #11385, #11414 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11326, #11327, #11329, #11400, #11590, #11593 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #11336 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #11328 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11530 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #11331, #11333, #11401, #11588, #11591 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11499 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.2, Type<=1) [RHS<=4]` | #11341, #11346, #11369, #11416 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11524 `Ca <- (K<=0, Na<=0.4, Si<=1.2) [RHS<=4]` | #11344, #11525 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11502 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #11345, #11366, #11415, #11423 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11601 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #11348 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11353 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #11357, #11426, #11427, #11428, #11429, #11430 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11354 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #11359, #11527 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11361 `Ca <- (K<=0, Na<=0.9, Si<=1.1, Type<=2) [RHS<=4]` | #11432 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11362 `Ca <- (K<=0.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=4]` | #11424 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11365, #11376, #11464, #11575 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11367, #11515 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11477, #11551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11371 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11408 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #11375, #11486 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11378 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11392, #11562 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11465 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #11395, #11535 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11566 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.9, Na<=0.6) [RHS<=4]` | #11398, #11399, #11448, #11493, #11533, #11550, #11556, #11565, #11568, #11584, #11587 | sbilanciata × 8; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11405 `Ca <- (Al<=0, ID<=10, Si<=1.2) [RHS<=4]` | #11538 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11419, #11431 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11479, #11494, #11532, #11546, #11569 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11560 `Ca <- (Al<=0.4, K<=1, Mg<=1.2, Na<=1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11549, #11558, #11561, #11564, #11567 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455, #11600 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11475, #11476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11460 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #11462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11581 `Ca <- (ID<=12, Na<=0.4, Si<=0.5) [RHS<=4]` | #11478 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11506 `Ca <- (Al<=0.2, K<=0.2, Na<=0) [RHS<=4]` | #11519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11516 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #11599 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11531 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #11545, #11583, #11585 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11536 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.2) [RHS<=4]` | #11578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11537 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11612, #11628, #11796, #11799, #12013, #12160, #12212 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11613, #11616, #12246 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11614 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #11619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11675, #11681, #11905, #11937, #11967, #11982, #12073, #12199, #12352, #12359, #12382, #12433, #12488 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #11807, #12026, #12042, #12305, #12360, #12399, #12459 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11984 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11620, #11624, #11626, #11640, #11914, #11962, #12022, #12096, #12102, #12217, #12222, #12248 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11621, #11623, #11729, #11929, #12040, #12098, #12207, #12307, #12361, #12362, #12366, #12396, #12457 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #12018 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11622, #11625, #11697, #11909, #11989, #12017, #12099, #12227, #12256, #12276 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629, #12161, #12408 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12115, #12168, #12238 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11634 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #11780, #12052, #12229 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11635 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #11686, #11888, #12189, #12239, #12240, #12351, #12353, #12379, #12380, #12482 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11759, #11942, #11944, #11956, #12129, #12376, #12383, #12386, #12395, #12400 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11845, #11881, #12387, #12392, #12393 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11673 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #11639, #11926, #11994 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11795 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=3]` | #11641, #12496 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12469 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #11644, #11647, #11648, #11649, #12180, #12185 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #12228 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12186 `Ca <- (Al<=1, Ba<=0, ID<=9, Si<=0.1) [RHS<=3]` | #11650, #12470 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651, #12472 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11652 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #12031, #12134, #12297, #12299, #12302, #12314, #12377, #12477 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11653, #11712, #11804, #12008, #12069, #12309, #12318 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11657 `Ca <- (ID<=12, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #11654, #12002, #12324 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11655, #11802, #12006, #12316 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11656 `Ca <- (ID<=12, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #12317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11954 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #11658, #12070, #12323, #12424 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11663 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #11659, #11665, #11667, #11728, #11752, #11753, #11998, #12128 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733, #11996 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11662 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #11755, #11756 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11931 `Ca <- (Al<=0, Na<=1, Si<=1, Type<=0) [RHS<=3]` | #11664, #11934 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #11718, #11743, #11744 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11671, #11786, #11792, #11793, #11964, #12049, #12054, #12055, #12057, #12058, #12235, #12237 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #12479 `Ca <- (ID<=12, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #11670, #12304, #12480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12080 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #11676, #11680, #11936, #11949, #12074, #12075, #12455, #12487 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12077 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11678, #11939, #12079 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11941 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=3]` | #11679, #11700, #11702, #11882, #12014, #12016, #12078 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11682, #12123, #12489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12473 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11696, #11764, #11768, #11778, #11860, #11861, #11872, #11876, #12194, #12279, #12427 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11688, #11693, #11695, #11763, #11766, #11770, #11771, #11772, #11777, #11818, #11822, #11826, #11835, #11836, #11847, #11849, #11850, #11852, #11853, #11854, #11855, #11856, #11865, #11879, #11880, #11886, #11887, #12033, #12091, #12267, #12268, #12272, #12273, #12284, #12290, #12337, #12338, #12339 | condizione ridondante × 30; sbilanciata × 8 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11691, #11692, #11834, #11890, #11892 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12076, #12190, #12432 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11698, #11830, #11867, #11869, #12343, #12348 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11980 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11699, #11705, #11773, #11842, #11893, #11912, #11985, #11987, #12021, #12152, #12198, #12204, #12226, #12241, #12331, #12428, #12444, #12445 | condizione ridondante × 13; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11703, #11704, #11811, #11871, #11885, #11945, #12131 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11706, #11829, #11831, #11843, #11859, #11862, #11863, #11864, #12045, #12285, #12342, #12344, #12429, #12484, #12492, #12494, #12495 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11709 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11707, #11708, #11713, #12005 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11710, #11711, #12003, #12004, #12312, #12419 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #11738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173, #12174 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11717 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11719, #11720 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721, #11747, #11749, #11750, #11751, #11933, #12135, #12148 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11722 `Ca <- (Al<=0.3, K<=0.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11725, #12367, #12368, #12397 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11726, #11727, #11737, #11742, #12142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11730 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.9, Type<=2) [RHS<=3]` | #11732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11735 `Ca <- (Al<=0.6, K<=0.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12140 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11921, #11928, #12137, #12147 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11745 `Ca <- (Al<=0.2, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11746, #12389, #12452 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11917, #11932 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #11761, #11920, #12381, #12451, #12462, #12463 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11948, #12176, #12385 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11767 `Ca <- (Ba<=1, K<=1.2, Mg<=0, Na<=1.2, Si<=1.1) [RHS<=3]` | #12086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12431 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #11769, #11810, #11812, #11813, #11823, #11841, #11848, #11895, #12095, #12327, #12328, #12329, #12330, #12333, #12372 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11774, #11776, #11832, #11868, #12293, #12345, #12349 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12023 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #11775, #12100 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12474 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #11781, #12048 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11783 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11784 `Ca <- (Al<=1.2, ID<=2, Mg<=1, Na<=1.2) [RHS<=3]` | #12056 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11785, #12402, #12404, #12481 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #11787, #11789, #12011, #12111 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #11797, #11803, #12405, #12418, #12421, #12423 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11800 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #12182, #12411, #12415 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11801 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #12183, #12416, #12417 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #11805, #12187, #12410, #12420 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12466 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11819, #11844, #11901, #11970, #11977, #12093, #12150, #12197, #12355, #12363, #12364, #12365, #12384, #12439 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 3 | #11966 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #11814, #11815, #11821, #11894, #11898, #11899, #11903, #11904, #11907, #11968, #11972, #11975, #12155, #12193, #12205, #12242, #12255, #12263, #12332, #12335, #12434, #12437, #12446 | condizione ridondante × 20; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11816, #11897, #11902, #11906, #11978, #11981, #11992, #12191, #12245, #12247, #12262, #12336, #12373, #12436, #12440, #12483 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12225 `Ca <- (K<=0.2, Mg<=1.2, Na<=1, Type<=2) [RHS<=3]` | #11817, #11866, #11878, #12219, #12243, #12251, #12252, #12271, #12295, #12485 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12493 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Si<=0.6, Type<=3) [RHS<=3]` | #11820, #11824, #12094, #12192, #12201 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #12283 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=1) [RHS<=3]` | #11825, #12224, #12250, #12265 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12430 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #11827, #11828, #11851, #11877, #12043, #12044, #12151, #12153, #12154, #12156, #12195, #12196, #12200, #12341 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #11840, #11858, #11870, #12107, #12340, #12346 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #11990 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11837, #11961, #11965, #12105, #12347 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12084 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=1.2, Si<=1) [RHS<=3]` | #11838, #12092 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12025 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #11839, #12020, #12106, #12278 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12294 `Ca <- (K<=1.2, Mg<=1, Na<=0.1, Si<=1.2) [RHS<=3]` | #11846, #12101, #12394 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11873, #12007, #12303 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12313 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=3]` | #11874, #11875, #12165, #12310, #12321, #12326 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #12216, #12280, #12296, #12491 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11973, #12441, #12442, #12443, #12490 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12388 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #11889, #12203 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #11910, #11911, #11915, #12169, #12249, #12257, #12258, #12259, #12261 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #11896 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #12244, #12254, #12334, #12486 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12090, #12438 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11908, #12097, #12103, #12253, #12270, #12281 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #11913, #12047, #12202, #12218, #12260, #12435, #12447 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12035 `Ca <- (Al<=0.3, Mg<=1, Na<=0.1) [RHS<=3]` | #11918, #11958 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12175 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #11924, #12356, #12453 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11935 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12269 `Ca <- (K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11943, #11947 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #12062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11957 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #12403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11991 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11963, #11983 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11979 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #12221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11988, #12206, #12354, #12449, #12458, #12460, #12461 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #12088, #12089, #12264, #12448 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11999 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #12001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12315 `Ca <- (ID<=12, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=3]` | #12012, #12159, #12311, #12322 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #12087 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12032 `Ca <- (Na<=0.4, Si<=0.2, Type<=0) [RHS<=3]` | #12141 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #12059, #12064, #12325 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12060 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #12061, #12164 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12063 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #12478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12422 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12082 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12215 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Type<=1) [RHS<=3]` | #12083, #12085, #12277 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12214 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #12109, #12236, #12409 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12112 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12114, #12167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12118 `Ca <- (Al<=0.4, K<=0, Na<=0.4, Si<=0.9) [RHS<=3]` | #12116, #12122, #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12119 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #12498 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12162, #12163, #12308, #12319, #12320, #12414 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 3 | #12391 `Ca <- (Mg<=1.2, Na<=0.4, Si<=1, Type<=0) [RHS<=3]` | #12350, #12369 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12502, #12579, #12580, #12581, #12582, #12595, #12602, #12695, #12766, #12782, #12817, #12948, #13225, #13306, #13539, #13801 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #12509, #12512, #12513, #12643, #12796, #13261, #13262, #13602, #13606, #13607, #13610, #13718, #13958, #13965, #14015, #14016, #14021, #14024 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12501 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #12847, #13265, #13962, #14019, #14022, #14023 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #13362, #13721 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13639 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #12820, #12853, #12854, #13102, #13876, #13961 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12506, #12510, #12640, #12642, #13968, #14017 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #12630, #13649, #13869, #13871 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12508, #12562, #12628, #12629, #12638, #12646, #12652, #12840, #12841, #13108, #13109, #13110, #13605, #13615, #13648, #13686, #13690, #13713, #13743, #13754, #13872, #13972, #13973 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #13970 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #12511 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12793 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #12515 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12516, #12677, #12953 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527, #13545 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12818, #12831, #12834, #13285, #13286, #13296, #13888, #13983, #14065 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12519, #12590, #12592, #12593, #12824 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #12811, #13560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12809 `Ca <- (Al<=0.5, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=2]` | #12523 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12524, #13303 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12835, #12838, #13304, #13942, #13982, #14062, #14063 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12526, #13696, #13945 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12529 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #12528, #13203, #13389, #13464 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #12535, #13201, #13460, #13925, #14003 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12532, #12705, #12734, #12735, #12736, #12737, #12753, #12757, #13035, #13036, #13491, #13492, #13493, #13518, #13635, #13865 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14040 `Ca <- (Al<=0, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12533, #12614, #12621, #12622, #12917, #12957, #13317, #13517, #13528, #13666, #13898 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #12534, #12538, #12567, #12710, #12726, #12745, #12746, #12904, #12930, #13004, #13213, #13277, #13320, #13379, #13388, #13401, #13421, #13520, #13638, #13903, #14043 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12536 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #12690, #13219, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #13472, #14026 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #12543, #13946 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12542 `Ca <- (Ba<=1, ID<=12, Mg<=0, Si<=0.3) [RHS<=2]` | #12842, #12843 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #12547, #13541, #13981 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12548, #12549, #12836 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12550 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.2, Si<=0.1) [RHS<=2]` | #12552, #12573, #12574, #13236 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12551, #12845, #13949 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13682 `Ca <- (Al<=1.2, ID<=12, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #12553, #12589, #13741 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13436 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #12554, #13437, #13448, #13687, #13744 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #12555, #12588, #12823, #13689, #13691, #13692, #13745, #13747, #13890, #13891 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12814 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=2]` | #12556, #12644, #13283, #13625, #13657, #13815 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12557 `Ca <- (ID<=12, K<=1.1, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #12558, #12647, #13658, #13694, #13699, #13750, #13807 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12559 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #13289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12560, #12561, #13280, #13290, #13693 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #12563, #12564, #13701, #13702, #13703, #13704, #13706, #13712, #13746, #13753, #13812 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13555 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #12565, #13544 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12566, #13546, #13695, #13697, #13700, #13808 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12570, #12571, #12760, #12781, #12829, #12863 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #12572, #12780, #12787, #12788, #13086, #13094, #13312, #13586, #13770, #13781, #14078, #14079, #14080 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14054 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #12575, #12577, #12578, #13066, #13254 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #13246, #13561, #13619 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13685 `Ca <- (Al<=0.7, ID<=12, K<=1.1, Mg<=0.3, Na<=1) [RHS<=2]` | #12585, #12587, #12825, #12827, #12828, #13889 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13281 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.2, Si<=1.2) [RHS<=2]` | #12586, #12826, #13288, #13709 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #12591, #12807, #13708, #13711, #13810 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12594 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #13234, #13420 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12596 `Ca <- (Al<=0, K<=1.2, Na<=0.2, Type<=0) [RHS<=2]` | #12777 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12601, #12627, #12762, #12767, #13206, #13226, #13351, #13566, #13582, #13585, #13622, #13623, #13737, #13880, #13904, #14056 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #12604 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #12606, #12833, #12846, #12865, #13604, #13659, #13909 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #13284, #13910 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12611 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.2) [RHS<=2]` | #13590, #13597, #13991 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12612, #12668, #12669, #12867, #12869, #12883, #12893, #12894, #12918, #13022, #13138, #13139, #13140, #13141, #13147, #13463, #13473, #13512, #13521, #13591, #13837 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13245 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #12613, #12615, #12620, #12623, #12692, #12701, #12750, #12868, #12928, #12931, #12932, #12967, #12969, #12970, #13079, #13096, #13143, #13165, #13180, #13181, #13268, #13371, #13374, #13385, #13422, #13427, #13505, #13506, #13527, #13578, #13594, #13596, #13668, #13669, #13671, #13677, #13799, #13956, #13986 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #12680, #12712, #12873, #12887, #13142, #13144, #13496, #13665, #13679, #14074 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #12617, #13250, #13524 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #12911, #12960, #12984, #13156, #13485, #13588, #13662, #13822 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #12625, #13423, #13531, #13957 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13875 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #12631, #12632, #12633, #13339, #13342, #13877 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12634, #12636, #12645, #12650, #13870, #14020 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13103 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #12635, #12637, #12648, #13107, #13260 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13885 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13608 `Ca <- (Al<=0, ID<=12, K<=0.1, Na<=1.1) [RHS<=2]` | #12641 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12649 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Na<=0.5, Si<=0.5) [RHS<=2]` | #13263, #13264 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13104, #13105 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13616 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #12653 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12912 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12655, #12913, #13051, #13127 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13503 `Ca <- (Al<=0.7, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=2]` | #12656, #12664, #12731, #12732, #12733, #12739, #12743, #12749, #13031, #13038, #13050, #13055, #13056, #13456, #13490, #13495, #13500, #13501, #13504, #13508, #13817, #13853, #13856, #13857 | sbilanciata × 13; condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12900 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #12657, #12658, #12666, #12667, #12674, #12675, #12902, #12903, #13034, #13043, #13121, #13123, #13157, #13171, #13172, #13174, #13175, #13488, #13818, #13819 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13824 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=1.2, Si<=0.7, Type<=4) [RHS<=2]` | #12659, #12660, #13047, #13825, #13826 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #12661, #12662, #12663, #12665, #12703, #12725, #13028, #13058, #13062, #13402, #13404, #13462, #13820, #13839, #13861 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13530 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12670, #12881, #13136, #13238, #13477, #13516, #13845 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13243 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #12671, #13239, #13470, #13483, #13848 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12672, #13046, #13049, #13060 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12673, #12698, #12702, #12742, #12748, #13025, #13041, #13487, #13507 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13895 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #12676, #12707, #12954, #12977, #12978, #13077, #13198, #13728, #13787 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12678 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #12699, #13849, #13850, #13855, #13862, #13867 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12679, #12687, #12724, #12856, #13396, #13479 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13932 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12685, #12693, #12700, #12971, #12972, #12989, #13196, #13987, #14082 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13378 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #12682, #13205, #13207, #13208, #13519, #13630, #13632, #13831, #13832, #13916, #13917, #13919, #13920, #13922, #13996, #13998 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12684, #12716, #12730, #13019, #13513, #13833, #13834 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13907 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=2]` | #12689, #12727, #13006, #13212, #13221, #13222, #13325, #13397, #13637, #13785, #13792, #13908 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12691 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #12711, #12899, #12942, #13134, #13393, #13394, #13843, #13859, #13860 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13001, #13083, #13931, #13985 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12697, #12996, #13090, #13095 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12706, #12722, #12754, #13629, #13633, #13765, #13767, #13858, #14006 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12708, #12755, #12890, #12910, #12935, #13125, #13126, #13128, #13133, #13159, #13200, #13510, #13842, #13927, #14002 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #13218 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #12709, #13209, #13628 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13274 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #12713, #13054, #13064, #13275, #13913 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12728 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #12714, #12747, #13037, #13052, #13053 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12715, #12729, #12738, #12756, #13017, #13018, #13059, #13202, #13398, #13399, #13403, #13484, #13509, #13514, #13923, #13924, #13997 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #13989 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #12717, #13020 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12718 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12723 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12719, #12877, #12921, #12926, #12933, #13169, #13395, #13475 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #12720, #12880, #12885, #13137, #13164, #13478, #13846, #13852 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #14039 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #12995, #14047 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016, #13994 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #12892, #12923, #12940, #12941, #12943, #12944, #13014, #13015, #13057, #13170, #13176, #13187, #13188, #13499, #13502 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12751, #13273 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13326 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12752, #12961, #12992, #12993, #12994, #13211, #13380, #13381, #13391, #13900, #14004 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12758 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12866, #13624 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12761, #12772, #12864, #13564, #13569, #13570, #14071, #14077 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12779 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #12784, #12861, #13589 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13315 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12783 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13251 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #12785, #13572 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13587 `Ca <- (K<=0, Na<=1.2, Si<=0.5, Type<=0) [RHS<=2]` | #12789 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #12791, #13106, #13347, #13577, #13603 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12792 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=1) [RHS<=2]` | #13279 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12794 `Ca <- (Al<=0.7, ID<=12, Mg<=0, Na<=0.4) [RHS<=2]` | #13892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #12821, #12848, #12849, #12850, #13282, #13429, #13430, #13641, #13683, #13955, #13974, #14092, #14093 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #13301, #13431, #13536, #13684, #13739 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13612 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #12804, #14018 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13707, #13809 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #12808, #13710, #13715, #13716, #13811, #13814 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12819 `Ca <- (ID<=4, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #13650, #13654, #13660 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12830 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12832, #14095 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12837, #12839, #13287, #14064 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #12851, #13361, #13611, #13647, #13960 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12857, #13204, #13216, #13451, #13452, #13454, #13465, #13466, #14011 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13007, #13009 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008, #13027, #13844 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12862 `Ca <- (Al<=1.1, K<=0, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #13010, #13011, #13592, #13599 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12872 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #12870, #12897, #12915, #12916, #12924, #12925, #13012, #13023, #13042, #13129, #13131, #13146, #13182, #13183, #13184, #13185, #13186, #13663, #13835, #13838, #14067, #14072 | condizione ridondante × 13; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13000, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985, #13024, #13048, #13840, #13866 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13474 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #12876, #13497 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13476 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #12878, #12888, #12889, #13135, #13457, #13515 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #12882, #12937, #13480, #13482 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13481, #13847 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12886 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #13145 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #12891, #12927, #12929, #12963, #12968, #13005, #13231, #13242, #13667, #13672, #14041 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13418 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0) [RHS<=2]` | #12898, #13511, #14038, #14046 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030, #13851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12908 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #12905, #12906, #12907, #12909, #12938, #13013, #13120, #13124, #13189, #13863 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #12919, #13044, #13167, #13220, #13921, #14009 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045, #14010 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12936, #14091 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #12939, #13271, #13321, #13993 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #13786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12946, #14031, #14044 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12952, #13363, #13796, #13887, #14057 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13081 `Ca <- (K<=0.5, Mg<=1.2, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #12955, #12959, #13082, #13084, #13087, #13119 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12956, #12983 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13248 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13237, #13934 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13902 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #12964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13195, #13425, #13426, #13937, #13939, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13088 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #12975, #13073, #13075, #13076, #13085, #13089, #13092, #13093, #13098, #13114, #13116, #13117, #13118, #13152, #13154, #13160, #13161, #13162, #13163, #13177, #13191, #13192, #13390, #13400 | condizione ridondante × 15; sbilanciata × 9 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13149, #13150, #13151, #13153, #13158, #13178, #13179, #13821 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12988 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12987 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #12990, #13091, #13097, #13734, #13775, #13789 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #12991, #13755, #13773, #13774, #13791 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13798 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080, #13794, #14027 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595, #13674 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13122 `Ca <- (Al<=1.2, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #13033, #13040, #13173 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13771 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.1, Na<=0.6, Type<=1) [RHS<=2]` | #13061, #13063 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13065, #13069, #13071, #13255, #13256, #13406, #13533, #14051 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13355, #13874, #13959 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13074 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #13115 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #13099, #13190, #13733, #13778, #13790 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13100, #13882 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13340 `Ca <- (Al<=0.7, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13101, #13348, #13349 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13494 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13132, #13841 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #13148, #13214, #13756, #13768, #13783, #13992 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13899 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #13155, #13769 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #13166, #14070 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #13168, #13324, #13760, #13761, #13854, #13926, #14008 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13197 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #13471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13199 `Ca <- (Al<=0.7, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #13210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13631, #13634, #13636, #13784, #13911, #13914, #13918, #13995, #14005, #14007 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13217, #13459, #13461, #13901, #14012, #14032 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13416 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13247, #13933, #14090 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13253, #13532, #14050 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13276, #13331, #14013 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13272, #13759, #13766, #13915, #13999, #14000 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13278, #13428 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13726 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #13294, #13367, #13535, #13724, #13738, #13979, #13980, #14094 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13295 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #13534, #13681 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #13300, #13537 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13298 `Ca <- (Ba<=0, ID<=10, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13299, #13557, #13748, #13749 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13439 `Ca <- (ID<=10, K<=1.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13310 `Ca <- (Al<=0, K<=0, Si<=1.2, Type<=0) [RHS<=2]` | #13565, #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13316 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13329, #13912, #14001 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13334, #13757, #13758, #13762, #13772, #13777 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13950 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.1) [RHS<=2]` | #13341, #13343 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #13353, #14052 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13356 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #13357, #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #14060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13366 `Ca <- (Al<=0.1, ID<=9, Na<=0.1, Si<=0.7) [RHS<=2]` | #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13652 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #13410, #13653, #13655, #13656 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13873 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13435 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #13883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13714, #13813 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #13445, #13446, #13698, #13705 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13453 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13526 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #13458, #13793, #14025 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13468 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.3) [RHS<=2]` | #13678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469, #13498, #14028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13549 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=2]` | #13540, #13543, #13558, #13742, #13752 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13551 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13547, #13553, #13751 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13552 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=1) [RHS<=2]` | #13556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13574 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #13990 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13675 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #13593, #13598, #13676 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13601, #13673, #13680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13795 `Ca <- (K<=1, Mg<=1.2, Na<=0.5, Si<=0) [RHS<=2]` | #13661, #13670, #13800, #13936, #14045, #14066, #14088, #14089 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13763, #13779, #13780, #13782 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13736, #13776, #13788, #13906 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13905 `Ca <- (Al<=0, Mg<=1, Na<=1.2, Type<=0) [RHS<=2]` | #13764 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13827 `Ca <- (Al<=1, Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #13823, #13828, #13829, #13830 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14096 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #14098, #14148, #14154, #14206, #14236, #14237, #14268, #14272, #14273, #14274, #14275, #14288, #14307, #14320, #14364, #14395, #14457, #14471, #14474, #14493, #14496, #14512, #14536, #14594, #14605, #14849, #14880, #15029, #15085, #15090, #15092, #15096, #15098, #15136, #15139, #15144, #15145, #15147, #15184, #15198, #15209, #15251, #15268, #15272, #15283, #15287, #15296, #15305, #15311, #15313, #15337, #15350, #15448, #15458, #15492, #15497, #15513, #15580, #15588, #15596, #15597, #15598, #15666, #15668, #15671, #15681, #15851 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #15766 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #14099, #14375 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14100, #14191, #14202, #14203, #14281, #14369, #14378, #14406, #14554, #14555, #14647, #14654, #14671, #14672, #14695, #14709, #15180, #15229, #15545, #15550, #15551, #15552, #15602, #15614, #15615, #15767, #15773 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14710, #15604, #15613, #15616, #15687, #15738, #15739 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15298 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #14105, #14365, #14399, #15299, #15771 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14108, #14113, #14308 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14144, #14309, #14628, #14635, #15542 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14110, #14205, #14310, #14314, #14503, #14629, #14644 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14111, #14502, #14535, #15242, #15599 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14112, #14125, #15301 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14114, #14267, #14269, #14397, #14500, #15239, #15274, #15520, #15781 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14115 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14179, #14243, #14247, #14501, #14614, #14677 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14311, #14646, #14674, #14681 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14117 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14118, #14139, #14194, #14287, #14289, #14292, #14300, #14301, #14313, #14521, #14579, #14585, #14586, #14593, #14616, #14622, #14627, #14639, #14640, #14641, #15186, #15197, #15204, #15226, #15547, #15678, #15693 | condizione ridondante × 27 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #15191, #15249, #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14121 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14524 `Ca <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=1]` | #14123, #14126, #14178, #14215, #14376, #14528, #14557, #14569, #14667, #14676, #15302, #15427, #15544, #15546, #15553, #15765 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14290, #14315, #14625, #15194, #15252 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14128 `Ca <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #14624 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #14129, #14137, #14138, #14318, #14319, #14568, #14596, #14663, #14665, #15241, #15248 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #14130 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14132, #14141, #14302, #14497, #14578, #14587, #14595, #14623, #14636, #14643, #14704, #15234, #15682 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14276 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #14133, #14531, #15187, #15254, #15343, #15434 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14532 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #14134, #14198, #14448, #14877, #15089, #15097, #15193, #15232, #15236, #15559, #15563, #15600, #15828, #15844 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14316, #14317, #15240 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14136 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14224, #14592, #15185, #15255, #15273 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14140 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14147, #14149, #14226, #14233, #15262, #15271 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15300 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14143, #14388, #14393, #15174, #15190, #15277, #15279, #15306, #15312 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14145 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14167, #14260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15192 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14150, #14583, #14598, #15223, #15269 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14151 `Ca <- (Al<=0.2, ID<=8, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1]` | #14278, #14588, #14645 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14152 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #14898, #14921, #15377, #15393, #15706, #15815, #15816 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15371, #15392, #15415, #15620, #15814, #15836 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14156 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #15135 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #14697 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14165, #14212, #14252, #14253, #14254, #15243, #15686, #15691 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #14166, #14510, #15510, #15511, #15722, #15729, #15732, #15733, #15736, #15737 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14168 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Si<=0.2) [RHS<=1]` | #15267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14657 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14169, #14170, #14171, #14174, #14659, #14660, #14661, #14662, #14713 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15245 `Ca <- (Ba<=0, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14172, #14173, #14188, #14217, #14245 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14714, #14715, #14721, #15507, #15508, #15605, #15607, #15610 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #14698, #14699, #15757 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14183, #14190, #14271, #15253, #15270, #15428, #15521, #15754, #15755 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14241, #14244, #15265 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14240, #14242, #14249 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14189, #14208, #14210, #14211, #14213, #14214, #14216 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14192 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #15554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15183 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14193, #14298, #14576 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #14589, #14602, #15195, #15347, #15560 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #14196, #14197, #15176, #15182, #15199, #15220, #15340, #15341, #15342 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14199, #14297, #14606, #14637, #15188, #15189, #15558, #15561 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15345, #15601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14201 `Ca <- (ID<=3, K<=1.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1]` | #15564, #15565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15166 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.9) [RHS<=1]` | #14204, #15167, #15168, #15171, #15321, #15322, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14218 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15335 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14222, #14229, #15256, #15431, #15432, #15433, #15436, #15501, #15577 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15257 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=1]` | #14223, #14238, #14257, #14517 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15752 `Ca <- (Ba<=0, ID<=12, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #14225, #14230, #14231, #14239, #14259, #14513, #14519, #15509, #15512 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15258 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14235, #14499 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15295 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #14228, #14405, #14505, #15259 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15261 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14232, #14256, #14507, #14511, #14516, #15748, #15756 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15263 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14234, #14255, #14258, #14509, #15264, #15266, #15750 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14248 `Ca <- (Al<=0.6, Ba<=0, ID<=11, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #14498, #14514 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15443 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #14262, #14339, #14412, #14475, #14476, #14482, #14490, #14735, #14739, #14743, #14888, #14890, #14893, #15463, #15465 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #14263 `Ca <- (Al<=0.3, Ba<=0, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #14415 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15447 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #14264, #14266, #14487, #15590 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14321 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #14265, #14357, #14470, #14481, #14489, #14491, #15291 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15205 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14277, #14295, #14299, #14597, #15330, #15909 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14279, #14280, #14599, #14600, #15225, #15325 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14282, #14283, #14284, #14285, #14716, #14717, #14718, #14719, #14720, #15720, #15907, #15908, #15914 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #15173 `Ca <- (ID<=10, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=1]` | #14286, #14559, #15177, #15674 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #14291, #14294, #14570, #14601, #14619, #15218, #15328 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14293, #14304, #14305 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14323 `Ca <- (ID<=8, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14679, #14687 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14324 `Ca <- (ID<=7, K<=1.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14328, #14692, #15697 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14329 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #14703, #15349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14332 `Ca <- (Al<=0, Ba<=1, K<=1.2, Mg<=0.2, Si<=0.7) [RHS<=1]` | #14343, #14344, #15471, #15473, #15868 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15148 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #14334, #14358, #14766, #14774, #14775, #14777, #14791, #14839, #14895, #14919, #14979, #14980, #14985, #15033, #15060, #15061, #15367, #15372, #15382, #15419, #15475, #15635, #15653, #15821 | condizione ridondante × 23; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15589 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #14336, #14355, #14746, #14748, #14767, #15466, #15467, #15592, #15842, #15859 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14338 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14963, #15406, #15407 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14340, #14349, #14426, #14436, #14440, #14897, #14918, #14935, #15474, #15476, #15477, #15482, #15700, #15702, #15794 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14341, #14350, #14747, #14765, #14797, #14827, #14833, #15863 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15354 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #14345, #14361, #14776, #14786, #15062, #15487, #15488, #15527, #15866 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14346, #14356, #14363, #15379, #15472, #15800 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14351 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14443, #14794 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14758 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14763, #14906, #15038 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14354 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14442, #14760, #14907, #15040 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15161 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #14359, #14773, #14841, #14846, #14863, #14872, #15362, #15364, #15375, #15533, #15831, #15901 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14772, #15117, #15389, #15541, #15656, #15895 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #14371, #14384, #14386, #14394, #14553, #14556, #14652, #14655, #14705, #15172, #15227, #15231, #15548, #15549, #15603, #15713, #15791 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14374 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14379, #14380, #14558, #15230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14377 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=1]` | #14407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15310 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #14389 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15315 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14391 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15778 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #14392, #15785 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15758 `Ca <- (Al<=0.1, ID<=3, K<=1.2, Si<=0.9) [RHS<=1]` | #14398, #15515 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14527 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14403, #14504, #14584, #14604, #14784, #14879, #14916, #15015, #15016, #15021, #15304, #15314, #15338, #15352, #15670, #15672, #15850 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #14685 `Ca <- (Al<=0.8, ID<=4, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14404, #14693 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15782 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #14408, #14409, #14410, #14411, #15576, #15787, #15788, #15912 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414, #14896, #14939, #14975, #15366, #15384, #15618 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14924, #14958 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14768 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #14417, #14441, #14905, #14925, #14970, #14973 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14835 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #14418, #14912, #14929, #14931, #14942 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14419, #14932, #15479 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14420 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.2, Type<=1) [RHS<=1]` | #14421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14422, #14427, #14429, #14956, #14962, #14977 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14435 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #14423, #14431, #14433, #14434 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14751 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.2, Na<=0.1, Si<=0.4) [RHS<=1]` | #14424, #14425, #14945, #14949, #14968, #15804 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14781 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14437, #14741, #14867, #14884, #14976, #15031, #15065, #15622, #15809 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15378 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=1]` | #14438, #14439, #14910, #14989, #15380, #15481, #15705, #15811 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14753, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15861 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14445, #14446, #14982, #15066, #15390 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14967, #14988, #14990, #15376, #15385, #15469, #15478, #15486, #15645 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14856 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14450, #14854, #14878 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15538, #15633, #15648, #15649, #15875, #15886 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #14999, #15024 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #14459 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14460 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=1]` | #15464, #15491 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14461 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #15797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14462, #14727, #14734, #14742, #14820, #14821, #14822, #14943, #15083, #15084, #15383, #15417, #15813 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #15317 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #14466 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14478 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #15699, #15701, #15793 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14479, #14995, #14998, #15006, #15027, #15122, #15570, #15571, #15579, #15881, #15882, #15902, #15904 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14483, #14737, #14745, #14828, #15159, #15320, #15444, #15862 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15138 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #14494, #15140, #15290, #15446 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14508 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15749 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15685 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #14515, #15689 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14529 `Ca <- (Al<=0, ID<=12, Mg<=0.9, Na<=0.3) [RHS<=1]` | #14668, #15425, #15517 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15309, #15438, #15669, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15505 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14537, #14539, #14669, #14706, #14722, #14723, #14724, #15222, #15334, #15348, #15562, #15663, #15772, #15910, #15911, #15913 | condizione ridondante × 12; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14540 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #14725, #14726, #15915 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14542, #14544, #14545, #14562, #14682 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14547 `Ca <- (ID<=7, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15201 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14548, #15179, #15203, #15211, #15224 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14549 `Ca <- (ID<=5, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14686, #15574 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14550 `Ca <- (ID<=3, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14607 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14552, #14580 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15543 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14561 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14563, #14564, #14565, #14566, #14567, #14631, #14648, #14701, #14702, #15606 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #14574, #14581, #14582, #14615, #14617, #15721 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14573 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14626, #15327 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14575, #14621 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14590, #15233 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14691 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14608, #14612, #14689, #15609, #15612 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14690 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14609, #14613, #14630, #14632, #14700 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14620 `Ca <- (Al<=1.2, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #14610, #15611, #15719 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14684 `Ca <- (Al<=0.7, ID<=4, K<=1.2, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14611, #15212 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14618, #15219 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14634 `Ca <- (Al<=0.3, ID<=5, K<=1.2, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14633, #15163 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15228 `Ca <- (ID<=7, K<=1.2, Mg<=0, Na<=1.2, Si<=0.3) [RHS<=1]` | #14638, #15556 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14664 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=1]` | #14666, #14696, #15202, #15215 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15104, #15111 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793, #15409 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #14729, #14840, #14843, #14845, #15116, #15418, #15421, #15655 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788, #15865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14733 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14971, #15790 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14887 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14740 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14764, #14770, #14771, #14790, #14798, #14826, #14832, #14834, #15075, #15118, #15119, #15402, #15644, #15657, #15896 | condizione ridondante × 16 |
| RHS=Ca, soglia 1 | #14783 `Ca <- (Al<=0.2, K<=0.5, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14779, #14780, #14913, #14920, #15063, #15064, #15067, #15386, #15468, #15470, #15636 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #14756, #14928, #15039 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14844, #14904, #15894 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14830, #15480 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15900 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #14761, #14815, #15891, #15905 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #14946, #15404 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14903 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14801 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14806, #15405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15149 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14802, #14803, #14812, #14814, #14831 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14807 `Ca <- (Al<=0.7, K<=1.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14813 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14809, #15408 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14811, #14987 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #14842, #15399, #15640 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14817 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14818 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.4, Si<=0.5) [RHS<=1]` | #14940 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14829 `Ca <- (Al<=1.2, K<=0, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #14886 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14851 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #14866, #14868, #14885, #14937, #15397, #15639, #15817 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15695 `Ca <- (Al<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1]` | #14852, #14857, #15043, #15047, #15051, #15530, #15531, #15625, #15628, #15871, #15878 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #15825 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14855 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15867 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #14873, #15124, #15528 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14881 `Ca <- (Al<=0.3, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #15053, #15630 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14889 `Ca <- (Al<=0.9, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #14901, #14974 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #14902, #15484 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14908 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14923, #14934 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15381 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Na<=0.8, Si<=0.1) [RHS<=1]` | #14914, #15387, #15388, #15414 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15807 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14933, #14955, #14964 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14936 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=1]` | #14944, #14951, #14957, #14961, #14978 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14950, #14954 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14952 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15483 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15489 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #14984, #14986, #15490 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14992 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=1.2, Si<=0.2) [RHS<=1]` | #15244, #15422 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14993 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14994, #15030, #15423 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14996 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #14997, #15005 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15000 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #15583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15001 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15102, #15106, #15110, #15120, #15121 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15128 `Ca <- (K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15003 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15057, #15059, #15086, #15087 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15899 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15013 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #15023, #15109 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15080, #15100, #15101, #15105 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15664 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15028, #15665 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15036 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15035, #15052 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15873 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15037, #15903 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15883 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #15041, #15044, #15045, #15046, #15048, #15049, #15073, #15529, #15535, #15536, #15537, #15540, #15623, #15626, #15627, #15629, #15869, #15870, #15879, #15880, #15884, #15889, #15890 | sbilanciata × 12; condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #15534 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #15042, #15133, #15134, #15585, #15586, #15587, #15624, #15877 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15885 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15050 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15055 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #15054, #15631 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15082 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15058, #15079 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15068, #15091 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15069 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15081 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15071, #15076 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15077 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15095, #15326 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15113 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.1, Na<=1.2, Si<=0.7, Type<=0) [RHS<=1]` | #15078, #15647 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15115 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #15654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15132 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15170 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #15849 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15210 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #15200, #15206 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15288 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #15293, #15452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15454 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15329, #15617 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15361 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #15532 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15368 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15395, #15824 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15426 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15435 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15437, #15500 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15449 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.2) [RHS<=1]` | #15459, #15572, #15662, #15704, #15801, #15818, #15838, #15854 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15581 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #15462, #15906 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #15779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15634, #15646, #15858 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15872 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15539, #15897 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #15751 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15608 `Ca <- (Al<=0.8, Ba<=1, ID<=12, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15619 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.2, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15638 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15680 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #15676, #15684 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15688 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15798 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #15703, #15799 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15709 `Ca <- (Al<=0.4, Mg<=1, Si<=0, Type<=1) [RHS<=1]` | #15843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15723 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #15714, #15718, #15724, #15730, #15740, #15741 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #15728 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6) [RHS<=1]` | #15725, #15726, #15734 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15742 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #15747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15835 `Ca <- (Al<=0.4, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=1]` | #15802 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15916 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #15918, #15936, #15937, #15938, #15940, #15942, #15943, #15946, #15960, #15965, #15966, #15998, #15999, #16000, #16014, #16015, #16018, #16019, #16028, #16088, #16089, #16091, #16092, #16093, #16106, #16121, #16130, #16132, #16133, #16166, #16202, #16205, #16222, #16236, #16246, #16260, #16272, #16279, #16291, #16292, #16293, #16315, #16338, #16359, #16360, #16368, #16395, #16402, #16418, #16424, #16426, #16427, #16445, #16450, #16461, #16462, #16473, #16474, #16476, #16478, #16479, #16484 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #15924 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #15931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16134 `Ca <- (Al<=0, ID<=4, Mg<=0.9, Na<=0.2) [RHS<=0]` | #15925, #15947, #15958, #15961, #15962, #15963, #15964, #15971, #15982, #15989, #16006, #16009, #16178, #16488 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15926 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #15978, #15986, #16233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16125 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #15930, #16139, #16140, #16161, #16172, #16187, #16407, #16413, #16428, #16454 | condizione ridondante × 10 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15985, #16029, #16030, #16090, #16098, #16189, #16387, #16458 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #15956 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15967, #16002, #16050, #16149, #16150, #16155, #16168, #16188, #16190, #16191, #16207, #16209, #16223, #16225, #16237, #16300, #16314, #16432, #16441, #16466, #16468 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 0 | #15979 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=0]` | #16227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16483 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #15980, #16239, #16486 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16046 `Ca <- (Al<=0, ID<=2, K<=1.2, Mg<=0.6, Na<=1.2) [RHS<=0]` | #16230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16127 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #16047, #16056, #16129 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16060 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #16352 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16148, #16228, #16330, #16331, #16332 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16160 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #16153, #16154 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #16162 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #16163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16170 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #16171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16320 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #16326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16383 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #16480, #16494 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #16502 `Ba <- (Fe<=12) [RHS<=3]` | #16496, #16498, #16500, #16501, #16504 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16507, #16545, #16619, #16670, #16779, #16815 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16528 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #16508, #16801 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16845 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #16509, #16547, #16657, #16793 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16519, #16520, #16521, #16523, #16593, #16636, #16644, #16645, #16659, #16662, #16684, #16719, #16746, #16764, #16767, #16769, #16790, #16792, #16798, #16810, #16830, #16851 | condizione ridondante × 18; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16573 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #16522, #16571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16525 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #16643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16679 `Ba <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #16529, #16533, #16599, #16638, #16774, #16826, #16829 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16530, #16602, #16603, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16808 `Ba <- (Al<=1.2, Ca<=3, Mg<=1.2, Na<=0.5) [RHS<=2]` | #16535, #16646, #16754, #16807 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16536 `Ba <- (Ca<=3, Mg<=0.7, Na<=1.2, Si<=1.2) [RHS<=2]` | #16637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16639, #16665, #16713 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16538, #16541, #16550, #16575, #16627, #16642, #16647, #16710, #16749, #16782, #16811 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16544 `Ba <- (Ca<=1, K<=0.7, Na<=1, Si<=0.5) [RHS<=2]` | #16543, #16548 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16582, #16620, #16721, #16724 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16576, #16655 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16653, #16664, #16707, #16709 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16750 `Ba <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=2]` | #16554, #16563, #16607, #16623, #16785 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16589 `Ba <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.7) [RHS<=2]` | #16555, #16621, #16722 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16561 `Ba <- (Al<=0.4, K<=0.8, Na<=1.2, Si<=1.2, Type<=3) [RHS<=2]` | #16560, #16583 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16564, #16570, #16624, #16660, #16661, #16698, #16702, #16772, #16776 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16566 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16728 `Ba <- (K<=1.2, Si<=0.2, Type<=1) [RHS<=2]` | #16569, #16600, #16631, #16700 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16795, #16796, #16802, #16847 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16731 `Ba <- (K<=0.4, Si<=1.2, Type<=1) [RHS<=2]` | #16577, #16601, #16606, #16729, #16819 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708, #16817, #16842 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16672 `Ba <- (Ca<=3, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16605, #16714, #16733, #16818 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16580 `Ba <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=2]` | #16675, #16716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16762 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.2) [RHS<=2]` | #16581, #16632, #16654, #16685, #16689, #16763, #16778 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16630, #16701 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16628, #16697 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592, #16771 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16594, #16633, #16635, #16651, #16705, #16706, #16712, #16752, #16753, #16755, #16781, #16784, #16786, #16787 | condizione ridondante × 14 |
| RHS=Ba, soglia 2 | #16598 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #16678, #16720, #16809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16608 `Ba <- (Al<=1, K<=0.5, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16656, #16788, #16852 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16612 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #16803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16715, #16751 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16618 `Ba <- (K<=0.6, Na<=1.2, Si<=0.5) [RHS<=2]` | #16616, #16841 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16839 `Ba <- (Ca<=3, K<=0.2, Si<=1.2) [RHS<=2]` | #16617, #16730, #16820 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16837 `Ba <- (ID<=12, Na<=1.2, Si<=1.2) [RHS<=2]` | #16663, #16741 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16683, #16691, #16692, #16761 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16693 `Ba <- (Al<=0.2, K<=1.2, Na<=0.7, Si<=0.7) [RHS<=2]` | #16695, #16696 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760, #16797, #16800 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16717 `Ba <- (Ca<=3, Mg<=1.2, Na<=0.2) [RHS<=2]` | #16738, #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16758 `Ba <- (ID<=12, K<=0.1, Na<=1.2) [RHS<=2]` | #16745, #16783, #16821 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16756 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.2) [RHS<=2]` | #16791 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16825 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=2]` | #16805, #16831 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17409, #17427, #17486 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045, #17051 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17464 `Ba <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #16860 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16862 `Ba <- (Al<=1.2, Ca<=1, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=1]` | #17399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #16951, #17053, #17065, #17235, #17240, #17305, #17543 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #17058, #17247, #17546 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #16934, #16968, #17060, #17073, #17250, #17281, #17341, #17395 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16866 `Ba <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #16981 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16867 `Ba <- (Al<=0.6, ID<=12, K<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #16868, #16869 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #16875, #17109, #17153, #17154, #17333, #17422, #17565 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17156, #17332, #17569 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #17294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17285 `Ba <- (Ca<=2, ID<=11, K<=0.7, Na<=0.2) [RHS<=1]` | #16880, #16956, #17059, #17072 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17284 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #16881, #16959, #17245 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16882 `Ba <- (Ca<=1, ID<=12, Mg<=0.7, Na<=0.4) [RHS<=1]` | #16957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16883, #16899, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16887, #17446, #17447, #17448, #17452, #17497, #17516 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17324 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #16885, #16927, #17038, #17040, #17041, #17042, #17301, #17302, #17327, #17420, #17421, #17444, #17449, #17450, #17451, #17458, #17459, #17560 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17325 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #16886, #17029, #17030, #17032, #17043, #17120, #17126, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17159, #17162, #17180, #17181, #17198, #17266, #17300, #17345, #17358, #17368, #17445, #17457, #17465 | condizione ridondante × 28; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17273 `Ba <- (Al<=0.2, ID<=12, K<=0.1, Type<=0) [RHS<=1]` | #16888, #17531 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16889 `Ba <- (Al<=0.1, Ca<=1, K<=0.2, Mg<=0.7, Type<=4) [RHS<=1]` | #16916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17077 `Ba <- (Al<=0.1, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=1]` | #16890 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17078 `Ba <- (Al<=0.1, Ca<=0, K<=0.2, Mg<=0.9) [RHS<=1]` | #16891, #17498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #16892, #17355, #17356, #17415, #17518 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16896 `Ba <- (Al<=0.1, K<=0.3, Na<=1.2, Type<=0) [RHS<=1]` | #17495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16898, #16948, #17453, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #16903, #17552 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16905 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=1]` | #17205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #17004, #17183, #17462 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16907, #16972, #17127, #17160, #17161, #17163, #17165, #17166, #17194, #17196, #17199, #17267, #17359, #17360, #17361, #17362, #17363, #17466, #17472 | condizione ridondante × 19 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #16908, #17017, #17019, #17316 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17209 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=0.9) [RHS<=1]` | #16909, #16914, #17490 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16911 `Ba <- (Al<=0.7, Ca<=1, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17506 `Ba <- (Al<=0.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #16912, #17046, #17507 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16915 `Ba <- (Al<=0.8, Ca<=3, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #17589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16919, #16941, #16943, #17270, #17314, #17315, #17320 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16920 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #17271, #17471 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #16922, #17197, #17269, #17311 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17340, #17384, #17392, #17394 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #16930, #17055, #17255, #17538 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16931, #16933, #16976, #16982 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17541 `Ba <- (Al<=0.6, ID<=10, K<=1.2, Si<=0.9) [RHS<=1]` | #16932, #17539 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17242 `Ba <- (Al<=0.4, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #16935, #17248 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17475 `Ba <- (Ca<=3, ID<=8, K<=0.1) [RHS<=1]` | #16936, #17187, #17221, #17282, #17342, #17410, #17429, #17476, #17532 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17080 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17087, #17100, #17101, #17102, #17581, #17586, #17587, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17003, #17008, #17481, #17553, #17554 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17317 `Ba <- (Al<=1.2, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #16944 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17064, #17231, #17253, #17401, #17511, #17521, #17576 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16952 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #17237, #17544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17068 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.2) [RHS<=1]` | #16953, #17224, #17233 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17069 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.2) [RHS<=1]` | #16954, #17052, #17234, #17303, #17487, #17545 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16955, #16964, #17251, #17550 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17243, #17337 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16962, #17246, #17339, #17528 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16963 `Ba <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #17252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16965, #17298, #17484 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16967 `Ba <- (Al<=0.5, ID<=11, Mg<=1.2, Na<=0.2) [RHS<=1]` | #17230, #17455 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17215 `Ba <- (Al<=0.4, K<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #16973, #17145, #17213, #17318 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17582 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16975, #17580, #17584 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16984 `Ba <- (Al<=0.9, ID<=10, K<=1.2, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16985, #16986, #17191, #17192, #17388 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17530 `Ba <- (Al<=1.2, Ca<=3, ID<=10, K<=0.1) [RHS<=1]` | #16988, #17211 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16990, #17228, #17578 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #16991 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17579 `Ba <- (Ca<=0, ID<=12, Na<=0.6) [RHS<=1]` | #16992, #17056, #17057, #17075, #17259, #17529 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993, #17542 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16994 `Ba <- (Ca<=2, ID<=12, K<=0.4, Si<=0.2) [RHS<=1]` | #17537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16996, #17262, #17479 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #16997, #17249 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #16998, #17256, #17524 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #16999, #17408, #17527, #17551 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17000 `Ba <- (Al<=1.2, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #17001, #17009 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17158 `Ba <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #17005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17011, #17104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17208 `Ba <- (Al<=0.2, Ca<=2, Mg<=1.2, Si<=0.2) [RHS<=1]` | #17012, #17509, #17555, #17567 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #17020, #17044 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17021 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #17184 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #17022, #17135, #17140, #17185, #17381, #17469 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17322 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #17023, #17441 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17520 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #17024, #17169, #17170, #17174, #17182, #17195, #17201, #17373, #17377, #17380, #17474 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #17561 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17025, #17116, #17119, #17179 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17027 `Ba <- (Al<=0.4, Ca<=0, Na<=1.1, Si<=0.8) [RHS<=1]` | #17037, #17121, #17122, #17164, #17176, #17268, #17365, #17367, #17375, #17378, #17379, #17467 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17028 `Ba <- (Al<=0.2, Ca<=0, Na<=1.2, Si<=0.9) [RHS<=1]` | #17031, #17117, #17123, #17124, #17125, #17175, #17177, #17374, #17376 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17562 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #17033, #17035, #17171, #17370, #17439, #17470 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17034 `Ba <- (Al<=0.5, Ca<=0, Na<=1, Si<=0.6) [RHS<=1]` | #17168, #17173, #17202, #17366, #17369, #17371, #17372 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17039 `Ba <- (Al<=0.7, Ca<=0, Na<=0.8, Si<=0.8) [RHS<=1]` | #17118, #17167, #17178, #17364 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17050 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17049 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #17054, #17063, #17150, #17152, #17257, #17306, #17351, #17480 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17061, #17151, #17549 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17264 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #17062 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #17254, #17485 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #17239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17095 `Ba <- (Ca<=0, ID<=12, Si<=0.5) [RHS<=1]` | #17074, #17076, #17096, #17260, #17261, #17477 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17090 `Ba <- (K<=0.4, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17079, #17082, #17084, #17085, #17098, #17114, #17583, #17591 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17091 `Ba <- (K<=1.2, Mg<=1.2, Si<=0, Type<=1) [RHS<=1]` | #17510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17295 `Ba <- (ID<=12, K<=1.2, Si<=0.1) [RHS<=1]` | #17094, #17400 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17108 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17110 `Ba <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1]` | #17136 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17112 `Ba <- (Ca<=1, K<=0.4, Mg<=0.7, Si<=0.9) [RHS<=1]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17142 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17147 `Ba <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #17206, #17214, #17309, #17319, #17440, #17508, #17564 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17155 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #17313, #17334, #17386 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17186 `Ba <- (Ca<=2, ID<=12, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17390, #17393 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17489 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.2) [RHS<=1]` | #17189, #17488, #17535 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17207, #17353, #17442, #17496, #17517 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #17218, #17331 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17219 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #17533 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17272 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17222, #17343 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17225 `Ba <- (Al<=0.4, Ca<=3, ID<=4, Na<=0.6) [RHS<=1]` | #17226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17229 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #17275 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #17357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17577 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17286 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #17547, #17548 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17307 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #17308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17338 `Ba <- (Al<=1.2, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #17396 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17347 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=1]` | #17419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17398 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17383 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #17478 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17391 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17512 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #17523, #17525 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17513 `Ba <- (Ca<=1, ID<=7, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17592 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #17594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17637, #17638, #17659, #17660, #17661, #17662, #17673, #17674, #17675, #17676, #17698, #17699, #17737, #17739, #17790, #17801, #17811, #17812, #17813, #17814, #17878, #17884 | condizione ridondante × 22 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17596, #17597, #17598, #17612, #17672, #17689, #17690, #17692, #17693, #17696, #17734, #17750, #17788, #17805, #17810, #17866, #17868, #17869, #17873, #17883 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #17599 `Ba <- (Al<=0.2, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #17665, #17666, #17670, #17694, #17730, #17731, #17735, #17786, #17856 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 0 | #17601 `Ba <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0]` | #17842 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17715, #17723, #17729, #17779, #17818, #17837, #17840 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17746, #17747, #17755, #17759 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17622 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #17722 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17714, #17757, #17774 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17703 `Ba <- (Al<=0, Ca<=1, ID<=3) [RHS<=0]` | #17663, #17700, #17789, #17802 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17667, #17695, #17732, #17787, #17863 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17668 `Ba <- (Al<=0.3, ID<=9, K<=1.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17733, #17855 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17815 `Ba <- (Al<=0, ID<=12, K<=1.2, Si<=0.5) [RHS<=0]` | #17677, #17701, #17738, #17740, #17791 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17744 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.2) [RHS<=0]` | #17775 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17848 `Ba <- (Al<=0, ID<=12, K<=0.3) [RHS<=0]` | #17792, #17793, #17794, #17799, #17800, #17845, #17846, #17847, #17851, #17880, #17885 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17809, #17843, #17886, #17890 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17871 `Ba <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17898 `Fe <- (Ba<=12) [RHS<=1]` | #17892, #17894, #17895, #17896, #17897, #17900 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #17991 `Fe <- (Al<=0.2, ID<=12, Mg<=1.2) [RHS<=0]` | #17902, #18015, #18016, #18139 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #17903, #17952, #18017, #18028, #18091, #18165 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17906 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #18168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17910 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #17944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17912 `Fe <- (Al<=1.2, Na<=0.3, Si<=0.2) [RHS<=0]` | #17999, #18153 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17913 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #17979, #18034, #18117 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17945 `Fe <- (Al<=0.3, Mg<=1.2, Si<=0.4) [RHS<=0]` | #17914, #17927, #17940, #18043 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #18152 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #17996 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17919 `Fe <- (Mg<=1.2, Si<=0.1, Type<=2) [RHS<=0]` | #17947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18132 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #17920, #17929 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17921, #17925, #17943, #17974, #18005, #18019, #18021, #18041, #18054, #18104 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #17951, #17958, #18047, #18057, #18084, #18085, #18093, #18095, #18127, #18172 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17928 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #17941, #17946 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17930 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #17942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931, #17956, #17957, #17969, #17971, #18049, #18051, #18086, #18103, #18122, #18123, #18124, #18126, #18128, #18143, #18173 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18038 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #17932, #17933, #17937, #17955, #17963, #17965, #17977, #17985, #18006, #18105, #18111, #18116, #18155 | condizione ridondante × 13 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17935, #17986, #18087 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17948, #17988, #18039, #18059, #18069, #18138 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17949, #17968, #18025 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17972, #18046 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #17960, #18014, #18024, #18112, #18144 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #18142 `Fe <- (Al<=0.5, ID<=12, K<=0.7, Si<=0.4) [RHS<=0]` | #17961, #18023 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17978 `Fe <- (Al<=0.5, Na<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #17962, #18022, #18107, #18147 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #18036 `Fe <- (Na<=0, Si<=1.2, Type<=1) [RHS<=0]` | #17967, #17980, #18004 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17970 `Fe <- (Ca<=2, ID<=9, Na<=1.1, Si<=0.5) [RHS<=0]` | #18045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17976, #17987, #18130, #18133, #18134, #18136, #18148, #18149 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18013 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.2, Na<=1.2) [RHS<=0]` | #17989, #18097, #18108 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18072 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #17992, #18030 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18026, #18145 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #17997, #18053 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18001 `Fe <- (Ca<=0, K<=0, Na<=1.2) [RHS<=0]` | #18110, #18154 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18096 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #18101 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18011, #18080 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18063 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #18027, #18163 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18082 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #18032 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18067 `Fe <- (K<=0, Mg<=1.2, Na<=1.2) [RHS<=0]` | #18135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18118, #18120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18089 `Fe <- (Al<=0, Mg<=1.2) [RHS<=0]` | #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18090 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #18140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18119 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #18121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125, #18166 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18157 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #18179 `Type <- (Ca<=12) [RHS<=6]` | #18177, #18178, #18180, #18181, #18182, #18183, #18184 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196, #18199 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18197 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18194 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #18189, #18201 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18195 `Type <- (Ba<=0, Na<=0.1, Si<=0.2) [RHS<=5]` | #18200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18213, #18216, #18220 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18350 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18308 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #18335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18309, #18327, #18352, #18409 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18310 `Type <- (Al<=1.2, ID<=7, Na<=0.5) [RHS<=1]` | #18329, #18331, #18344, #18371, #18431, #18443, #18455 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18330 `Type <- (ID<=8, K<=1.2, Na<=0.3) [RHS<=1]` | #18311, #18345, #18432, #18446 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18340 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #18313, #18328, #18343, #18383, #18404, #18430 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18384 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #18314, #18324, #18332, #18346, #18357, #18434, #18454 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18347, #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18321, #18373 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18396 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394, #18410, #18415, #18426, #18429, #18437, #18439, #18445, #18449 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Type, soglia 1 | #18361 `Type <- (Ca<=1, ID<=9, Na<=0.5, Si<=1.2) [RHS<=1]` | #18339, #18349 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18341 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #18364, #18385, #18406, #18420 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18351, #18381 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18359 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18367, #18438 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424, #18456 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18376 `Type <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18378 `Type <- (Al<=0.4, ID<=12, K<=0, Na<=0.5) [RHS<=1]` | #18393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18412 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #18389 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18392 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18399 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #18402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18417 `Type <- (Al<=0.2, Ca<=2, ID<=8, Na<=0.7) [RHS<=1]` | #18440, #18442 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18425 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18496, #18579, #18610, #18626, #18629, #18634, #18638, #18648, #18656, #18694, #18704, #18712, #18723, #18738 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18630, #18714 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18464 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #18478, #18486, #18504, #18600, #18631, #18715, #18718, #18741 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18633, #18639, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18632 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #18474, #18479, #18489, #18519, #18590, #18601, #18662 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18500, #18597, #18599 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18580, #18726 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18499 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=1.2) [RHS<=0]` | #18581, #18727, #18728 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18740 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18593 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18596, #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18613 `Type <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0]` | #18717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18635 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #18621, #18657, #18701 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18647, #18710, #18731 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18628 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #18739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18650 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #18659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16497 | `Ba <- (Na<=1.2) [RHS<=3]` | 1052 |
| 16504 | `Ba <- (Type<=12) [RHS<=3]` | 1421 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 74.17%; il minimo è 74.17%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 8796 regole riduce il termine quadratico di circa **4.5 volte** ((18747/8796)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5607 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_2/soglia_12/rfd_potate_glass_43_2_soglia_12.csv`
