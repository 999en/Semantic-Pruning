# Potatura semantica delle RFD — glass_107_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_107_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 7870 |
| RFD rimosse | 10877 |
| Riduzione | 58.0% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 7870 |
| Cluster con più di una RFD | 2656 |
| Cluster da una sola RFD | 5214 |
| RFD con donor set vuoto (non fuse) | 3923 |
| Stima del fattore quadratico (iniziali/finali)^2 | 5.67x |

## Lettura del risultato

La riduzione è 58.0% (10877 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2656 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 29 regole; rappresentante scelta: #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11310 | `Ca <- (Ba<=2, K<=0.9, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | 5 | 521 | 1.6890 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 11433 | `Ca <- (K<=0.9, Mg<=1.2, Na<=1, Type<=2) [RHS<=4]` | 4 | 454 | 2.4966 | 0.0802 | sbilanciata (somma distanze 2.4966 contro 1.6556) |
| 11483 | `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | 4 | 549 | 1.6556 | 0.0000 | **rappresentante** |

La regola #11310 ha 5 attributi LHS contro 4 di #11483, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 22 regole; rappresentante scelta: #13501 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12732 | `Ca <- (Ba<=0, K<=0.5, Mg<=1.2, Na<=1, Si<=0.6) [RHS<=2]` | 5 | 241 | 2.4195 | 0.1145 | sbilanciata (somma distanze 2.4195 contro 1.6829) |
| 13488 | `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=2]` | 5 | 205 | 3.4842 | 0.1660 | sbilanciata (somma distanze 3.4842 contro 1.6829) |
| 13495 | `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=2]` | 5 | 227 | 2.1190 | 0.0809 | sbilanciata (somma distanze 2.1190 contro 1.6829) |
| 13501 | `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=2]` | 5 | 235 | 1.6829 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #13501 ha la somma di distanze minima (1.6829). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #13488 (3.4842). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #220 `Na <- (Al<=0.1, ID<=3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #13, #43, #231 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #18, #19, #68, #153, #166, #186, #262, #263 | condizione ridondante × 8 |
| RHS=Na, soglia 1.2 | #145 `Na <- (Ca<=0, ID<=1, K<=0.1) [RHS<=1.2]` | #20, #91, #162, #227, #228, #248 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #222 `Na <- (Al<=0, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1.2]` | #21, #105, #250 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #206, #260, #281 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #130 `Na <- (Ca<=1, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #34, #114, #118, #235 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #41, #47, #56, #113, #244 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #42 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #46, #209, #210, #277 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #97 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #48, #219 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #55, #117 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #57 `Na <- (Ca<=0, ID<=3, K<=0.4, Mg<=1.2, Si<=1) [RHS<=1.2]` | #67, #81 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #58 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #293 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #134 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #64, #116, #246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71, #203 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #79 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #124, #230, #233, #253 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #290 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #94, #256, #258 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #122 `Na <- (ID<=12, K<=0.4, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.2]` | #278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #200 `Na <- (Ca<=2, ID<=2, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #126 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #179, #274, #276 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #141, #282 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #193, #269, #273, #286 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #259, #280 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #267 `Na <- (Al<=0, Ca<=2, Mg<=1, Si<=0.1) [RHS<=1.2]` | #275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #270 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #284, #288, #289 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #354, #399 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #296, #345, #378 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #297 `Na <- (Al<=0.5, ID<=12, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #373 `Na <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.1]` | #299, #355, #356 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #302, #304, #311, #314, #315, #318, #326, #336, #337, #386, #394, #396 | condizione ridondante × 12 |
| RHS=Na, soglia 1.1 | #364 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #307, #375 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #344, #376, #379 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #363 `Na <- (Al<=0.2, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.1]` | #372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #368 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #403 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #404 `Na <- (Al<=0.4, K<=0.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #371, #405 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #377 `Na <- (Al<=0.5, ID<=9, K<=0.3, Si<=0.1) [RHS<=1.1]` | #381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #415, #424, #427, #431, #437, #444, #446, #450, #451 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #430 `Na <- (ID<=7, K<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #417 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #435, #447 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #438 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #441, #442 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #463 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #464, #466, #470, #472, #490, #515, #516 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #494, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #501 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #474, #485, #497 | condizione ridondante × 3 |
| RHS=Na, soglia 0.9 | #484 `Na <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #478, #495 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #551 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #520, #524, #534, #549 | condizione ridondante × 4 |
| RHS=Na, soglia 0.8 | #543 `Na <- (Al<=0, Si<=0, Type<=1) [RHS<=0.8]` | #523, #526, #527, #531, #533, #548, #550, #556, #562 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #568 `Na <- (Al<=0, Ca<=2, K<=0.1, Si<=0) [RHS<=0.7]` | #575, #589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #708 `Mg <- (Al<=0, Ba<=0, K<=0, Si<=1.2, Type<=0) [RHS<=1.2]` | #706, #709, #711, #713, #715, #731, #752, #757, #781, #788, #793, #798, #808 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.2 | #748 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #707, #804 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.2 | #716 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #710, #712, #714, #717, #718, #719, #720, #721, #722, #724, #733, #737, #740, #743, #746, #755, #760, #762, #769, #774, #777, #784, #790, #795, #800, #801, #802, #805 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1.2 | #725 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #723, #726, #727, #728, #730, #735, #738, #741, #744, #747, #756, #765, #771, #776, #780, #786, #792, #797, #807 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #729 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.2]` | #734, #753, #758, #782, #789, #794, #799, #809 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #732 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #736, #739, #742, #745, #754, #759, #761, #763, #770, #775, #779, #785, #791, #796, #806 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #749 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #787 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #766, #767, #768, #773, #778, #783, #803 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.1 | #819 `Mg <- (Al<=0, Na<=0, Type<=2) [RHS<=1.1]` | #810, #815, #822, #825, #826, #827, #828, #838, #844, #847, #848, #849, #850, #852, #856, #862, #871, #879, #887, #889, #890, #903, #907, #913, #914, #915 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #823 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #811, #812, #817, #821, #824, #834, #835, #842, #851, #853, #854, #855, #870, #878, #885, #886, #904, #905 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.1 | #908 `Mg <- (Al<=0, K<=0, Na<=0) [RHS<=1.1]` | #813, #814, #818, #836, #839, #865, #872, #880, #888, #896, #898 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.1 | #816 `Mg <- (ID<=2, Si<=0) [RHS<=1.1]` | #820, #829, #841, #845, #868, #874, #877, #882, #884, #893, #900, #901, #917 | condizione ridondante × 13 |
| RHS=Mg, soglia 1.1 | #832 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #830 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867, #918 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #912 `Mg <- (Al<=1, ID<=4, K<=0.1, Si<=0) [RHS<=1.1]` | #837, #843, #866, #873, #881, #895, #897, #899, #909, #910, #911 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #846 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #869, #875, #883 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860, #906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #876 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #894 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #921, #946, #1009 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #930, #933, #936, #939, #964, #972, #979, #1003, #1012, #1022, #1032, #1046, #1054, #1065, #1077, #1078, #1079, #1080, #1081, #1082, #1083, #1084, #1085, #1086, #1087, #1088, #1089, #1090, #1091, #1092, #1093, #1107, #1108, #1113, #1114, #1116, #1117, #1118, #1119 | condizione ridondante × 39 |
| RHS=Mg, soglia 1 | #929 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=2) [RHS<=1]` | #922, #923, #932, #935, #938, #941, #945, #966, #973, #980, #986, #991, #1006, #1018, #1027, #1042, #1050, #1058, #1072 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 8 |
| RHS=Mg, soglia 1 | #994 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #924, #925, #926, #928, #931, #934, #937, #940, #944, #949, #951, #953, #959, #961, #968, #976, #983, #988, #990, #993, #1007, #1019, #1028, #1043, #1051, #1059, #1074, #1099, #1109 | condizione ridondante × 29 |
| RHS=Mg, soglia 1 | #965 `Mg <- (Al<=0, Ca<=2, K<=0.4, Na<=0.6, Si<=0.1) [RHS<=1]` | #927, #985, #1073, #1101, #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #942 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #947, #950, #952, #955, #960, #963, #971, #978, #984, #989, #992, #1002, #1024, #1041, #1049, #1057, #1071, #1103 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1 | #1096 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #943, #1037, #1063 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #996 `Mg <- (Al<=0, ID<=4, K<=0.2) [RHS<=1]` | #948, #962, #970, #977, #1008, #1020, #1029, #1044, #1052, #1060, #1075 | condizione ridondante × 11 |
| RHS=Mg, soglia 1 | #1030 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #954, #956, #958, #967, #975, #981, #1004, #1016, #1023, #1045, #1053, #1062, #1106, #1120 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #982 `Mg <- (Al<=0, Ba<=0, K<=0, Si<=0.1) [RHS<=1]` | #969, #974, #1010, #1021, #1031, #1068, #1100 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1039 `Mg <- (Al<=0, ID<=4, K<=0.3, Na<=1.2) [RHS<=1]` | #987, #1005, #1017, #1026, #1048, #1056, #1069 | condizione ridondante × 7 |
| RHS=Mg, soglia 1 | #997 `Mg <- (Al<=0.6, Ca<=4, ID<=1, Na<=0.7) [RHS<=1]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1000 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #1011, #1025, #1033, #1047, #1055, #1070, #1105 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1013 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #1015, #1064 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1034 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2) [RHS<=1]` | #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1097 `Mg <- (ID<=1, K<=0, Na<=0.9) [RHS<=1]` | #1038 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1066 `Mg <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1]` | #1115 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1098 `Mg <- (ID<=1, K<=0.5, Na<=0.2) [RHS<=1]` | #1076, #1110 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1131 `Mg <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.9]` | #1121, #1122, #1123, #1124, #1126, #1127, #1129, #1130, #1132, #1133, #1134, #1135, #1136, #1137, #1138, #1139, #1140, #1141, #1142, #1143, #1144, #1145, #1146, #1147, #1148, #1149, #1150, #1151, #1152, #1153, #1154, #1156, #1158, #1161, #1163, #1170, #1172, #1174, #1182, #1183, #1184, #1185, #1186, #1187, #1189, #1190, #1191, #1195, #1196, #1197, #1198, #1199, #1200, #1202, #1208, #1211, #1213, #1221, #1226, #1229, #1231, #1233, #1235, #1237, #1239, #1243, #1245, #1246, #1249, #1252, #1255, #1258, #1261, #1264, #1272, #1275, #1279, #1281, #1283, #1285, #1287, #1320, #1333, #1343, #1346, #1352, #1357, #1362, #1367, #1372, #1377, #1380, #1386, #1388, #1393, #1410, #1417, #1418, #1419, #1428, #1434 | condizione ridondante × 98; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #1289 `Mg <- (Al<=0, Ba<=0, Ca<=2, Si<=0.2, Type<=0) [RHS<=0.9]` | #1125, #1160, #1375 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1128 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #1193 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1194 `Mg <- (Al<=0, Ca<=0, Si<=0) [RHS<=0.9]` | #1155, #1157, #1159, #1162, #1169, #1171, #1173, #1175, #1201, #1203, #1210, #1212, #1214, #1222, #1227, #1230, #1232, #1234, #1236, #1238, #1240, #1244, #1248, #1251, #1254, #1257, #1260, #1263, #1266, #1273, #1278, #1280, #1282, #1284, #1286, #1290, #1332, #1340, #1344, #1347, #1353, #1358, #1363, #1368, #1373, #1378, #1381, #1387, #1392, #1402, #1412, #1422, #1430, #1436 | condizione ridondante × 54 |
| RHS=Mg, soglia 0.9 | #1398 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1164, #1168, #1217, #1319, #1423 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #1300 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1165, #1167, #1178, #1180, #1223, #1315 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #1341 `Mg <- (Al<=0, Ba<=0, Ca<=0, Si<=0.3) [RHS<=0.9]` | #1166, #1225, #1228, #1242, #1247, #1250, #1253, #1256, #1259, #1262, #1265, #1288, #1331, #1374, #1425, #1431 | condizione ridondante × 16 |
| RHS=Mg, soglia 0.9 | #1314 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1176 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1192 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1177, #1334, #1440, #1441 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1216 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1179 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1204 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1206 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1241, #1311, #1335, #1336, #1415 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1219, #1220, #1316, #1317 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1224 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #1276, #1277, #1304, #1401, #1404, #1408 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.9 | #1274 `Mg <- (Al<=0, Ca<=0, K<=0.3, Na<=0.3) [RHS<=0.9]` | #1267, #1268, #1269, #1298, #1302, #1303, #1305, #1306, #1307, #1310, #1322, #1326, #1337, #1342, #1350, #1355, #1360, #1365, #1370, #1390, #1395, #1405, #1406, #1407, #1416, #1427, #1433 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1323 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=1.1) [RHS<=0.9]` | #1291, #1292, #1293, #1294, #1295, #1296, #1297, #1299, #1327, #1328, #1329, #1330, #1338, #1349, #1354, #1359, #1364, #1369, #1389, #1394, #1411, #1426, #1432, #1435 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1321 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1313 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1345 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #1351, #1356, #1361, #1366, #1371, #1376, #1379, #1382, #1391, #1409, #1413, #1414, #1429 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1442 `Mg <- (Al<=0, ID<=12, Na<=0) [RHS<=0.8]` | #1443, #1446, #1447, #1448, #1449, #1450, #1451, #1452, #1453, #1454, #1455, #1456, #1457, #1458, #1459, #1460, #1461, #1464, #1466, #1468, #1469, #1470, #1471, #1472, #1473, #1475, #1476, #1477, #1478, #1479, #1480, #1481, #1482, #1483, #1485, #1486, #1487, #1488, #1490, #1491, #1494, #1496, #1497, #1498, #1499, #1500, #1501, #1502, #1503, #1504, #1505, #1509, #1510, #1513, #1514, #1515, #1517, #1519, #1522, #1523, #1524, #1525, #1526, #1527, #1528, #1529, #1530, #1531, #1532, #1533, #1534, #1535, #1536, #1537, #1538, #1539, #1540, #1541, #1542, #1544, #1545, #1546, #1547, #1548, #1549, #1551, #1552, #1553, #1554, #1555, #1556, #1567, #1568, #1569, #1574, #1576, #1577, #1584, #1586, #1587, #1588, #1589, #1593, #1594, #1597, #1598, #1600, #1601, #1602, #1603, #1604, #1605, #1607, #1608, #1609, #1610, #1611, #1612, #1614, #1615, #1616, #1617, #1618, #1619, #1624, #1625, #1626, #1627, #1636, #1637, #1642, #1644, #1645, #1659, #1661, #1662, #1665 | condizione ridondante × 131; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.8 | #1444 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #1518, #1649 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1463, #1493, #1595 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1462 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #1492 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1465 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1516, #1630 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1467 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1508 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1474 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1512 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.5, Si<=1.2) [RHS<=0.8]` | #1484, #1495 | sbilanciata × 2 |
| RHS=Mg, soglia 0.8 | #1520 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #1565, #1658 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1543 `Mg <- (ID<=12, K<=0, Na<=0) [RHS<=0.8]` | #1557, #1558, #1559, #1560, #1561, #1563, #1564, #1571, #1572, #1573, #1579, #1580, #1581, #1582, #1583, #1585, #1592, #1606, #1620, #1621, #1622, #1629, #1631, #1633, #1635, #1638, #1640, #1641, #1646, #1647, #1660, #1663, #1664 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1550 `Mg <- (Al<=0, Ca<=0, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #1578, #1599, #1613, #1643, #1651, #1652 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #1648 `Mg <- (Al<=0, ID<=5, K<=0) [RHS<=0.8]` | #1562, #1628, #1639 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #1653 `Mg <- (Al<=0.7, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1566, #1575 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1590, #1596 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #1634 `Mg <- (Al<=0.5, Ca<=1, ID<=1, K<=0) [RHS<=0.8]` | #1623, #1632, #1650 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1654 `Mg <- (Al<=0.5, ID<=1, Na<=1.2, Si<=0.7) [RHS<=0.8]` | #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1656 `Mg <- (Al<=0.1, ID<=1, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1673 `Mg <- (ID<=3, K<=0.1, Si<=0) [RHS<=0.7]` | #1666, #1667, #1671, #1675, #1677, #1678, #1679, #1680, #1681, #1682, #1684, #1685, #1686, #1687, #1688, #1689, #1690, #1691, #1692, #1693, #1694, #1695, #1697, #1699, #1700, #1701, #1704, #1705, #1707, #1708, #1712, #1714, #1718, #1719, #1721, #1722, #1723, #1724, #1725, #1726, #1727, #1728, #1733, #1734, #1735, #1736, #1737, #1739, #1741, #1746, #1749, #1750, #1751, #1752, #1753, #1754, #1764, #1766, #1767, #1768, #1773, #1776, #1777, #1778, #1780, #1786, #1789, #1791, #1793, #1794, #1796 | condizione ridondante × 67; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #1668 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.4) [RHS<=0.7]` | #1740, #1755 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1670 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1696, #1703 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1674, #1676, #1683, #1717, #1748, #1787, #1797 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1702 `Mg <- (Al<=0.4, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.7]` | #1798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1715 `Mg <- (Al<=0.2, ID<=3, Si<=0) [RHS<=0.7]` | #1706, #1709, #1720, #1745, #1759, #1774, #1800 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.7 | #1710 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1784 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1713 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #1716, #1738, #1775 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1742 `Mg <- (Ca<=0, ID<=8, Na<=0.2, Si<=1.1) [RHS<=0.7]` | #1729, #1730, #1731, #1732, #1743, #1756, #1757, #1760, #1761, #1762, #1763, #1765, #1770, #1799 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771, #1772, #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1779 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1785 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1802 `Mg <- (Ca<=0, ID<=8, K<=0.1, Na<=0) [RHS<=0.6]` | #1801, #1803, #1804, #1806, #1808, #1810, #1812, #1814, #1816, #1818, #1820, #1821, #1822, #1823, #1824, #1825, #1826, #1827, #1828, #1829, #1832, #1834, #1836, #1838, #1840, #1842, #1844, #1846, #1848, #1851, #1855, #1857, #1859, #1862, #1864, #1867, #1869, #1871, #1873, #1875, #1878, #1880, #1881, #1882, #1883, #1884, #1887 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1807, #1809, #1811, #1813, #1815, #1817, #1819, #1831, #1833, #1835, #1837, #1839, #1841, #1843, #1845, #1847, #1849, #1854, #1856, #1858, #1861, #1863, #1866, #1872, #1877, #1879, #1886 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.6 | #1860 `Mg <- (Ca<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1850, #1852, #1853, #1865, #1868, #1870, #1874, #1876, #1885, #1889 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #1890 `Mg <- (Al<=0, ID<=6, Na<=0) [RHS<=0.5]` | #1891, #1892, #1893, #1897, #1898, #1899, #1901, #1904, #1908, #1912, #1917, #1921, #1925, #1926, #1927, #1928, #1929, #1930, #1931, #1932, #1933, #1937, #1938, #1939, #1940, #1942, #1943, #1955, #1959, #1963, #1964, #1967, #1971, #1975, #1980, #1986, #1991, #1996, #2004, #2008, #2012, #2018, #2020, #2027, #2032, #2035, #2036, #2037, #2038, #2039, #2040, #2042, #2045, #2046, #2047, #2054, #2058, #2059, #2061, #2063, #2064, #2065, #2066, #2067, #2068 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.5 | #1894 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #2043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1966 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #1895, #1936, #1944, #1945, #1950, #2015, #2023, #2026, #2034 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1896 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #1949, #1997 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2029 `Mg <- (Ca<=0, Na<=0, Si<=0) [RHS<=0.5]` | #1900, #1906, #1910, #1914, #1919, #1923, #1953, #1957, #1961, #1969, #1973, #1977, #1984, #1988, #1994, #2001, #2006, #2010, #2021, #2033, #2053 | condizione ridondante × 21 |
| RHS=Mg, soglia 0.5 | #1965 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #1902, #1941, #2003 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #2049 `Mg <- (ID<=6, Na<=0.1, Si<=0) [RHS<=0.5]` | #1903, #1907, #1911, #1916, #1920, #1924, #1954, #1958, #1962, #1970, #1974, #1979, #1985, #1990, #1995, #2002, #2007, #2011, #2022, #2030, #2057 | condizione ridondante × 21 |
| RHS=Mg, soglia 0.5 | #2050 `Mg <- (ID<=5, Na<=0, Si<=0.1) [RHS<=0.5]` | #1905, #1909, #1913, #1918, #1922, #1952, #1956, #1960, #1968, #1972, #1976, #1982, #1987, #1992, #1999, #2005, #2009, #2013, #2024, #2031 | condizione ridondante × 20 |
| RHS=Mg, soglia 0.5 | #1951 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.5, Si<=0.7) [RHS<=0.5]` | #1915 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1993 `Mg <- (Ca<=0, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1978, #1981, #1983, #1989, #2000, #2016, #2019, #2025, #2028, #2062 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #2017 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2071 `Mg <- (ID<=6, K<=0, Na<=0) [RHS<=0.4]` | #2069, #2070, #2072, #2073, #2074, #2075, #2076, #2077, #2078, #2079, #2080, #2081, #2082, #2083, #2084, #2085, #2087, #2088, #2089, #2090, #2091, #2092, #2094, #2095, #2096, #2097, #2098, #2099, #2101, #2102, #2103, #2104, #2106, #2108, #2109, #2121, #2122, #2123 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2118 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2086 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2110 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2100, #2125 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2105 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #2113, #2114, #2115, #2116, #2124 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.4 | #2120 `Mg <- (Ca<=4, ID<=2, Na<=0) [RHS<=0.4]` | #2127 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2133 `Mg <- (ID<=1, Si<=0) [RHS<=0.3]` | #2128, #2129, #2130, #2131, #2134, #2135, #2136, #2137, #2138, #2139, #2140, #2141, #2142, #2143, #2144, #2145, #2146, #2147, #2148, #2150, #2153, #2156, #2162, #2163, #2167, #2173, #2177, #2181, #2185, #2190, #2194, #2199, #2201, #2206, #2220 | condizione ridondante × 35 |
| RHS=Mg, soglia 0.3 | #2132 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #2191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2164 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #2149, #2152, #2155, #2161, #2168, #2174, #2178, #2182, #2188, #2192, #2195, #2200, #2217 | condizione ridondante × 13 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2170, #2189, #2202, #2203, #2213, #2214 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2154 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #2204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2196 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2158 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #2166, #2172, #2176, #2180, #2184, #2187, #2209, #2210, #2221, #2222, #2223, #2224, #2225, #2226, #2227 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2207 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #2165, #2169, #2175, #2179, #2183, #2186, #2193, #2198, #2228, #2230 | condizione ridondante × 10 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2205 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #2229 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2208 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2215 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2232, #2233, #2265 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #2236 `Mg <- (Ca<=0, ID<=5, K<=0, Na<=0) [RHS<=0.2]` | #2234, #2238, #2240, #2242, #2244, #2246, #2248, #2250, #2252, #2254, #2256, #2258, #2269, #2271, #2273, #2275, #2280, #2282, #2284, #2286, #2303, #2310 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.2 | #2301 `Mg <- (ID<=1, Na<=0.5, Si<=0) [RHS<=0.2]` | #2235, #2237, #2239, #2241, #2243, #2245, #2247, #2249, #2251, #2253, #2255, #2257, #2259, #2260, #2261, #2262, #2264, #2266, #2267, #2268, #2270, #2272, #2274, #2276, #2281, #2283, #2285, #2287, #2288, #2289, #2290, #2291, #2292, #2293, #2294, #2295, #2296, #2298, #2299, #2300, #2302, #2305, #2307, #2308, #2309, #2311, #2313, #2314 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #2263 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2277, #2278, #2279, #2297, #2316 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.2 | #2304 `Mg <- (Al<=0.5, ID<=2, Na<=0, Si<=0.5) [RHS<=0.2]` | #2312 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #2320 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #2317, #2318, #2319, #2321, #2322, #2323, #2324, #2325, #2326, #2327, #2328, #2329, #2331, #2332, #2333, #2334, #2335, #2336, #2337, #2338, #2339, #2340, #2341, #2342, #2343, #2344, #2345, #2346, #2347, #2348, #2349, #2350, #2351, #2352, #2353, #2354, #2355, #2356, #2357, #2358, #2359, #2360, #2361, #2362, #2363, #2364, #2365, #2366, #2367, #2368, #2369, #2370, #2371, #2372, #2373, #2374, #2375, #2376, #2378, #2379, #2380, #2382, #2384, #2385, #2386, #2387, #2388, #2389, #2391, #2393 | condizione ridondante × 65; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.1 | #2377 `Mg <- (Al<=0.5, ID<=1, Na<=0, Si<=0.5) [RHS<=0.1]` | #2390, #2392 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #2381 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #2383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0 | #2395 `Mg <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #2394, #2396, #2397, #2398, #2399, #2400, #2401, #2402, #2403, #2404, #2405, #2406, #2407 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2429 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2411, #2414, #2425, #2443, #2458, #2463, #2491, #2494, #2516 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2517 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #2412 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2502 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2470 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #2422, #2504 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2469, #2514 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2427 `Al <- (Ba<=0, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2428 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2430, #2462, #2490 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444, #2445, #2457, #2459 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2533 `Al <- (Na<=0.1, Si<=1.2, Type<=0) [RHS<=1.2]` | #2437, #2468, #2480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2446 `Al <- (Ca<=0, Mg<=1.2, Na<=0.2, Si<=1.2) [RHS<=1.2]` | #2460, #2488, #2492, #2498 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2448 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #2447, #2531 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2486, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2506, #2532 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2464 `Al <- (ID<=12, K<=1.2, Na<=0.2, Type<=0) [RHS<=1.2]` | #2503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2527 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2471 `Al <- (Ba<=0, ID<=12, K<=1.2, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2474 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2499 `Al <- (Ba<=2, ID<=12, K<=1.2, Na<=0.3, Type<=0) [RHS<=1.2]` | #2509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2512 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #2508, #2510 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2648 `Al <- (Ba<=0, K<=0.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2621 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2698 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #2536, #2582, #2647 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2575 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2537, #2541, #2542, #2547, #2549, #2551, #2569, #2583, #2587, #2593, #2603, #2675 | condizione ridondante × 12 |
| RHS=Al, soglia 1.1 | #2538 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #2544 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2711 `Al <- (Ba<=0, Ca<=1, K<=0.1, Na<=1, Si<=0.3) [RHS<=1.1]` | #2540, #2717 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2543 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=1.1]` | #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2570 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2548, #2550, #2617, #2679 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667, #2724 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2690 `Al <- (Ca<=1, ID<=12, Na<=0.3, Type<=0) [RHS<=1.1]` | #2556, #2668, #2669, #2699 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2628, #2673, #2692, #2700, #2703 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2726 `Al <- (ID<=9, Na<=0.2, Si<=1.2) [RHS<=1.1]` | #2561, #2651 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2670 `Al <- (Ca<=1, ID<=11, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2562, #2607, #2653, #2655, #2657, #2671, #2719 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2694 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2627, #2663, #2666, #2696 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2565 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2709 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2728 `Al <- (ID<=7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2567, #2646, #2652, #2683 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2568 `Al <- (Ba<=1, ID<=11, K<=0.5, Na<=0.2) [RHS<=1.1]` | #2710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2571, #2618, #2635, #2677, #2678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2737 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2659, #2661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2632 `Al <- (ID<=12, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #2580, #2631 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2697 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2594 `Al <- (Ca<=0, Mg<=1.2, Si<=0.4, Type<=1) [RHS<=1.1]` | #2595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2596, #2720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2682, #2695 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2600 `Al <- (Ca<=0, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2620 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2605, #2684 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2608 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2611 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #2733, #2735 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2612 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2640, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2712 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2630 `Al <- (Ba<=0, ID<=11, K<=1.2, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2616, #2645 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2730 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2985 `Al <- (Ca<=2, ID<=6, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2739, #2952, #2958, #2968 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2984 `Al <- (Ca<=2, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2740, #2794, #2861, #2967, #3001 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2838, #2894, #2986 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2868, #2927, #2941, #3006 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2836, #2859, #2867, #2882, #2997 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745, #2797, #2938, #3005 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2790, #2805, #2845, #2852, #2857, #2858, #2866, #2922, #2947, #2949 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2752, #2803, #2809, #2830, #2978 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2999 `Al <- (Ca<=2, Na<=0, Si<=0.2) [RHS<=1]` | #2750, #2751, #2771, #2781, #2826, #2863 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #2800 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #2754, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2916 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2757, #2917, #2936, #2970, #3022 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2906 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #2764, #2787, #2878, #2904, #2909, #2979, #3014 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2982 `Al <- (Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #2768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2811 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #2772, #2821, #2888 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2804 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2774, #2973 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2990 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2777 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2788 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #2814, #2900 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2791 `Al <- (Ca<=1, ID<=12, K<=0, Si<=0.6) [RHS<=1]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2793, #2831, #2853, #2855, #2893, #2897, #2919, #2950, #2959, #2972, #3000 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Al, soglia 1 | #2963 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #2795, #2833, #2840, #3010 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2806 `Al <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #2854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2807 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2808, #2851, #2864, #2865, #2948 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #2930 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #2810, #2862 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2813 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #2820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3003 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2844 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2824 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #2872, #2929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2829 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #2911 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2961 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2841 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #2843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2846, #2848, #2901, #2902, #2910, #2933, #2956, #2957, #2981, #2998, #3017 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2849 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.2, Type<=4) [RHS<=1]` | #2850, #2903 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2954 `Al <- (Ca<=1, Na<=0.1, Type<=0) [RHS<=1]` | #2870, #2905, #2932, #2934, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2884 `Al <- (ID<=10, Mg<=1.2, Na<=0.1, Si<=1.2) [RHS<=1]` | #2890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2885 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3018 `Al <- (ID<=10, Na<=0.2, Si<=0.4) [RHS<=1]` | #2891 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2898 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #2896, #2920 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #3002 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2924 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2925, #2926 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2939 `Al <- (Ba<=0, ID<=12, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004, #3023 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2987 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2969, #2971, #3026 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3064 `Al <- (ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=0.9]` | #3028, #3166, #3172, #3188, #3253, #3396 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3066 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3029, #3171, #3272, #3276, #3306, #3379, #3403 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3340 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3334 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3033, #3189 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3178 `Al <- (Ca<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3034, #3035, #3113, #3181, #3204, #3371 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3346 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #3042, #3051, #3085, #3370 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3215, #3280, #3297, #3309, #3352, #3406, #3412 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3045, #3046, #3112, #3304 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3058, #3060, #3115, #3314 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3109 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3106 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3125 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #3053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3248 `Al <- (ID<=8, K<=0.3, Si<=0) [RHS<=0.9]` | #3057, #3067, #3071, #3077, #3084, #3132, #3234, #3291, #3329, #3376, #3392, #3402, #3405, #3425 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3270 `Al <- (Ca<=2, ID<=7, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3061, #3175, #3315 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3063 `Al <- (ID<=2, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3164 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3123, #3305 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238, #3260, #3308, #3447 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3075 `Al <- (Ca<=1, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3086, #3207, #3283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3080 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3365 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3090 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #3439 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3134 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3091, #3381 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3135 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3092, #3382 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3093 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3219, #3324 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3094, #3099, #3136, #3137, #3138, #3229, #3386 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3096, #3139, #3140, #3288, #3319, #3387 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3097 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #3388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3102 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #3383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3252 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3111 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3216, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3119 `Al <- (Ca<=1, K<=0.2, Si<=0, Type<=3) [RHS<=0.9]` | #3156, #3209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3120 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #3299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3278 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3121, #3122, #3307 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3347, #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3358 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3131, #3203, #3418 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3212 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3144, #3214 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3168 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3167, #3170 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3173 `Al <- (ID<=7, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3268 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3174, #3194, #3267 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3263 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3179, #3183, #3185, #3265, #3446 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3184 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3180, #3266 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3336 `Al <- (Ba<=0, ID<=10, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3190, #3192, #3335 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3337 `Al <- (Ba<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3191, #3339 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3193 `Al <- (Ba<=1, ID<=12, Mg<=0.1, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3197 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3221 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #3438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3356 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3420 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3235 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #3448 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3237 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3239, #3332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3290, #3295 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3261 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #3273, #3303 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3275 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3312 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3277 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #3317 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3391 `Al <- (Mg<=1.2, Na<=0.2, Si<=0) [RHS<=0.9]` | #3341 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3344 `Al <- (ID<=2, Mg<=1, Na<=0.2) [RHS<=0.9]` | #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3357 `Al <- (ID<=8, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=0.9]` | #3359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3372 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3428 `Al <- (ID<=10, Na<=0, Si<=1.2) [RHS<=0.9]` | #3445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451, #3558, #3589 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3453, #3588 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3543, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3456 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #3484, #3539, #3545, #3546, #3547, #3552, #3575, #3577, #3609, #3634, #3640, #3648, #3650, #3653, #3679, #3681, #3685, #3686, #3689, #3692 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3469, #3657 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3460 `Al <- (ID<=12, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #3477, #3712 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3461 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #3711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3473 `Al <- (ID<=7, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #3462, #3463, #3713 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3541, #3617, #3669 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3597 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3475, #3519, #3568, #3582, #3644, #3697, #3745 | condizione ridondante × 7 |
| RHS=Al, soglia 0.8 | #3476 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #3524, #3563, #3684, #3700, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3478, #3536, #3618, #3658, #3659, #3699, #3701, #3710, #3720, #3721 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3501, #3512, #3528, #3731 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3511, #3527, #3590 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3488, #3509, #3510, #3525, #3526, #3591, #3592 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3490, #3513, #3560, #3593 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3496, #3500, #3514, #3516, #3530, #3532, #3533, #3562, #3594, #3596, #3704, #3706, #3707, #3709, #3730 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Al, soglia 0.8 | #3493 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #3599, #3726 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3494 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #3714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3515, #3531, #3595, #3708 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3498 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3747 `Al <- (Ca<=2, ID<=12, Na<=0) [RHS<=0.8]` | #3502, #3504, #3598, #3607, #3732 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3505 `Al <- (K<=1.2, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3508, #3574, #3623, #3649, #3680 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3506 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #3565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3507 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #3636, #3645, #3754 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3566 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3517, #3642, #3746 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3520 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3521 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3583, #3584 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3537 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #3619, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3538 `Al <- (ID<=1, K<=1.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #3665, #3735, #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3696 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #3542 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3549 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #3610, #3674 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3550 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3570 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #3639, #3646, #3675 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3750 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3576, #3587 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3600 `Al <- (Ba<=1, ID<=12, K<=0, Mg<=0.1, Na<=0.2) [RHS<=0.8]` | #3718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606, #3608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3604 `Al <- (Ba<=1, ID<=12, K<=1.2, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3611, #3715, #3749 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3627 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3664, #3734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3733 `Al <- (Ba<=1, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3628, #3663 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3666 `Al <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3629, #3656, #3736 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3737 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3698 `Al <- (Ba<=1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3651, #3652, #3682 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3723 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3672, #3728 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3755 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #3776, #3779, #3877, #3902, #4073 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3777, #3780, #4059 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3761 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3811 `Al <- (Ba<=0, Ca<=1, ID<=12, Na<=0) [RHS<=0.7]` | #3763, #3852, #3853, #3872, #3873, #3915, #3928, #3930, #3979, #4000, #4022, #4030, #4084 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3960 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #3766, #3772, #3774, #3803, #4001 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #3879 `Al <- (ID<=12, K<=1.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3767, #3773, #3775, #3804, #3909, #3963, #3965 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #4077, #4099 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3781 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #4017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3785 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #3947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3792, #3864, #3865 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3809 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #3793, #3821, #3857, #3866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3860 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #3795, #3808, #3820, #3861 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3981 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #3796, #3836, #3840, #4061 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3798 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #3839, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3946 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3805, #3922, #4012, #4058 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3906 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3807, #3859 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4071 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #3813, #3882, #3895, #3908, #4075 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3815, #3896, #3910, #4076 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3941, #3988, #4034 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3893, #3923, #3989, #4050, #4078 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3822 `Al <- (Ca<=2, ID<=12, Na<=0, Si<=0.7) [RHS<=0.7]` | #3841, #3920, #4083 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4049 `Al <- (ID<=10, K<=1.2, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3825, #4090 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3911, #4047, #4086 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #4048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4037, #4038, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4044 `Al <- (ID<=9, K<=1.2, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3833, #4040, #4088 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #3834 `Al <- (Ba<=1, Fe<=0, ID<=1, Na<=1.2, Si<=0.1) [RHS<=0.7]` | #3871, #3958, #4081 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3844, #3883, #3884, #3938, #4042 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4035 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3843, #3880, #3939 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #4052 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3845 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3904 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #3856, #4056 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3869 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3874 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #3899, #3959 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3903 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3878, #3894, #3925, #3974 | sbilanciata × 4 |
| RHS=Al, soglia 0.7 | #3907 `Al <- (Ba<=1, ID<=1, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #3881, #3964 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3905, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3890 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3897 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3900 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3976, #4054 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3918 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3919 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3944 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.7]` | #3950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3987 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.7]` | #3948, #3949 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3986 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #3951 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3994 `Al <- (Ba<=0, ID<=8, K<=0.3, Na<=0.2, Si<=1) [RHS<=0.7]` | #3952, #3990 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3953 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #4033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3957 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #3992, #4060 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4015 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #4057 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4100 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4101, #4102, #4109 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4134 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #4106, #4117, #4179, #4180, #4189, #4193, #4195, #4196, #4200, #4201, #4286, #4308, #4309, #4323, #4334, #4342, #4346, #4390, #4392 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 9 |
| RHS=Al, soglia 0.6 | #4163 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4107, #4110 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4257 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #4116, #4188, #4214, #4215, #4299, #4402 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4125, #4130, #4138, #4157, #4244, #4297, #4381, #4406 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129, #4159 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4128 `Al <- (ID<=2, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #4137, #4246, #4307, #4345, #4356, #4453, #4457 | condizione ridondante × 7 |
| RHS=Al, soglia 0.6 | #4169 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4133, #4190, #4317, #4322, #4399, #4427, #4469, #4473 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4139 `Al <- (Ca<=2, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4213, #4306, #4405, #4439 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4145 `Al <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0, Si<=0.2) [RHS<=0.6]` | #4171, #4248, #4389, #4409 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4391 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4151, #4408, #4436 | sbilanciata × 3 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4198, #4199, #4202 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4373 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #4162, #4165, #4220 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4167 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #4396, #4441, #4470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4172 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #4264, #4295 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4315 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4181, #4303, #4305, #4310, #4316, #4339 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4304 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4183, #4335 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4184 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #4187, #4337, #4343 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4237 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4186, #4266, #4344, #4367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4222 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #4194, #4398, #4435, #4447, #4472 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4216 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4225 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4217 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4312, #4336 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4419 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #4230, #4235, #4313 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4232, #4362 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4428 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4233, #4268, #4416 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4234, #4240 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4420 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4238, #4370 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4426 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4239, #4267, #4363 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4352, #4458, #4460 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4296 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4277 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4429, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4281 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0) [RHS<=0.6]` | #4292, #4298, #4438, #4451 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4290 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4382, #4393 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4355 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4366 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4620 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #4485, #4488, #4509, #4563, #4570, #4572, #4573, #4575, #4619, #4623, #4638, #4646, #4647, #4652, #4661, #4666, #4667, #4668, #4685, #4690, #4701, #4718, #4787 | condizione ridondante × 23 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4507 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.5]` | #4530, #4540, #4541, #4554, #4749, #4751, #4752 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4613, #4702, #4731 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4765 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #4515, #4578, #4581, #4639, #4681, #4735, #4757, #4788 | condizione ridondante × 8 |
| RHS=Al, soglia 0.5 | #4516 `Al <- (Ba<=0, ID<=10, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #4525, #4529, #4560, #4614, #4618, #4674, #4679, #4687, #4706, #4732, #4737, #4746, #4766, #4770 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4531 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4708, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4634 `Al <- (Ca<=2, ID<=6, Na<=0.2, Si<=0) [RHS<=0.5]` | #4536, #4538, #4543, #4546, #4651, #4654, #4662, #4700, #4711, #4713, #4722, #4726, #4747, #4759, #4763 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #4539 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.5]` | #4559, #4576, #4643, #4750, #4783 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4544 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4715, #4756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4658 `Al <- (ID<=8, K<=0, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #4557, #4561, #4562, #4587, #4644, #4645, #4677, #4714, #4716, #4723 | condizione ridondante × 10 |
| RHS=Al, soglia 0.5 | #4593 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #4608 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4733 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4610 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4636 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4659, #4717, #4741, #4742, #4760, #4764 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4648 `Al <- (ID<=10, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.5]` | #4656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4649 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4720 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4680 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=0.5]` | #4665, #4684, #4786 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.5 | #4693 `Al <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #4789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4872 `Al <- (ID<=8, K<=0.2, Na<=0.2, Si<=0) [RHS<=0.4]` | #4797, #4875, #4903, #4904, #4910, #4911, #4915, #4917, #4921, #4927 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4821 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #4850, #4854, #4881, #4888, #4892, #4959 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4964 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #4999, #5005, #5006 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5423, #5501 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5123 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #5515 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5124 `Si <- (Al<=0, ID<=12, Na<=0.2) [RHS<=1.2]` | #5329 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125, #5258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5540 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #5127, #5138, #5142, #5178, #5182, #5215, #5250, #5276, #5277, #5281, #5284, #5310, #5338, #5346, #5347, #5375, #5418, #5432, #5455, #5527, #5528, #5529, #5530 | condizione ridondante × 23 |
| RHS=Si, soglia 1.2 | #5334 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #5128, #5328, #5374 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5335, #5381 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5131 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.2]` | #5237, #5368, #5392, #5507 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5201, #5304 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5356 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5133, #5164, #5196, #5206, #5300, #5315, #5420, #5422 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5301 `Si <- (ID<=4, K<=0.5, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5135, #5197, #5305, #5360, #5391, #5397, #5526 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5247, #5337, #5395 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5311 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5139, #5161, #5428, #5429, #5494 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5141 `Si <- (Al<=0, Ca<=1, K<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #5145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5147 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #5358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5343, #5359, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5149 `Si <- (Al<=0.3, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5286, #5447, #5464, #5489 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5150 `Si <- (Al<=0.3, Ca<=4, ID<=1, K<=0, Mg<=0.4) [RHS<=1.2]` | #5324 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5287, #5448 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5154 `Si <- (Al<=0.3, Ca<=1, ID<=10, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531, #5533 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5156, #5458 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189, #5380 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5160 `Si <- (Al<=0.5, Ba<=1, Ca<=1, K<=0, Na<=0.2) [RHS<=1.2]` | #5233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5336 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5163, #5267, #5499 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5165 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #5166, #5167 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5273 `Si <- (Al<=0.1, K<=0.1, Mg<=0, Na<=0.5) [RHS<=1.2]` | #5170, #5377, #5404, #5476 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5320 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5171, #5436 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5174, #5371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5179 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #5378, #5456 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5228 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5491 `Si <- (Al<=0.6, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5431 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #5184 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5188 `Si <- (Al<=1.2, Ca<=0, K<=0, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #5226, #5372, #5382 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5190, #5308 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5193 `Si <- (Ca<=0, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5243 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5317, #5362 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5203 `Si <- (Al<=0, ID<=4, Mg<=0.5, Na<=1.2) [RHS<=1.2]` | #5204, #5205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5211, #5266, #5270, #5386 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5414 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #5220 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5221 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=1.2, Na<=0.3, Type<=3) [RHS<=1.2]` | #5224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5222, #5223, #5268, #5413 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5236 `Si <- (Ba<=0, Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5251 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5239, #5246, #5438, #5440 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5385, #5411, #5520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5468 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5296 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5248, #5302, #5470 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5257 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5355 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5259, #5271 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5294, #5471 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5303, #5340, #5518 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5307 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5298, #5393 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5379 `Si <- (Ca<=0, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #5309, #5389, #5452, #5506 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5437 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #5318, #5323 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5341 `Si <- (Al<=0.2, Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5345 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445, #5461 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5517 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #5364, #5367 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5383 `Si <- (Ca<=0, K<=0.7, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #5451, #5505, #5535 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5384 `Si <- (K<=0.1, Mg<=1.2, Na<=0, Type<=3) [RHS<=1.2]` | #5474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5407 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #5405, #5477 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5488 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #5446, #5463 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5544 `Si <- (Al<=0, ID<=3, Na<=1.2) [RHS<=1.1]` | #5765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5546 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=0) [RHS<=1.1]` | #5608, #5763 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5856 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #5547, #5550, #5556, #5583, #5585, #5606, #5610, #5647, #5664, #5669, #5674, #5679, #5694, #5767, #5785, #5786, #5822, #5831, #5832, #5833, #5834, #5839, #5840, #5841 | condizione ridondante × 24 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5553, #5634, #5644, #5682, #5703, #5749, #5818 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554, #5723, #5724, #5757 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5633 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.1]` | #5555, #5631, #5702, #5756 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5722, #5725, #5761, #5762 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5559, #5560, #5727, #5760 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5850 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5828 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599, #5654 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5621 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5569, #5588, #5777, #5796, #5797, #5814 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5572, #5590, #5593, #5732, #5743 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5594, #5598, #5688, #5741 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5782 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #5587 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5596 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5745, #5826, #5836 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5601 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5742 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5705 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #5609 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5730 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #5622, #5623, #5628, #5684, #5685, #5689, #5738 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5629 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5802, #5803 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5632 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #5780 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5638 `Si <- (Ca<=1, Mg<=0.7, Na<=0, Type<=3) [RHS<=1.1]` | #5643, #5715 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5696, #5716, #5807, #5847, #5851 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5728 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5652 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1.1]` | #5653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5658 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5659, #5758, #5772 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5766 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.1]` | #5662 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5852 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5670, #5750 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5677 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5774 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5697 `Si <- (Ca<=0, K<=0.4, Mg<=0.1, Na<=0.4, Type<=1) [RHS<=1.1]` | #5781 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5698 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5706 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=4) [RHS<=1.1]` | #5846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5717 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5718 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753, #5799, #5815 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5713 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #5798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5714 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #5759 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5731 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.2) [RHS<=1.1]` | #5819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5733 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #5748, #5838 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5806 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #5844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5923, #6119, #6169 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #5859, #5866, #5891, #5937, #5941, #5995, #6013, #6134, #6140, #6153, #6223 | condizione ridondante × 11 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #5867, #6130, #6135, #6146 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #5996 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5861, #5993, #5998, #6003, #6074, #6232 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5870, #6136, #6137 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5875 `Si <- (Ca<=0, ID<=4, K<=0.3, Na<=0.4) [RHS<=1]` | #5871, #5877, #5958, #5959, #5964, #5967, #5968, #5969, #5971, #5976, #5977, #5978, #5981, #6016, #6023, #6024, #6028, #6030, #6084, #6087, #6089, #6093, #6151, #6155, #6162, #6163, #6178, #6180, #6186, #6199, #6200, #6204, #6206, #6207, #6208, #6213, #6214, #6215, #6233, #6239, #6242, #6244, #6245, #6247, #6249 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5917, #6014, #6253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #5874, #5909, #6086, #6238 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5878 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #5918, #5919 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #6131, #6271, #6274 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883, #5947, #6092 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5888 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #5910, #5920, #6096, #6097 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911, #6101 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5895, #5906, #5913, #6112, #6120 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6168 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #5899 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5904 `Si <- (Al<=0.3, Ba<=1, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5907 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6017 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5912 `Si <- (ID<=12, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #6007, #6102, #6241 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921, #6246 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6009 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #5928, #6010, #6011, #6012, #6128, #6218, #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6219 `Si <- (Al<=0, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1]` | #5934, #5939, #6138 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5944 `Si <- (Al<=0.2, Ca<=3, ID<=3, K<=0, Mg<=0.3) [RHS<=1]` | #6066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5953, #6080, #6090 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6099 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1]` | #5949, #6062, #6100, #6116, #6121 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6057 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #5950, #6064, #6189, #6212 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5951 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0, Na<=0.6) [RHS<=1]` | #6185, #6211 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6113 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5952 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #5954, #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6026 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #5974, #6061 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5982 `Si <- (Ba<=0, Ca<=0, Mg<=0.2, Na<=0.4, Type<=0) [RHS<=1]` | #6032, #6069, #6072, #6175, #6177 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5983 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6077, #6217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5992 `Si <- (Al<=0, ID<=12, K<=0.3, Na<=0.3) [RHS<=1]` | #6067, #6107 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6117 `Si <- (Al<=0, ID<=12, Mg<=0.8, Na<=0.3) [RHS<=1]` | #6015, #6269 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6018 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1]` | #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6049 `Si <- (Al<=0.6, Ca<=0, K<=0.3, Mg<=0.1, Na<=0.4) [RHS<=1]` | #6033, #6070, #6197 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6056 `Si <- (Al<=0.1, ID<=12, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #6060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6063 `Si <- (Al<=0.3, ID<=5, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #6065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6105 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.7) [RHS<=1]` | #6278 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6277 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1]` | #6139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6220 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6154 `Si <- (Al<=0.2, Ca<=0, K<=0.3, Mg<=0.1, Na<=0.5, Type<=1) [RHS<=1]` | #6179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6228 `Si <- (Al<=0.3, Ca<=0, Mg<=0.2, Na<=0.3) [RHS<=1]` | #6229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6252 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #6236, #6237 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6294, #6312, #6313, #6469, #6474 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6295 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #6310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311, #6385, #6466 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6305, #6306, #6307, #6315, #6316, #6318, #6319, #6412, #6470, #6481 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6304 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6314, #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6329 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #6355, #6377, #6395, #6427 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6334 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6378 `Si <- (Al<=0.2, Ca<=0, ID<=8, K<=0.2, Na<=0.4) [RHS<=0.9]` | #6338, #6346, #6347, #6349, #6351, #6352, #6353, #6357, #6358, #6359, #6360, #6380, #6396, #6503, #6512, #6516, #6517, #6518, #6519 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6411 `Si <- (Al<=0.8, ID<=12, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6354, #6364 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6362 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #6436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6472 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #6363, #6422, #6428, #6476, #6479, #6480 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6368 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6369 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #6451, #6465, #6522 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #6484 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6373, #6410 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6563 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #6374, #6415 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6386 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #6393, #6420 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #6387 `Si <- (Al<=0, Ca<=1, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #6439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6390 `Si <- (Al<=0.2, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.9]` | #6419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6468 `Si <- (Al<=0.7, K<=0.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6398, #6505 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6464 `Si <- (Al<=0.2, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6399, #6499, #6528, #6529 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #6446 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #6447, #6494 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6461 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #6524 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6489 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6775 `Si <- (ID<=5, K<=0.3, Na<=0) [RHS<=0.8]` | #6573, #6594, #6596, #6601, #6755, #6776, #6869 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6595 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6576 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6669, #6855 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6661 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #6585, #6588, #6608, #6611, #6613, #6621, #6670, #6759, #6769, #6807, #6809, #6810, #6812, #6841, #6845 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6688 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6590, #6598 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6699 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6623 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6626, #6694, #6721 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6628 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6630, #6634, #6770 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6702 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6629, #6668, #6708 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6633, #6729 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6743 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6666, #6695 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6667 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.3, Na<=0.3) [RHS<=0.8]` | #6877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6691 `Si <- (Ba<=0, Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.8]` | #6723, #6835 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6692 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #6727, #6798, #6836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6738 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #6696, #6740, #6746 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6719 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6786 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6724 `Si <- (Ba<=0, ID<=12, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.8]` | #6792, #6793, #6805, #6829 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6874 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6782 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #6783, #6784, #6799, #6802, #6830, #6831, #6844 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.8 | #6785 `Si <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6833, #6842 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6796 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #6839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6886 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #6887, #6910, #6912, #6944, #6951, #6959, #6961, #6974, #6975 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6890 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #6895, #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6964 `Si <- (Ba<=0, ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.7]` | #6899, #6904, #6965 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6911 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #6900, #6903, #6920, #6924 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #6927 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #6907, #6921, #6935, #6939, #6966 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6970 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #6938 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6969 `Si <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6952 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #6979 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #6994, #6998, #7001, #7002, #7004, #7006, #7007, #7008, #7009, #7010, #7011, #7012, #7013, #7015, #7016, #7018, #7020, #7021, #7025, #7026, #7030, #7031, #7032, #7035, #7046, #7048, #7049, #7054 | condizione ridondante × 28 |
| RHS=Si, soglia 0.6 | #6981 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #6985, #6988, #6996 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7045 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7075 `Si <- (Al<=0.2, Ba<=0, ID<=10, Mg<=0.4, Na<=0) [RHS<=0.5]` | #7062, #7063, #7068, #7076, #7079, #7091, #7109, #7113, #7114, #7115, #7121, #7127, #7138, #7140, #7153, #7156 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 6 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7096, #7102, #7108, #7128, #7143 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #7194 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0) [RHS<=0.4]` | #7169, #7173, #7174, #7178, #7182, #7183, #7184, #7189, #7190, #7191, #7200, #7207 | condizione ridondante × 12 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7278, #7303 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7304 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7251, #7253, #7256, #7270, #7276, #7279, #7282 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7263, #7264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #7259 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #7260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7261 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #7273, #7274 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7277 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7265 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7267, #7268, #7269 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7286, #7288, #7299, #7300 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7308 `K <- (Al<=0.2, Na<=1.2, Si<=0) [RHS<=1.1]` | #7315, #7354 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7416 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #7311, #7387 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7313, #7322, #7323, #7324, #7325, #7342, #7366, #7369, #7370, #7376, #7384, #7389 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7429 `K <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7314, #7336, #7340, #7425 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7320, #7321, #7326, #7345, #7390, #7391, #7414 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7365 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1) [RHS<=1.1]` | #7328, #7377, #7385 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7427 `K <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7329, #7368 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7421 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7335 `K <- (Al<=0.5, Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7333, #7415 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7344, #7378, #7379 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7348 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7350, #7398, #7400 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7349 `K <- (Al<=0.4, Ca<=3, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7381 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7361 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.2) [RHS<=1.1]` | #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7363 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #7402, #7410 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7380 `K <- (Ba<=0, Mg<=1.2, Si<=0.1) [RHS<=1.1]` | #7393 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7395 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.1) [RHS<=1.1]` | #7405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7396 `K <- (Al<=0.8, Ba<=2, Ca<=1, Na<=0.1) [RHS<=1.1]` | #7404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7420, #7423 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7434 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7433, #7474, #7498, #7515, #7516, #7517, #7548, #7565, #7568, #7578, #7583 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7435, #7454, #7488, #7489, #7490, #7520, #7529, #7530, #7532, #7540, #7542, #7546, #7550, #7551, #7552, #7553, #7554, #7569 | condizione ridondante × 18 |
| RHS=K, soglia 1 | #7587 `K <- (Ba<=0, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7463, #7528, #7560, #7586 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7536, #7556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7440, #7443, #7444, #7470, #7482, #7494, #7537, #7547, #7561, #7563, #7575 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447, #7497 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7445 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #7453, #7504, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7476 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #7448, #7473, #7514, #7567 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7449 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #7479, #7480 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7452 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7507 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #7455, #7531 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456, #7466 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460, #7544 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7486, #7487, #7509, #7535, #7555, #7557 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7483 `K <- (Al<=1.2, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #7464, #7484 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7501 `K <- (Ba<=0, Ca<=2, ID<=8, Type<=0) [RHS<=1]` | #7472, #7499, #7566 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7521, #7524, #7541 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7576 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7503, #7518 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7572 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.2) [RHS<=1]` | #7522, #7564, #7571 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7558 `K <- (Ca<=0, Na<=1.2, Type<=2) [RHS<=1]` | #7526, #7559, #7581, #7592 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7573 `K <- (Al<=0.6, Ba<=1, Ca<=0, Mg<=1.2) [RHS<=1]` | #7574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7582 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #7577, #7584 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7579, #7580, #7588 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7596, #7643, #7645, #7646, #7648, #7668, #7672, #7680, #7683, #7696, #7726 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7671 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1, Si<=1) [RHS<=0.9]` | #7597, #7649, #7650, #7673, #7678, #7698, #7699, #7701, #7703, #7705 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7679 `K <- (Al<=1.2, Ba<=0, Ca<=2, Mg<=1.2, Na<=0.1) [RHS<=0.9]` | #7598, #7639, #7642, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7709 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7602, #7607, #7608, #7609, #7610, #7612, #7614, #7615, #7617, #7624, #7636, #7637, #7638, #7654, #7655, #7686, #7687, #7688, #7713, #7714, #7715, #7717, #7736, #7737, #7739, #7743, #7744, #7755, #7756 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7663, #7664, #7690, #7691, #7720, #7750 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #7712 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #7613, #7640, #7657, #7718, #7723, #7738, #7741 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7616 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7661 `K <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=0.9]` | #7618, #7662, #7685, #7700, #7734, #7735 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7747 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7627, #7676, #7710, #7751 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7622, #7623, #7692 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7740 `K <- (Ba<=1, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=0.9]` | #7628, #7716 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7742 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7630, #7634, #7635, #7652, #7653 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #7730 `K <- (Al<=0.3, Ba<=2, Ca<=1, Si<=0.6) [RHS<=0.9]` | #7632, #7641, #7722 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7670, #7681, #7729 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7651 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #7725, #7749 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7719 `K <- (Al<=0.3, Ca<=1, Si<=1, Type<=4) [RHS<=0.9]` | #7656, #7731 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7682, #7697, #7702, #7704 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7711 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7706 `K <- (Ca<=0, Na<=0.8, Type<=3) [RHS<=0.9]` | #7754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7721 `K <- (Al<=0.5, Ca<=1, Si<=0.5, Type<=5) [RHS<=0.9]` | #7727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7732 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7935 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #7761, #7762, #7784, #7787, #7800, #7829, #7888, #7893, #7957, #7958, #7969, #7996 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #7980, #8078 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7766, #7788, #7880, #7894, #7934, #7966, #8000, #8003, #8074 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7890 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.1, Type<=5) [RHS<=0.8]` | #7767, #7869, #7870, #7874, #8004, #8026, #8027, #8033 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7866 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7790, #7830, #7889, #7900, #7931 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8131 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=7) [RHS<=0.8]` | #7772, #7812, #7840, #7843, #7918, #7985, #8045, #8091 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7773, #7987, #7989, #7990, #8044, #8115, #8116 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7920, #8062, #8063, #8093, #8098 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7806 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #7778, #7876, #7877, #7927, #7940, #7941, #8054, #8064, #8112, #8127, #8130, #8154 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #7779 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #8118, #8134 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7865, #7904 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #8041, #8082, #8086, #8087 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7785, #7792, #7955, #8083, #8100 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7959 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=0.8]` | #7786, #7892, #7974, #8006 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7789, #7871 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109, #8111, #8141 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7793, #7956 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7820, #7821, #7824, #7835, #7995 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7885, #7964, #7978, #7979, #7994, #8001, #8002, #8016, #8017, #8067 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8037 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=1.2) [RHS<=0.8]` | #7802, #8150 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7805 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7856, #7860, #7905, #7973, #8146, #8147 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7807, #7810, #8021, #8104, #8105, #8121, #8143, #8144 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7808, #8106, #8122, #8145 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #7809 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7811, #7988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7825, #7827, #7992 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7898 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7826, #7886, #7963, #7993, #8015, #8069, #8070 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7967 `K <- (Al<=1, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #7828, #7965, #7968, #7975, #8040 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7833, #7875 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7837 `K <- (Ba<=1, Ca<=1, ID<=12, Si<=0.9) [RHS<=0.8]` | #8119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7841 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #7839, #8095, #8096 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #8060, #8061 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7847 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #7853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7850, #7912, #7915, #8128 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8158 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #7852 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #7859, #8110 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7937 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.2) [RHS<=0.8]` | #7861, #8043 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7939 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=1.1) [RHS<=0.8]` | #7862, #7928, #7929, #8133 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7922 `K <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7864, #8094 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7879 `K <- (Ca<=1, ID<=7, Si<=1.2) [RHS<=0.8]` | #8055, #8114, #8157 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7881, #7960, #7999, #8072 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7882, #7887, #7895, #7961, #8014 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8005 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #7891, #7970, #8011 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7896, #8008, #8010 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7897, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7909 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7901, #8081 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8050 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=12, Na<=1) [RHS<=0.8]` | #7913, #7944, #8049 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8051 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12, Na<=0.8) [RHS<=0.8]` | #7914, #7919, #7986, #8046, #8092, #8097 | sbilanciata × 6 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8124 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #7943, #8085 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7982 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #7946, #7953, #8077, #8102 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7976, #8007, #8009 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8142 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #7971 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8013 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #8073 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8107, #8108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8090 `K <- (Al<=0.8, Ba<=1, Ca<=1, Na<=0.1) [RHS<=0.8]` | #8035 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047, #8048 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8057 `K <- (Al<=1, Ca<=0, ID<=3) [RHS<=0.8]` | #8058, #8117, #8132 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8076 `K <- (Ca<=0, Na<=0.5, Type<=3) [RHS<=0.8]` | #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8159 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8234, #8556 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8161 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #8235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8162, #8236, #8301, #8303, #8382, #8383, #8385, #8396, #8472, #8655 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8574 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8166 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8168, #8171, #8172, #8173, #8198, #8201, #8202, #8205, #8206, #8207, #8208, #8218, #8219, #8237, #8247, #8262, #8280, #8291, #8305, #8306, #8322, #8334, #8341, #8342, #8343, #8351, #8352, #8390, #8413, #8437, #8443, #8489, #8490, #8491, #8504, #8506, #8516, #8519, #8521, #8528, #8575, #8576, #8577, #8583, #8611, #8622, #8627, #8666, #8693, #8695, #8714, #8717, #8721, #8722, #8727, #8730, #8731, #8732, #8750, #8759, #8760, #8761 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8345 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8177, #8469, #8478, #8659 | sbilanciata × 5 |
| RHS=K, soglia 0.7 | #8660 `K <- (Ba<=1, Ca<=3, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8347, #8454, #8468, #8471 | sbilanciata × 5 |
| RHS=K, soglia 0.7 | #8179 `K <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370, #8373, #8424 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8263 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #8182, #8224, #8294, #8299, #8406, #8439, #8479, #8617 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8459, #8460, #8618, #8658 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8239, #8360, #8667, #8733 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8264 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.5) [RHS<=0.7]` | #8185, #8211, #8225, #8240, #8296, #8407, #8431, #8438, #8455, #8475, #8495, #8520, #8564, #8612, #8669, #8713, #8735 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8186 `K <- (Ba<=0, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=0.7]` | #8357, #8561 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8188 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=0.7]` | #8624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8189 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #8461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8661 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8191, #8197, #8367, #8467 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8282, #8600, #8604 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8584, #8636, #8645 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8372, #8398, #8401, #8539, #8547, #8572, #8598, #8767, #8768 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8416, #8664, #8696 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8608 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #8204, #8308, #8384, #8394, #8441, #8559 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8209, #8212, #8518, #8623 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8213 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8298 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #8214, #8223, #8265, #8297, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8215, #8246, #8307, #8321, #8428, #8501, #8606, #8637, #8650, #8653, #8676, #8677, #8711, #8724, #8762, #8764 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.7 | #8737 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #8216, #8277, #8285, #8411, #8484, #8488, #8533, #8601, #8634, #8662, #8699, #8700, #8766 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=K, soglia 0.7 | #8597 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #8217, #8400 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8222, #8474, #8492, #8493, #8753, #8754 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8592 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #8226, #8227 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228, #8233 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8238 `K <- (Al<=1.1, Ba<=0, Ca<=2, ID<=12, Si<=0.4, Type<=0) [RHS<=0.7]` | #8585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8701 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.2) [RHS<=0.7]` | #8241, #8704 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8242, #8707 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8703 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #8243, #8628, #8629 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8422, #8450, #8639, #8709 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8748 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8256, #8449, #8749 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8251, #8316, #8317, #8448, #8638, #8744 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8258, #8697, #8698, #8746, #8747 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8253, #8325, #8640, #8710 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8408, #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8593 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8319, #8378 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311, #8689 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8283, #8300, #8320, #8323, #8414, #8527, #8579 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8270, #8288, #8312, #8313, #8412, #8571, #8581, #8742 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8272, #8523, #8526, #8544 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8481 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #8273, #8485, #8524, #8531, #8541, #8546, #8551, #8552, #8553, #8673, #8769 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8274 `K <- (Ba<=0, Mg<=1.2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8286, #8596, #8632 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8276, #8284, #8599 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8278, #8349, #8421, #8641 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8619 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #8279, #8513, #8630, #8631 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8290 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #8292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8364, #8365, #8517 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8302 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.7]` | #8607 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8309 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.2) [RHS<=0.7]` | #8389, #8393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8644 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #8314, #8369, #8374, #8633, #8684, #8765 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8315 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8554 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8324 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #8445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8405 `K <- (Al<=0.1, Na<=0.4, Si<=0.2, Type<=1) [RHS<=0.7]` | #8328, #8739 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8436 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8333 `K <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8335, #8356, #8415, #8663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8355 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8336, #8718 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8337, #8338, #8340, #8514 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8339 `K <- (Al<=0.1, Ca<=1, ID<=12, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8515, #8615 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8346, #8452, #8453, #8476 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8657 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8567 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=0.7, Na<=1.1) [RHS<=0.7]` | #8362, #8563, #8566 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8368, #8371, #8423, #8425, #8444, #8720 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8375 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8376, #8540, #8548 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8379 `K <- (Al<=0.1, Ba<=1, Ca<=5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8381 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8557 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8387 `K <- (Ca<=1, ID<=1, Si<=1.2) [RHS<=0.7]` | #8621, #8758 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8580 `K <- (Ca<=0, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=0.7]` | #8395 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8403, #8738 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8745 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #8404, #8635, #8642, #8652, #8691, #8712 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8427 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8409, #8675 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8417, #8560 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8419 `K <- (Al<=0, Ba<=0, Mg<=1.2) [RHS<=0.7]` | #8683 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8686 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #8447, #8532, #8647 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8451 `K <- (Al<=0.8, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8456 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8457, #8462, #8656 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8463, #8465 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542, #8589 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8500 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #8752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8614 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8511 `K <- (Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.7]` | #8648, #8725 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8726 `K <- (Ca<=0, Si<=0.3, Type<=0) [RHS<=0.7]` | #8529, #8530 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8671, #8672 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8550 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8543, #8573, #8602 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8555 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8586 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8679 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #8587, #8590 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8685 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #8595 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8610 `K <- (Al<=0, Ca<=1, Mg<=1.2) [RHS<=0.7]` | #8643, #8688 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8616 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=12, Na<=0.6) [RHS<=0.7]` | #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8694 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #8665 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8668 `K <- (Ba<=0, Ca<=2, ID<=6, Si<=0.8, Type<=0) [RHS<=0.7]` | #8734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8705 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9104 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9318, #9319, #9529 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8774 `K <- (Al<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #8778, #8806, #8844, #8852, #8863, #8869, #8904, #8942, #8974, #9022, #9028, #9077, #9116, #9167, #9238, #9264, #9403, #9631, #9704 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9026, #9692 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8864, #8865, #8907, #8908, #8947, #8950, #8980, #8981, #8985, #8986, #9024, #9033, #9039, #9112, #9127, #9173, #9182, #9184, #9186, #9188, #9230, #9231, #9234, #9417, #9418, #9419, #9420, #9421, #9425, #9426, #9431, #9445, #9446, #9448, #9488, #9489, #9490, #9491, #9492, #9495, #9496, #9497, #9498, #9499, #9501, #9502, #9521, #9558, #9597, #9598, #9622, #9623, #9624, #9655, #9656, #9684 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.6 | #9395 `K <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8779, #8811, #8882, #8885, #8887, #8920, #9035, #9037, #9099, #9128, #9269, #9334, #9507, #9511, #9535, #9536, #9657, #9669 | condizione ridondante × 15; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9429 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #8919, #9038, #9131, #9177, #9503 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8782 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #8884, #8892, #8953, #8979, #9005, #9181, #9239, #9297, #9351, #9691 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8785 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8843, #8851, #8941, #8972, #8996, #9139, #9300, #9565 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8786, #8788, #8799, #9065, #9218, #9225, #9235, #9245, #9518 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #9086 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8787, #8802 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8789, #8900, #9057, #9367 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8790, #8793, #9056, #9255 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8791 `K <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #8792, #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8795, #8862, #8901, #9012, #9058, #9517 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #8798, #9223, #9259, #9366, #9685 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8925 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #8797, #8841, #8848, #8855, #8868, #8870, #8946, #9021, #9027, #9031, #9098, #9151, #9190, #9242, #9293, #9294, #9295, #9341, #9342, #9343, #9353, #9392, #9409, #9452, #9461, #9463, #9464, #9475, #9476, #9480, #9541, #9564, #9576, #9584, #9586, #9603, #9611, #9701, #9706 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8800, #8803, #8902, #9063, #9096, #9360, #9364 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8927 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #8805, #8933, #9545 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8807, #9451 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9166 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #8808, #8838 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8809, #8877, #8881, #9036, #9101, #9168 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8810 `K <- (Al<=0, Ba<=0, Mg<=1.2, Na<=0.5) [RHS<=0.6]` | #8874, #8878, #9100 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8813 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8886, #9273 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8820 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8814, #8824, #8938, #9390, #9457, #9559 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8834, #8835, #8861, #9202 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #9213, #9519, #9522, #9621 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #8818, #9369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8898, #8940, #8994, #9007, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8821 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #9233, #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #9095, #9115, #9447, #9585, #9699 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9206 `K <- (Ba<=0, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #8825, #9204 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9214, #9226 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #8827 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9372 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #8828, #8857, #9371, #9374, #9383 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #8858 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8830 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #9378, #9379 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8831, #8836, #9000, #9002, #9296, #9373, #9380, #9562, #9600 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8833 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8832, #9209, #9210, #9465, #9467, #9514 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #8837 `K <- (Al<=0, Ba<=0, Mg<=1.2, Type<=3) [RHS<=0.6]` | #9493 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9120 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9453 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #8840, #9124, #9125, #9310, #9393, #9411, #9442, #9593 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #8845, #9577, #9605 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8846 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #8847, #8849, #9084, #9161, #9578 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9080, #9614 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #8854, #9085 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8856 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #8987, #9091, #9250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9398 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #8859, #9400, #9401 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9435 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8958 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9232 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #8871, #9432, #9689 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9543 `K <- (Al<=0, Mg<=1.2, Na<=0.5, Type<=4) [RHS<=0.6]` | #8873 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9588 `K <- (Al<=0, Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.6]` | #8875, #9032 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8880 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #8876, #9103 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #8883, #9707 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9687 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8888, #8890, #9003, #9207, #9389, #9454, #9458 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9004 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #8889, #9222, #9474 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8891, #9200, #9385 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #9006, #9386, #9690 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8894 `K <- (Al<=0.2, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #9251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9059, #9243, #9257 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8899 `K <- (Al<=1.2, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #9008, #9459 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8905 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #8943, #8993, #9047, #9192, #9345, #9512, #9587 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8909 `K <- (Ca<=0, Mg<=0.4, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #8936, #9412 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8910, #9654 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #8914, #8935, #9547, #9548, #9638, #9639 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9281 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #8921, #9664 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9436, #9555 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9557 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #8926, #9630 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9546 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8928, #9544 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9634 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.6]` | #8930, #8934, #9635 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8932 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #9556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8939 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #8995, #9208, #9455, #9563 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9433 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8957 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8955, #9434, #9523 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9118 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #8956, #9117, #9438, #9482, #9483, #9484, #9524 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959, #9067, #9414 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9136 `K <- (Al<=0.5, Na<=1.2, Si<=0, Type<=3) [RHS<=0.6]` | #8961, #8970, #9567, #9571, #9572, #9574, #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9265 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #8962, #9176, #9179, #9506, #9551, #9554 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8965 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #9150, #9534 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8967 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.6]` | #9019, #9311, #9312, #9314, #9348, #9350, #9450 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9072, #9552 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9659 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #8969, #9189 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9550 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #8971, #9145, #9146, #9170 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9175, #9415, #9422 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9695 `K <- (Ba<=1, ID<=3, Na<=0.2, Si<=1.2) [RHS<=0.6]` | #8988, #9254, #9693 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9220 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9479 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #8991, #9227, #9240, #9241, #9244, #9462, #9602, #9610 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #8992 `K <- (Al<=1, Ba<=0, Ca<=1, ID<=12, Mg<=0.1, Type<=0) [RHS<=0.6]` | #9399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #9560 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9009 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.2, Na<=0.9, Si<=1.2) [RHS<=0.6]` | #9011, #9285 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9010 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.2) [RHS<=0.6]` | #9286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9508 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9016 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9109 `K <- (Al<=0.5, Ba<=0, Fe<=0, ID<=5, Mg<=1.2) [RHS<=0.6]` | #9023, #9110 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9029 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #9191, #9337, #9427, #9537, #9575 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9034, #9068, #9069, #9640 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9666 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9040, #9074, #9333, #9650, #9683 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9045 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9108, #9665 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9289 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9048, #9408, #9526 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9075 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #9050, #9229 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9361, #9626 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9052 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9055 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9060, #9061, #9246, #9247 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9542 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #9076, #9581 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9081 `K <- (Ca<=1, ID<=12, Na<=0, Si<=1.2) [RHS<=0.6]` | #9087, #9187, #9262, #9298, #9387, #9504, #9696 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9354 `K <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=0.6]` | #9083, #9236, #9346, #9486, #9591, #9604, #9702 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9263 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9089, #9700 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9365, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9469 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=6, Na<=0.3) [RHS<=0.6]` | #9097, #9376 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9106, #9140, #9322, #9528 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9122 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #9119, #9437, #9481, #9485, #9525, #9527 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9309 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9123, #9440 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #9135, #9402, #9613 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9323 `K <- (Al<=0.5, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9141 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9172 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #9142, #9324 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9143, #9169, #9530, #9549, #9553 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9144, #9326, #9531, #9644 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9148, #9330, #9532, #9648 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9149 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #9533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9152 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9355, #9629 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #9162, #9357 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9358 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #9154, #9155, #9356 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9156, #9157, #9160, #9561, #9627 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9158, #9159, #9359, #9580, #9582 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9196 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #9197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9637 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9211 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9382, #9468, #9515 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9219 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9217, #9221 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9224 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9249 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9363, #9606 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9694 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9256, #9261, #9697 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9266 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9299, #9444 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9404 `K <- (Ba<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #9268, #9271, #9347, #9349 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #9307, #9316, #9394 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9284 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9678, #9681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9292 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #9352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9301 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9305, #9306 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9302 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9303 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.9) [RHS<=0.6]` | #9304, #9441 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9329 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9645, #9647 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9674 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9335, #9652 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9466 `K <- (Al<=0.6, Ba<=0, Ca<=2, ID<=5, Na<=0.8) [RHS<=0.6]` | #9370, #9381, #9384, #9520 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9391 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #9473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9407 `K <- (Al<=0, Ca<=1, Mg<=1.2, Type<=3) [RHS<=0.6]` | #9494, #9589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9423 `K <- (Al<=0.8, Ba<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #9428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9538 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9478 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #9601, #9607 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9625 `K <- (Al<=1, Ca<=1, ID<=5, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #9628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9632 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9649 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9969 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #9708, #9751, #9757, #9758, #9801, #9808, #9832, #9848, #9849, #9927, #9953, #9954 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9733, #9943 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9770, #9803, #9820, #9944, #9963 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #9711 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #9712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9728 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #9713, #9714, #9715, #9716, #9720, #9723, #9725, #9726, #9732, #9735, #9736, #9737, #9739, #9740, #9743, #9747, #9748, #9749, #9750, #9752, #9753, #9756, #9759, #9760, #9761, #9762, #9764, #9765, #9766, #9767, #9771, #9773, #9775, #9781, #9783, #9784, #9785, #9789, #9797, #9798, #9799, #9800, #9805, #9806, #9809, #9810, #9812, #9813, #9814, #9816, #9817, #9819, #9821, #9823, #9824, #9825, #9826, #9829, #9830, #9831, #9835, #9836, #9845, #9852, #9853, #9854, #9861, #9869, #9876, #9882, #9890, #9893, #9894, #9908, #9914, #9926, #9934, #9946, #9947, #9948, #9958, #9965, #9966, #9971, #9972, #9973 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.5 | #9962 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9717, #9815, #9838, #9840, #9842, #9909, #9913, #9964 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9955 `K <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9719, #9722, #9844, #9850, #9925, #9936 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9959 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9721, #9738, #9755, #9834, #9843, #9858, #9912, #9924, #9935, #9960 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #9724 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #9782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9731 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #9792, #9868, #9888, #9896, #9918, #9922, #9940 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9734 `K <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9742 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #9786, #9864 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9744 `K <- (Al<=1.1, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9807, #9899 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9930 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9745, #9772, #9902 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9769 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #9746, #9931 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9754, #9905 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9768 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #9811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9777 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9779 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #9919, #9939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9780 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9920, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9804 `K <- (Al<=0, ID<=8, Mg<=1.2, Na<=0.5) [RHS<=0.5]` | #9787, #9788, #9837, #9839, #9906, #9907, #9949, #9950, #9951, #9974, #9975 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9970 `K <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.5]` | #9822, #9841, #9857, #9862, #9870, #9877, #9881, #9884, #9892, #9901, #9911, #9945 | condizione ridondante × 12 |
| RHS=K, soglia 0.5 | #9828 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #9851, #9860, #9866, #9887, #9929, #9933, #9937, #9957, #9967, #9968 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9847 `K <- (Ca<=2, ID<=3, Na<=0, Si<=1.2) [RHS<=0.5]` | #9833, #9855, #9859, #9863, #9871, #9880, #9883, #9891, #9897, #9910, #9915, #9932, #9952, #9961 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9886 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #9976 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #10094, #10100, #10167 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #9977 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #10052, #10071, #10091, #10159 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #9978 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #9980, #9983, #9993, #9995, #9997, #9999, #10002, #10005, #10007, #10009, #10011, #10013, #10019, #10021, #10022, #10025, #10027, #10029, #10030, #10032, #10035, #10040, #10043, #10051, #10055, #10057, #10061, #10063, #10064, #10068, #10072, #10073, #10075, #10076, #10089, #10090, #10092, #10093, #10097, #10110, #10111, #10115, #10117, #10119, #10123, #10127, #10131, #10132, #10134, #10136, #10138, #10144, #10147, #10149, #10150, #10156, #10160, #10161, #10162, #10163, #10169, #10173, #10174, #10176, #10177 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #9979 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #9982, #9985, #9994, #9996, #9998, #10001, #10004, #10006, #10008, #10010, #10012, #10018, #10020, #10024, #10026, #10028, #10031, #10033, #10037, #10041, #10047, #10054, #10056, #10060, #10062, #10067, #10070, #10082, #10101, #10104, #10112, #10121, #10130, #10133, #10137, #10148, #10151, #10175, #10178 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #9981 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #10085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10079, #10080, #10102, #10103, #10105, #10106, #10107, #10108, #10122 | condizione ridondante × 9 |
| RHS=K, soglia 0.4 | #10059 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #9986, #9990 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #10171 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #9987, #10034, #10165 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #9991 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #10058 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10023 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #10164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10038 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #10141, #10145 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10099 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0) [RHS<=0.4]` | #10065, #10125, #10126, #10166, #10170 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #10168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10116 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10297 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #10179, #10181, #10182, #10183, #10185, #10186, #10187, #10188, #10194, #10195, #10197, #10198, #10199, #10202, #10204, #10205, #10206, #10208, #10213, #10214, #10216, #10217, #10218, #10219, #10220, #10221, #10223, #10224, #10225, #10227, #10228, #10230, #10231, #10233, #10234, #10235, #10242, #10244, #10246, #10249, #10250, #10252, #10254, #10255, #10260, #10263, #10264, #10265, #10266, #10272, #10273, #10274, #10276, #10277, #10280, #10286, #10288, #10289, #10290, #10294, #10295, #10296, #10305, #10307, #10308, #10309, #10311, #10313, #10315, #10320, #10322, #10323, #10324, #10325 | condizione ridondante × 74 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10201, #10215, #10241 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10189 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #10190, #10209, #10226, #10299 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10192 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10222, #10314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10319 `K <- (Al<=0.8, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10193, #10210, #10211, #10251, #10275, #10298, #10300, #10306, #10310, #10318 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.3 | #10232 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #10236, #10267, #10278 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10240 `K <- (Al<=0, ID<=4, Mg<=1.2, Na<=0.5) [RHS<=0.3]` | #10248, #10253, #10321 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10326 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #10327, #10328, #10330, #10334, #10337, #10339, #10342, #10345, #10350, #10353, #10355, #10358, #10362, #10365, #10368, #10371, #10376, #10378, #10382, #10386, #10389, #10392, #10395, #10397, #10401, #10409, #10411, #10413, #10416, #10418, #10421, #10423, #10425, #10428, #10433, #10438, #10440, #10442, #10446, #10448, #10456, #10459, #10464, #10466, #10467, #10469, #10474, #10475, #10479, #10482, #10486, #10491, #10497, #10507, #10512, #10518, #10521, #10524, #10527, #10531, #10536, #10542, #10546, #10552, #10557, #10562, #10563, #10565, #10567 | condizione ridondante × 65; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #10329 `K <- (Al<=0.8, ID<=1, Na<=0) [RHS<=0.2]` | #10333, #10335, #10338, #10340, #10343, #10349, #10352, #10354, #10357, #10360, #10363, #10366, #10369, #10372, #10377, #10379, #10384, #10387, #10390, #10393, #10399, #10404, #10410, #10414, #10417, #10420, #10422, #10424, #10427, #10430, #10435, #10443, #10444, #10450, #10457, #10463, #10472, #10477, #10480, #10483, #10487, #10495, #10500, #10510, #10517, #10520, #10523, #10526, #10530, #10535, #10540, #10554, #10568 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10344, #10346, #10381, #10383, #10398, #10405, #10408, #10516 | condizione ridondante × 9 |
| RHS=K, soglia 0.2 | #10431 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #10347, #10348, #10432, #10460, #10461, #10556 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10361 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10364, #10367, #10370, #10385, #10388, #10391, #10394, #10396, #10400, #10402, #10412, #10426, #10429, #10434, #10439, #10441, #10445, #10447, #10455, #10458, #10462, #10465, #10476, #10490, #10496, #10504, #10511, #10528, #10533, #10541, #10545, #10550, #10555, #10561, #10564, #10566, #10570 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=K, soglia 0.2 | #10505 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #10449, #10451 | condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10478, #10481, #10485, #10488, #10494, #10499, #10509, #10513, #10519, #10522, #10525, #10529, #10532, #10534, #10537, #10543, #10548, #10553, #10559, #10569 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.2 | #10551 `K <- (Al<=0.4, ID<=5, Na<=0.3, Si<=0) [RHS<=0.2]` | #10558, #10560 | condizione ridondante × 2 |
| RHS=K, soglia 0.1 | #10571 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #10572, #10575, #10580, #10581, #10585, #10589, #10593, #10594, #10595, #10596, #10597, #10604, #10613, #10616, #10624, #10626, #10628, #10641, #10643, #10650, #10660, #10670, #10680, #10683, #10685, #10687 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #10674 `K <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0) [RHS<=0.1]` | #10599, #10602, #10603 | condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #10612 `K <- (Ca<=2, ID<=1, Na<=0, Si<=0.7) [RHS<=0.1]` | #10618, #10625, #10627, #10629, #10642, #10656, #10664, #10669, #10679, #10684, #10686, #10688 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=K, soglia 0 | #10691 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #10692, #10694, #10696, #10697, #10701, #10703, #10704, #10706, #10708, #10710, #10716, #10722, #10723, #10726, #10727, #10729, #10731, #10738, #10740, #10741, #10742, #10743, #10745, #10746 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #10752 `Ca <- (Type<=12) [RHS<=11]` | #10748, #10749, #10750, #10751 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #10755 `Ca <- (Si<=1.2) [RHS<=10]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10769 `Ca <- (Al<=1, Si<=1.2) [RHS<=9]` | #10764 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10771 `Ca <- (Al<=0.4) [RHS<=8]` | #10792 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10788 `Ca <- (Al<=1, Na<=1.2) [RHS<=8]` | #10774, #10787 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10776 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10782 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10837 `Ca <- (ID<=12, K<=0.4, Na<=0.8) [RHS<=7]` | #10793, #10840 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10795 `Ca <- (Al<=0.8, Na<=1.2, Si<=1.2) [RHS<=7]` | #10843, #10844, #10863 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10852 `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10796, #10800, #10824, #10830 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10825 `Ca <- (K<=1.2, Na<=0) [RHS<=7]` | #10799, #10833 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10803 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #10806, #10808 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10804 `Ca <- (Ba<=0, K<=1.2, Si<=0.7) [RHS<=7]` | #10823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10812 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #10811, #10838, #10839 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10858 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #10818 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10820, #10822 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10826 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #10827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10828 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #10829, #10864 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10845 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11004 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #10867, #10956 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910, #10967 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10896 `Ca <- (Al<=0.2, Ba<=0, Si<=1.1) [RHS<=6]` | #10872, #10968, #10991 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10873 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #10969, #10998 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10875 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #10874, #10880 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11008 `Ca <- (Na<=1, Si<=0.2, Type<=4) [RHS<=6]` | #10878, #10921 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10882 `Ca <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=6]` | #10929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10943 `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=6]` | #10883, #10884, #10935, #10964, #10966, #10979, #10986 | sbilanciata × 7 |
| RHS=Ca, soglia 6 | #10885 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #10903, #10960 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886, #10887, #10889, #10892, #10936, #10947, #10948 | condizione ridondante × 7 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10888, #10890, #10973 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10891 `Ca <- (Al<=0.8, K<=1.2, Na<=0.5, Si<=1.2) [RHS<=6]` | #10946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10898 `Ca <- (K<=0.5, Na<=1.2, Si<=1.2, Type<=0) [RHS<=6]` | #10994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10899, #10988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10900, #10923, #10940, #10984, #11000 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #10901 `Ca <- (Ba<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10959 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10915 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=6]` | #10963, #10976 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10916, #10934, #10938, #10941, #10950, #10981 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10920 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #10980 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10965 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10944 `Ca <- (Al<=1.2, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #10945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10952, #10953 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10954 `Ca <- (Al<=0.7, Na<=1.2, Si<=1.2, Type<=1) [RHS<=6]` | #10955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10997 `Ca <- (Al<=0.4, K<=0.4, Si<=1.1, Type<=4) [RHS<=6]` | #10970, #10971, #10996 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10985 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #10992 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11087 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #11011, #11155 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11012, #11260 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11013, #11141, #11158, #11283 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11014, #11016, #11086 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11088 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #11015, #11160 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11289 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #11021, #11029, #11056, #11195, #11227, #11228 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11025 `Ca <- (Al<=0.4, Na<=0, Si<=1.2) [RHS<=5]` | #11078, #11097, #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11027, #11204 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11028, #11130 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11177 `Ca <- (Al<=0.1, Mg<=1.2, Type<=4) [RHS<=5]` | #11032, #11239 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11094, #11147, #11171, #11240, #11267, #11285, #11286, #11287 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11178 `Ca <- (K<=1, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=5]` | #11036, #11051, #11052, #11053, #11095, #11144, #11150, #11152, #11263 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11109, #11117 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11042, #11043 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11104, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11145, #11175, #11220, #11222 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11143 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #11046, #11151, #11179, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11047 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #11211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11048 `Ca <- (ID<=12, K<=0.5, Si<=0.2) [RHS<=5]` | #11128, #11275, #11279 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11050, #11120, #11137, #11174 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11058 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #11057, #11065, #11181 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11059, #11068, #11182 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11063, #11185 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11066 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #11187, #11198 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11067, #11069, #11188, #11189, #11224 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11070, #11073, #11074, #11234 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11235 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #11071, #11072, #11075, #11077, #11233, #11236 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11081 `Ca <- (K<=0.5, Na<=1.2, Si<=0, Type<=0) [RHS<=5]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082, #11093 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11084, #11085, #11091, #11092, #11121, #11122, #11194, #11249 | condizione ridondante × 8 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11274 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11157, #11259 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11110 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #11238 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11213 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11112 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11221, #11268, #11284 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11225, #11291 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11165, #11253 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11133 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #11184 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11134 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11161 `Ca <- (K<=0.2, Mg<=1.2, Type<=3) [RHS<=5]` | #11146, #11202, #11219, #11223, #11266 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11218 `Ca <- (Al<=1, ID<=12, Mg<=1.2) [RHS<=5]` | #11168, #11270 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11190 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11199, #11200 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11212 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=5]` | #11230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11248 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11244, #11246, #11247 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11273 `Ca <- (Al<=0.3, ID<=12, Na<=0.6, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | #11293, #11308, #11310, #11324, #11352, #11373, #11380, #11383, #11386, #11413, #11433, #11434, #11443, #11444, #11446, #11447, #11449, #11468, #11473, #11474, #11481, #11484, #11496, #11514, #11544, #11594, #11595, #11597 | condizione ridondante × 18; sbilanciata × 10 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11472 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #11296, #11321, #11363, #11518 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11520 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11410, #11605 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586, #11589 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11451 `Ca <- (K<=1.2, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=4]` | #11309, #11338, #11381, #11401, #11469, #11485, #11528, #11530, #11552, #11555, #11588, #11596 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #11450 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=4]` | #11311, #11337, #11379, #11382, #11513 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11316 `Ca <- (Mg<=1.2, Si<=1.2, Type<=0) [RHS<=4]` | #11527 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11375, #11411, #11445, #11529, #11553, #11554 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11334 `Ca <- (Al<=1, Ba<=0, Mg<=0.7, Si<=1.2) [RHS<=4]` | #11323, #11332, #11385, #11414 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11326 `Ca <- (Al<=1, Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #11400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11327 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11328, #11398 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11593 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11329, #11590 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11335 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #11330, #11384, #11387 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11331 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #11333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11517 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #11339, #11408, #11486, #11522 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11341 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11346, #11369, #11416, #11499 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11342, #11344 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11345 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #11366, #11415, #11423 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11489 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #11347 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11601 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #11348 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11367 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=3) [RHS<=4]` | #11350, #11599 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11419, #11426, #11427, #11428, #11429, #11430, #11431, #11500 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11354, #11359, #11422 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425, #11572 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11362, #11424 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11376 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #11364, #11365, #11575 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11477, #11551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11371 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11388 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #11582, #11608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11532, #11534, #11562 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11392 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11533 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11535 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=1) [RHS<=4]` | #11395, #11465 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11407, #11523, #11602 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11557 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=4]` | #11399, #11402 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11406 `Ca <- (Al<=1, ID<=11, Si<=0) [RHS<=4]` | #11580 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11409 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11412 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #11509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11510 `Ca <- (Al<=1.2, Mg<=1.2, Si<=1.2, Type<=1) [RHS<=4]` | #11435, #11482, #11492, #11512 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11560 `Ca <- (Al<=0.4, K<=1, Mg<=1.2, Na<=1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11549, #11558, #11561, #11564, #11567 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11448, #11493, #11550, #11556, #11565, #11566, #11584 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455, #11600 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11491 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #11454, #11516 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11475, #11476, #11478 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11574 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #11506 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11583 `Ca <- (Ba<=1, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11531, #11545 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11540 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=1.2) [RHS<=4]` | #11536, #11578 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11541 `Ca <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.9) [RHS<=4]` | #11537, #11576 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11610 `Ca <- (Al<=0, ID<=12, Na<=0.3) [RHS<=3]` | #11628, #11799 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11612, #11796, #12013, #12160 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11613 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #11616, #11622, #11840, #11909, #11976, #12107, #12246, #12256 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11675, #11681, #11905, #11937, #11967, #11982, #12073, #12199, #12359, #12433 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #11807, #12026, #12042, #12305, #12360, #12399, #12459 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11619, #11624, #11908, #12253 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11984 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11620, #11626, #11640, #11914, #11962, #12022, #12096, #12102, #12217, #12222, #12248 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #11621, #11729, #12366, #12457 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12207 `Ca <- (K<=1.2, Mg<=1.2, Na<=0) [RHS<=3]` | #11623, #12098, #12307, #12361, #12362, #12396 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12227 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=3]` | #11625, #11989, #12018, #12276 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629, #12411 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12115, #12168, #12238 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11634 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #12052 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11635 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #11726, #11742, #12380, #12388 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11761, #11920, #12395, #12462, #12463, #12464 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11686, #11845, #11881, #12387, #12392, #12393 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11673 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #11639, #11926, #11994 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11641, #11795 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12183 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #11644 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #12228 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12185 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #11647, #11648, #11649 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12470 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #11650, #12186 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651, #12472 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12309 `Ca <- (ID<=12, K<=1.2, Na<=1, Si<=0.1) [RHS<=3]` | #11653, #11712, #12008, #12318 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11873, #12002, #12007 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12317 `Ca <- (ID<=12, K<=1.2, Na<=0.8, Si<=0.2) [RHS<=3]` | #11655, #11656, #12006, #12316 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11657 `Ca <- (ID<=12, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #12324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11954 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #11658, #12070, #12323 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11661, #11725, #12367, #12368, #12397 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11662 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #12369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12128 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #11663, #11665, #11667, #11728, #11753, #11998 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11674 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #11664 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11666, #11717, #11718, #11743, #11744, #12000 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11668 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #11931, #11934, #11948, #12385 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11670, #11671, #11786, #11792, #11793, #11964, #12049, #12054, #12055, #12057, #12058, #12235, #12237, #12304, #12479, #12480 | condizione ridondante × 17 |
| RHS=Ca, soglia 3 | #11936 `Ca <- (Al<=0.1, K<=0.5, Mg<=1.2, Si<=0.9) [RHS<=3]` | #11676, #12074, #12487 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11678, #12077 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11949 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=3]` | #11680, #12075, #12080, #12455 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11682, #12123, #12489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12473 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11705, #11764, #11768, #11778, #11860, #11861, #12279 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11695 `Ca <- (Ba<=1, Mg<=0.7, Na<=1, Si<=1, Type<=2) [RHS<=3]` | #11688, #12153, #12195, #12339 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11691, #11692, #11834, #11890, #11892 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12273 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.7, Si<=0.9) [RHS<=3]` | #11693, #11699, #11773, #11856, #11865, #12021, #12284 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12076, #12432 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11696, #12194, #12327, #12328, #12329, #12338 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11697, #11833, #11858, #11870, #12017, #12099, #12346 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11698, #11830, #11859, #11867, #11869, #12045, #12343, #12348, #12429 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12014 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11700 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11704, #11871, #11885, #11945 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12016 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11702, #11882, #11941, #12078 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11706, #11829, #11843, #11862, #11863, #11864, #12285, #12342, #12344, #12484, #12492, #12495 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11707 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=3]` | #12005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11708, #11709, #11874, #12313, #12326 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12421 `Ca <- (Al<=0.5, ID<=9, K<=1.2, Si<=0.3) [RHS<=3]` | #11710, #11803, #12423 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #11711, #12003, #12004, #12401, #12419, #12422 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12321 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #11713, #11875, #12165 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #11738, #12171 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12174 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #11716, #12173 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11719, #11720, #12001 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721, #11747, #11749, #11750, #11751, #11933, #12135, #12148 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #11722, #11723, #11727, #11737, #11755, #11756, #12138, #12142, #12143 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #11732, #12216, #12280, #12491 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11735, #11736 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11921 `Ca <- (Al<=0.5, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11928, #12137, #12140, #12147 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11745 `Ca <- (Al<=0.2, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11746 `Ca <- (Al<=0.2, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11932 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #12389, #12452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #12451 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11759 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #12376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11777 `Ca <- (Ba<=1, K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=3]` | #11763, #11770, #11772, #11847, #11849, #11850, #11852, #11853, #12033, #12091, #12337 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12267 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=3]` | #11766, #11769, #11810, #11812, #11818, #11822, #11823, #11826, #11827, #11836, #11841, #11851, #11886, #11887, #12095, #12266, #12268, #12431 | condizione ridondante × 15; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12085 `Ca <- (Al<=1.2, Ba<=2, Mg<=0, Na<=1.2, Si<=0.9) [RHS<=3]` | #11767, #12083, #12086 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12290 `Ca <- (K<=0.9, Mg<=1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11771, #11813, #11835, #11848, #12272 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11831 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #11774, #11832, #12201, #12494 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12023 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #11775, #12100 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #11839, #12025, #12106 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12063 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #11780, #12229, #12478 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12474 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #11781, #12048 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12161 `Ca <- (Al<=0.1, ID<=12, K<=0.2, Na<=1.2) [RHS<=3]` | #11783, #12010, #12408 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12056 `Ca <- (ID<=2, K<=1.2, Mg<=1, Na<=1.2) [RHS<=3]` | #11784, #12109, #12236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11785, #11790, #12402, #12404, #12481 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11787 `Ca <- (Al<=1.2, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=3]` | #11789, #12111 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12405 `Ca <- (Al<=0.3, ID<=11, K<=1.2, Si<=0.3) [RHS<=3]` | #11797, #12180 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12415 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=0.7) [RHS<=3]` | #11800, #12182 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12417 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.6) [RHS<=3]` | #11801, #12413, #12416 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11802 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11804 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12060 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #11805, #12061, #12164, #12420, #12424 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12027 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #11806, #12066, #12126 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11977 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.6, Na<=0.9) [RHS<=3]` | #11809, #11819, #11901, #12093, #12364, #12365, #12439, #12466 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12403 `Ca <- (Ba<=0, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=3]` | #11811 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11814, #11815, #11894, #11898, #11903, #11907, #12242, #12332, #12335, #12437, #12446 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11816, #11897, #11902, #11906, #11978, #11981, #11992, #12245, #12247, #12262, #12336, #12373, #12436, #12440 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12225 `Ca <- (K<=0.2, Mg<=1.2, Na<=1, Type<=2) [RHS<=3]` | #11817, #11866, #11878, #12219, #12241, #12243, #12251, #12252, #12271, #12295, #12372, #12485 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11820 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #11824, #12094, #12192, #12493 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | #11821, #12155, #12193 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #11842, #12283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12430 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #11828, #11877, #12043, #12044, #12196, #12200, #12341 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12105 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #11838, #12084, #12088, #12089, #12092, #12264, #12448 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #11844, #12150, #12363 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11846, #11988, #12101, #12206, #12294, #12354, #12394, #12460, #12461 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11880 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #11854, #11855, #11879 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11868, #12345, #12349 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12428 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #11872, #11876, #12151, #12154, #12156, #12204 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11960, #11973, #11979, #12047, #12221, #12441, #12442, #12443, #12490 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12351 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #11888, #11889, #12189, #12203, #12239, #12240, #12353, #12379, #12482 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #11910, #11911, #12249, #12257, #12258, #12259 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #11895 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=1.2, Type<=2) [RHS<=3]` | #11893, #12330, #12331, #12333 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12263 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.9, Na<=1.2, Type<=1) [RHS<=3]` | #11896, #11899, #12244, #12254, #12255, #12334, #12486 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12090, #12438 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11966 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #11904, #11912, #11968, #11987, #12434, #12445 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #11913, #12218, #12260, #12435, #12447 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12261 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.3, Na<=0.7, Type<=2) [RHS<=3]` | #11915, #12169 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11917 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12175 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11924 `Ca <- (Al<=0.2, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #12453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12269 `Ca <- (K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11935, #11943, #11946, #11947 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11942 `Ca <- (Al<=1, K<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #12383, #12386, #12400 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #11944 `Ca <- (Al<=0.9, K<=1.1, Mg<=1.2, Si<=0) [RHS<=3]` | #12381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #12062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11957, #12130 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11990 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11961, #11965 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11985 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11963, #11980, #11991, #12226, #12444 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11997 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #11999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12315 `Ca <- (ID<=12, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=3]` | #12012, #12322 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #12087, #12215, #12277, #12292 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #12031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12039 `Ca <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12497 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #12059, #12064, #12214, #12325, #12409 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #12312, #12418 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12082 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #12190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12281 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #12097, #12103 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12114 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.2, Na<=1.1) [RHS<=3]` | #12112, #12167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12129 `Ca <- (K<=1.2, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #12145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12198 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1, Type<=2) [RHS<=3]` | #12152 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12308 `Ca <- (ID<=12, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #12157, #12320 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12298 `Ca <- (ID<=12, Mg<=0.2, Na<=0.2) [RHS<=3]` | #12159, #12311 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12163 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.2) [RHS<=3]` | #12414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12181 `Ca <- (Al<=0.8, Ba<=0, ID<=12, Si<=0) [RHS<=3]` | #12188, #12406 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12384 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #12197, #12355 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #12410 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #12250 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12352 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=3]` | #12382, #12488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12425 `Ca <- (Al<=1, ID<=11, K<=1.2, Si<=0) [RHS<=3]` | #12426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12449 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=3]` | #12458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #12509, #12513, #12643, #12796, #13606, #13607, #13610, #13718, #13719, #13958, #14015, #14016, #14021, #14024 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12501 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #12512, #12641, #12847, #12852, #13261, #13262, #13265, #13359, #13602, #13608, #13962, #13965, #14019, #14022, #14023 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #12504 `Ca <- (Al<=0.1, ID<=2, Na<=1.2) [RHS<=2]` | #13611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13639 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #12853, #13102, #13876, #13961 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12506, #12510, #13696, #13945, #14017 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #12630, #13649, #13869, #13871 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13605 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.1) [RHS<=2]` | #12508, #12646 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12511, #12845, #13949, #13970 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12793 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #12515, #13295, #13534, #13681, #13740 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12516, #12953, #13893 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12818, #12831, #12834, #13285, #13286, #13296, #13888, #13983, #14065 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12519, #12563, #12588, #12590, #12592, #12593, #12823, #12824, #13685, #13688, #13689, #13745, #13746, #13890 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12811 `Ca <- (Al<=0.8, ID<=6, Mg<=1.2, Na<=0.2) [RHS<=2]` | #12522, #12813, #13431, #13560 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12809 `Ca <- (Al<=0.5, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=2]` | #12523 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #13303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12835, #12838, #13304, #13942, #13969, #13982, #14062, #14063 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12526, #12642 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13314 `Ca <- (Al<=0.8, K<=1.2, Mg<=0, Na<=0.2) [RHS<=2]` | #12528, #12529 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12532, #13148, #13214, #13387, #13518, #13635, #13756, #13783 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12533 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=2]` | #13317, #13898 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #12534, #12782, #13004, #13213, #13277, #13320, #13379, #13421, #13638, #13903, #14038, #14043, #14046 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #13201, #13925, #14003 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12536 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #12690, #13219, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12538 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #12567, #12710, #12726, #12745, #12746, #12898, #12904, #12930, #13388, #13401, #13511, #13520 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #12689, #12727, #13006, #13212, #13221, #13222, #13270, #13276, #13325, #13331, #13397, #13637, #13785, #13792, #13907, #13908, #14013 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #13722 `Ca <- (Al<=0.5, ID<=12, Si<=0) [RHS<=2]` | #12540, #12607, #13111, #13112, #13407, #13816 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #13946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12542, #12842, #12843, #13910 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12547 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #13981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12548, #12549, #12836 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12550 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.2, Si<=0.1) [RHS<=2]` | #12837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13546 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12551, #12566 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12552, #12839, #13287 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12553, #12555, #12560, #13428, #13682, #13691, #13692, #13741, #13747 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13437 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #12554, #12805, #13436, #13446, #13448, #13687, #13698, #13707, #13744, #13809 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12556, #12644, #12814, #13301, #13536, #13625, #13657, #13684, #13739, #13815 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13750 `Ca <- (Ba<=1, ID<=12, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12557, #12558, #12647, #13658, #13694, #13699, #13807 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #12559, #12564, #13701, #13702, #13703, #13704, #13706, #13712, #13753, #13812 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12807 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #12561, #12591, #12806, #13441, #13444, #13445, #13693, #13705, #13708, #13709, #13711, #13810, #13891 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #13690, #13713, #13754 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13547 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #12565, #13551, #13553, #13554, #13555, #13751 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13450 `Ca <- (ID<=12, K<=0.3, Si<=0) [RHS<=2]` | #12569, #12576, #12764, #13258, #13259, #13266, #13350, #13579, #13617, #13626, #13646, #13805, #13806, #13878 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12760 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #12570, #12571 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12572, #12780, #12830 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12574 `Ca <- (Ba<=1, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #12573, #13236 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13254 `Ca <- (Fe<=0, ID<=9, K<=1.2, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575, #13066 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12577 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #12631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14054 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #12578, #13349 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13801 `Ca <- (ID<=1, K<=1.2, Na<=0.2) [RHS<=2]` | #12582 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #12772, #13246, #13561, #13569, #13570, #13619 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13889 `Ca <- (Ba<=1, ID<=12, K<=1.1, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #12585, #12587, #12589, #12825, #12827, #12828 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13281 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.2, Si<=1.2) [RHS<=2]` | #12586, #12826, #13278, #13280, #13288, #13290 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12594 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #13234, #13420, #13567 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12596 `Ca <- (Al<=0, K<=1.2, Na<=0.2, Type<=0) [RHS<=2]` | #12597, #12617, #12769, #12777, #13250, #13311, #13894, #14040 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12602 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Type<=2) [RHS<=2]` | #12766 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12604 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #12606, #12833, #12846, #12865, #13909 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12610 `Ca <- (ID<=10, K<=1.2, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #12844, #12936, #13249, #14091 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12611 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.2) [RHS<=2]` | #13590, #13597 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12612, #12668, #12669, #12867, #12869, #12893, #12894, #12918, #13022, #13139, #13140, #13141, #13463, #13473, #13512, #13591, #13837 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #12613, #12692, #13079 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13247 `Ca <- (Al<=0, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12614, #12621, #12917, #12957, #13517, #14090 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12615 `Ca <- (Al<=0.7, Ba<=1, K<=1, Mg<=1.2, Si<=0) [RHS<=2]` | #12868, #12931, #12963, #13143, #13180, #13596, #13667 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #13145, #13679, #14070, #14074 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13229 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #12620, #12701, #12928, #12970, #13096, #13165, #13231, #13245, #13374, #13580, #13661, #13799, #13800, #14045 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #13528 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Si<=1) [RHS<=2]` | #12622, #13666, #13933 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13371 `Ca <- (Ba<=0, Mg<=0.5, Na<=1.2, Si<=0) [RHS<=2]` | #12623, #13427, #13506, #13956, #13986 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #12625, #13423, #13531 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12628 `Ca <- (Al<=1.2, ID<=12, K<=0, Na<=0.6, Si<=1) [RHS<=2]` | #12629, #12638, #13108, #13110, #13648 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12632, #13101, #13339, #13340, #13348 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13875 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #12633, #13342 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12634, #12636, #13870 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12648 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #12635, #12637, #12645, #12650, #13103, #13107, #13260, #14020 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13885 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640, #12803 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14052 `Ca <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13352, #13881 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13872 `Ca <- (ID<=6, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #12652, #13109, #13615 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12653 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12654, #12808, #13695, #13697, #13700, #13710, #13808, #13811 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #12714, #12728, #12912, #12913, #13051, #13052, #13053, #13127 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12656, #12658, #12666, #13038, #13043, #13490, #13817, #13853 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12657 `Ca <- (Al<=1.2, Ba<=1, K<=0.4, Mg<=1.2, Na<=0.8, Si<=0.7, Type<=4) [RHS<=2]` | #12675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13197 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #12659, #12660, #12857, #13204, #13454, #13823, #13826, #13829 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13462 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.9) [RHS<=2]` | #12661, #12662, #12663, #12703, #12708, #12725, #12755, #13402, #13467, #13820 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13128 `Ca <- (Al<=1.1, K<=0.9, Mg<=0.5, Na<=0.6, Si<=1.1, Type<=1) [RHS<=2]` | #12664, #12665, #13818 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12670, #12881, #12883, #13136, #13147, #13530, #13845 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12671, #13243, #13848 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12672, #13046 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13501 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=2]` | #12674, #12731, #12732, #12733, #12739, #12743, #12749, #13031, #13034, #13050, #13055, #13056, #13488, #13495, #13500, #13503, #13504, #13508, #13819, #13856, #13857 | sbilanciata × 12; condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12954 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12676, #12978, #13077 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13727 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12677, #13074, #13115 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12678 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13849, #13855, #13862, #13867 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12680 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #12712, #12887 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13196 `Ca <- (K<=1.2, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12685, #12693, #12700, #12971, #12972, #12989, #13932, #13987, #14082 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13378 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #12682, #13205, #13519, #13630, #13831, #13832, #13916, #13917, #13920, #13922, #13996, #13998 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12684, #12716, #12730, #13019, #13513, #13833, #13834 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12687 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.7, Type<=5) [RHS<=2]` | #12722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12691, #12711, #12751, #12942, #13394, #13859, #13860 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13931, #13985 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12695, #13206, #13737 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13090 `Ca <- (K<=1.1, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12696, #13095 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13487, #13507 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #12699, #13210, #13736, #13776, #13788, #13906 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12734 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #12705, #12735, #12736, #12737, #12753, #12757, #12905, #12906, #12907, #12908, #12909, #13013, #13035, #13036, #13124, #13189, #13491, #13492, #13493, #13863 | sbilanciata × 14; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12706 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.2, Si<=1.2, Type<=3) [RHS<=2]` | #12754, #13858 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #12707, #12977, #13198, #13787, #13895 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #12709, #13209, #13218, #13628 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12862, #13010, #13011, #13054, #13064 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12738 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.2) [RHS<=2]` | #12715, #13017, #13018, #13059 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12717 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #13020 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12718 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12719 `Ca <- (Ba<=1, K<=1.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #12933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #12720, #13137, #13164, #13166, #13846, #13852 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14039 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #12995, #14047 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12921 `Ca <- (Al<=1.2, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12723, #12877, #12926, #13169, #13395, #13475 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #13377, #13484 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #13499, #13502 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13385 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.1, Si<=0) [RHS<=2]` | #12750, #13422, #13505, #13527, #13669 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13900 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.1, Type<=4) [RHS<=2]` | #12752, #12992, #12993, #12994, #13211, #13326, #13380, #13391, #14004 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13636 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #12756, #13777 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13564 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #12761, #12864, #14071, #14077 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13585 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #12762, #12767, #13622, #13623 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13795 `Ca <- (K<=1, Mg<=1.2, Na<=0.5, Si<=0) [RHS<=2]` | #12770, #12932, #12968, #12969, #13668, #13672 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13242 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.2, Si<=0) [RHS<=2]` | #12775, #12891, #12929, #12967, #13005, #13181, #13594, #13671, #14041, #14042 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12779 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #12784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12783 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=1, Type<=2) [RHS<=2]` | #12785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #12788, #12789, #13586, #13587, #13781, #14079, #14080 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #12791, #13307, #13439, #13577, #13603 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13432 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #12792, #13279, #13284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12794 `Ca <- (Al<=0.7, ID<=12, Mg<=0, Na<=0.4) [RHS<=2]` | #13892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #12821, #12848, #12849, #12850, #13282, #13294, #13367, #13429, #13430, #13535, #13641, #13726, #13738, #13955, #13974, #13979, #13980, #14092, #14093, #14094 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12804 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13263, #13264, #14018 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13447, #13748 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13715, #13716, #13814 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12854 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #12820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13643 `Ca <- (ID<=2, K<=0, Si<=1.1, Type<=0) [RHS<=2]` | #12822, #13978 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12829, #12863 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13873 `Ca <- (ID<=2, K<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #12832, #13614, #14095 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13972 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #12840 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13967 `Ca <- (Al<=0.1, ID<=12, K<=0, Si<=1.2) [RHS<=2]` | #12841, #13686, #13743 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #12851, #13361, #13960 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12856, #13479 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #12858, #13008, #13027, #13844 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13645 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #12866 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12870 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.9, Si<=0.3) [RHS<=2]` | #12924, #12925, #13023, #13042, #13129, #13182, #13835, #13838 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13601, #13680, #13836, #14073, #14075, #14084 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12897 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #12872, #12915, #12916, #13012, #13131, #13146, #13186, #13593, #13598, #14067 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12873, #13142, #13144, #13496, #13665 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985, #13024, #13048, #13840, #13866 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474, #13497 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13476 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #12878, #12888, #12889, #13135, #13457, #13515 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12885, #13478 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12882 `Ca <- (Al<=1.1, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #12937, #13480, #13482 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13847 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12910 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #12890, #12935, #13125, #13126, #13133, #13159 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13321 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #12892 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12899 `Ca <- (Al<=1.2, K<=1, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13134, #13393, #13843 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12900 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #12902, #12903, #13121, #13123, #13157, #13171, #13172, #13174, #13175 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030, #13851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13588, #13662, #13822 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #13044, #13167 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12923 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=2]` | #12940, #12941, #12943, #13057, #13170, #13176, #13187 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13375 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #12927, #13571, #13584, #13670, #13677, #13797, #13936, #14034, #14035, #14088 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12938 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #13120 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #12939, #13271, #13993, #13994 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #13014, #13015, #13188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #13786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12946, #14031, #14044 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13084 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12955, #12959, #13081, #13082, #13087, #13119 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12956, #12983 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13237 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13248, #13934 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14026 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #12961, #13381, #13472 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13939 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13194, #13425, #13426, #13937, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13076 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12975, #13073, #13075, #13085, #13088, #13098, #13114, #13116, #13117, #13118, #13152, #13154, #13160, #13161, #13162, #13177, #13191, #13192, #13390, #13400 | condizione ridondante × 14; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13089, #13092, #13149, #13150, #13151, #13163, #13821 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12979 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12987 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12988 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #12990, #13091, #13097, #13775, #13789 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #12991, #13199, #13755, #13773, #13774, #13791 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13794 `Ca <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080, #13372, #13798, #14027 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13007 `Ca <- (Al<=0.5, Ba<=1, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=2]` | #13009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595, #13674 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13058 `Ca <- (Al<=0.7, Ba<=0, K<=1.2, Mg<=0.5, Na<=1.2, Si<=1.1) [RHS<=2]` | #13028, #13062, #13404, #13839, #13861 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13122 `Ca <- (Al<=1.2, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #13033, #13040, #13173 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13827 `Ca <- (Al<=1, Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #13047, #13824, #13825, #13828, #13830 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13049 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #13060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13061, #13063, #13220, #13921, #14009 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13065, #13069, #13071, #13255, #13256, #13406, #13533, #14051 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13086 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=2]` | #13094, #13770, #14078 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13093, #13153, #13158, #13178, #13179, #13763, #13779, #13780, #13782, #13850 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #13099, #13190, #13733, #13778, #13790 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13882 `Ca <- (ID<=12, K<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #13100 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13104 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=0.3, Type<=0) [RHS<=2]` | #13105, #13283 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13106 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13132 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13841, #13865 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13521 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #13138 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13899 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #13155, #13769 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13168 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #13854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14072 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #13183, #13184, #13185, #13663, #13675, #13676 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13195 `Ca <- (K<=0.2, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #13935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14002 `Ca <- (Al<=0.4, Ba<=1, K<=1, Mg<=0.3, Na<=0.9) [RHS<=2]` | #13200, #13202, #13510, #13842, #13927, #13997 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13203 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #13464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13207 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #13208, #13632, #13771, #13919 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #13216, #13452, #13471, #14011 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13901 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #13217, #13318, #13459, #13461, #14012, #14032 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13228 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #13232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13766, #13915, #13999, #14000 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #13273, #13629, #13633, #13765, #13767, #14006 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13316 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13274, #13912, #13913 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13275 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13329, #14001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13289, #13714, #13813 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13300 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.2) [RHS<=2]` | #13297, #13298, #13537 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13749 `Ca <- (Ba<=0, ID<=12, K<=1.2, Mg<=0.6, Na<=0.3) [RHS<=2]` | #13299, #13545, #13557 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13310 `Ca <- (Al<=0, K<=0, Si<=1.2, Type<=0) [RHS<=2]` | #13565, #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13319, #13760, #13761, #13926, #14008 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13323, #13334, #13634, #13758, #13759, #13762, #13772 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13343 `Ca <- (Al<=0.7, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #14064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13353 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13355, #13874, #13959 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #13363, #13887, #14057 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #14060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13399 `Ca <- (Ba<=0, K<=0.9, Mg<=0.3, Na<=1, Si<=1.2, Type<=1) [RHS<=2]` | #13398, #13403 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13408 `Ca <- (Al<=1, Fe<=0, ID<=11, K<=1.2, Si<=0) [RHS<=2]` | #13405, #13409 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13652 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #13410, #13653, #13655, #13656 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13416, #13524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13435 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #13443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13465 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.4, Si<=1.2) [RHS<=2]` | #13451, #13466 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13453 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13486, #13678, #14087 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13526 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #13458, #13793, #14025 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469, #13498, #14028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13483 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13470, #13477, #13516 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13509 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13514, #13923, #13924 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13540 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13543, #13742 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13544 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1.2, Na<=1) [RHS<=2]` | #13552, #13651 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13549 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=2]` | #13550, #13558, #13752 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13592 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=2]` | #13589, #13599 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13673 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13883 `Ca <- (ID<=3, K<=0.1, Na<=1.2, Si<=1) [RHS<=2]` | #13616, #13984 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13914, #13918, #13995, #14007 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13642 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #13976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13973 `Ca <- (Al<=0.2, ID<=12, K<=0, Si<=0.7) [RHS<=2]` | #13650, #13654 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13724 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #13683 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13757 `Ca <- (Al<=1.1, K<=0.2, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=2]` | #13911 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13905 `Ca <- (Al<=0, Mg<=1, Na<=1.2, Type<=0) [RHS<=2]` | #13764 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13950, #13963 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13940 `Ca <- (Al<=0.5, Mg<=1.2, Si<=0, Type<=1) [RHS<=2]` | #14066, #14089 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #13975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13990 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #13991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14099, #14112, #14125, #14375, #15766 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14100, #14369, #14378, #14406, #14709, #15229, #15773 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15331 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #14101, #14381, #14382, #15502, #15658, #15760 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14710, #15604, #15613, #15616, #15738, #15739 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14103, #14104, #14366, #14708 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15771 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #14105, #14399 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14524 `Ca <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=1]` | #14107, #14123, #14126, #14178, #14215, #14270, #14376, #14387, #14390, #14400, #14402, #14528, #14529, #14557, #14569, #14667, #14668, #14676, #15275, #15282, #15302, #15303, #15765, #15783 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #14108 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #14308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14110, #14144, #14309, #14310, #14628, #14635, #15542 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14113 `Ca <- (Al<=0.2, ID<=4, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1]` | #14391, #14404 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15780 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #14114, #14500, #14680, #15239 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14115, #14316, #14317, #14501, #15240 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14311 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14117 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14142, #14312, #15246 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15173 `Ca <- (ID<=10, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=1]` | #14118, #14136, #14139, #14585, #14586, #14592, #15185, #15186, #15226, #15273 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14205, #14314, #14503, #14644, #15676, #15677, #15680, #15684 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #14143, #15174, #15190, #15191, #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14145 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14121, #14260 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14290, #14315, #14625, #15194 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14128 `Ca <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #14287, #14313, #14521, #14579, #14616, #14624, #14627, #14640, #15674, #15678, #15693 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #14129, #14137, #14138, #14318, #14319, #15202, #15215, #15241, #15245 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14130 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #15234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14132 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=1]` | #14578, #14623 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14531 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14133, #14276, #15187, #15254, #15343, #15434 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14532 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #14134, #15236, #15563, #15600 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15269 `Ca <- (Ba<=1, ID<=6, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14140, #14147, #14149, #14150, #14593, #14598, #15192, #15204, #15223, #15271 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14141 `Ca <- (Al<=0.6, ID<=7, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14643 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15248 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=1]` | #14146, #14596 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14151 `Ca <- (Al<=0.2, ID<=8, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1]` | #14508, #14645, #15749 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14152 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14332, #14343, #14344, #15471, #15694 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15377, #15706, #15816 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15836 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #14155, #15371, #15392, #15415, #15620, #15814 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14156 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #14345, #14361, #14494, #14776, #14786, #15062, #15135, #15140, #15290, #15354, #15487, #15488, #15527, #15866 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #14329, #14530, #14703, #15349, #15849 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14158 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #14180, #14219, #14518, #15235, #15406, #15498, #15715, #15727, #15735 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14161 `Ca <- (Ba<=0, ID<=7, Mg<=0, Si<=0.2) [RHS<=1]` | #14209, #14338, #15247, #15429, #15690, #15698, #15717, #15731 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14165 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14212, #14253 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14166 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14189, #14230, #14231, #14239, #14259 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14168 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14171 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #14169, #14170, #14174, #14659, #15508 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14173 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=1]` | #14172, #14188, #14217, #14245, #14568, #14663, #14664, #14665, #14666, #14696 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14714, #14721, #15507, #15607, #15610 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14682 `Ca <- (Al<=0.5, ID<=12, K<=0.2, Mg<=1, Si<=0.2) [RHS<=1]` | #14179, #14243, #14247, #14545, #14562, #14614, #14646, #14673, #14677, #14681 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #14222, #15256, #15431, #15432 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14183, #14190, #14271, #15253, #15270, #15428, #15754, #15755 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14241, #14244, #15265 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14240, #14242, #14249 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14252, #14254, #14515, #15243, #15686, #15688, #15691 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14191 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #14203, #14281, #14671 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14193 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #14192, #14298, #14638, #15556 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14194 `Ca <- (ID<=12, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #14286, #14292, #14300, #14559, #14639, #14641, #15547 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #15347 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #14726, #15176, #15182, #15220, #15336, #15341, #15342, #15915 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14199 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #14297 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15345 `Ca <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #14534, #15601 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14535 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #14201, #14502, #14525, #15242, #15564, #15565, #15599 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14202 `Ca <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14555, #15545, #15550, #15551, #15602, #15614, #15615 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15168 `Ca <- (Fe<=0, ID<=1, K<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14204, #15166, #15167, #15171, #15321, #15322, #15848 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14208, #14210, #14211, #14213, #14214, #14216, #15329, #15454, #15617, #15718, #15722 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #15255 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #14218, #14224, #14498 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15257 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=1]` | #14223, #14238, #14257, #15435, #15437, #15500 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15264 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14225 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14226, #14233, #14248, #14250, #14514, #14583, #14622 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15258 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14235 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14389 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #14228, #14505, #14506, #14590, #15196, #15233, #15259 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15335 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14229, #15433, #15436, #15501, #15577, #15757 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15261 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14232, #14234, #15263 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14255 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15756 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14256, #14499 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15266 `Ca <- (Ba<=0, ID<=7, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #14258 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14262, #14738, #14739, #14887, #14888, #14890, #15463 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14460 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=1]` | #14263 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14264, #14487, #14649, #14917 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14321 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #14265, #14357, #14470, #14481, #14489, #14491, #15291 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14733 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14266 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14267, #14365, #15298 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15520 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #14269, #14397, #15274, #15781 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14527, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14273 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14403, #15314, #15350 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14299 `Ca <- (ID<=5, K<=0.8, Mg<=0.9, Na<=1.2, Si<=1.1, Type<=0) [RHS<=1]` | #14277, #14295, #15163, #15330 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14278 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15218 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14279, #14280, #14621, #15178, #15207, #15217, #15325 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14282, #14283, #14284, #14285, #14293, #14610, #14615, #14620, #14691, #14716, #14717, #14718, #14719, #14720, #15609, #15611, #15612, #15719, #15720, #15907, #15908, #15914 | condizione ridondante × 21; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14289, #14301, #15177, #15197 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14619 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14291, #14570, #14574, #14575, #14601, #14617, #15328 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15201 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14294, #14548, #15179, #15203, #15210 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15077 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #14296, #15111 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14302 `Ca <- (ID<=12, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #14595, #15682 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14304, #14305 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14324 `Ca <- (ID<=7, K<=1.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14335, #14651 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14328 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #14692, #15697 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14330 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #14697, #15221 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15695 `Ca <- (Al<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1]` | #14334, #14358, #14766, #14774, #14775, #14777, #14791, #14839, #14852, #14857, #14895, #14919, #14979, #14980, #14985, #15033, #15043, #15047, #15051, #15060, #15061, #15148, #15367, #15372, #15382, #15419, #15475, #15530, #15531, #15625, #15628, #15635, #15653, #15821, #15871, #15878 | condizione ridondante × 34; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15589 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #14336, #14341, #14746, #14748, #14765, #14767, #14797, #14827, #14833, #14862, #14865, #14872, #15466, #15592, #15876 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14412, #14476, #14735, #14743, #14893, #15465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #15462 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14346 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.2) [RHS<=1]` | #14356, #15379, #15800 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14348, #14447, #14899, #14900, #14967, #14988, #14990, #15376, #15385, #15469, #15478, #15486, #15645 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14350 `Ca <- (Al<=1.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0) [RHS<=1]` | #14355, #14486, #15467 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14351, #14799, #14805 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14443, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14354 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14353, #14442, #14758, #14760, #14763, #14906, #14907, #15038, #15040 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15156 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Si<=0) [RHS<=1]` | #14359, #14773, #14785, #14837, #14841, #14846, #14863, #14871, #15160, #15161, #15533, #15831, #15832, #15833, #15834, #15901 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14772, #15117, #15389, #15541, #15656, #15895 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14363, #15132, #15472 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15762 `Ca <- (Al<=0.3, ID<=12, K<=0, Si<=0.2) [RHS<=1]` | #14368 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #14371, #14652, #14705, #15227, #15231, #15549, #15791 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14374, #14379, #14380, #14550, #14558, #14606, #14637, #15175, #15188, #15189, #15230, #15558, #15561 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #14377 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=1]` | #14407, #15560 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14384 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.4, Si<=1.2) [RHS<=1]` | #14386, #15172 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15504 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #14385, #14712, #15768 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14388 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #15277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15778 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #14392, #15785 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15312 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #14393, #15249, #15279 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14394 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.5, Si<=0.7) [RHS<=1]` | #14553, #14556, #14655, #15548, #15603, #15713 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15515 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #14398, #15426, #15557, #15758 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15295 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #14405 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #14408, #14409, #14410, #14411, #14537, #14539, #14669, #14706, #14722, #14723, #14724, #15222, #15348, #15505, #15562, #15576, #15663, #15772, #15782, #15787, #15910, #15911, #15912, #15913 | condizione ridondante × 18; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414, #14939, #14959, #14965, #14975, #15366, #15384, #15618 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14924, #14958, #14977 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14835 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #14417, #14418, #14441, #14912, #14925, #14931, #14942, #14970 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15479 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #14419, #14932, #15480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14420 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.2, Type<=1) [RHS<=1]` | #14421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14423 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #14422, #14435 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #14424, #14425, #14945, #14949, #14968, #15817 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14426, #14436, #14440, #15476, #15477, #15482 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14427, #14428, #14429, #14941, #14956, #14962 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14430 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #14432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #15622 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15380 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2, Si<=1.1) [RHS<=1]` | #14438, #14439, #14910, #15378, #15481, #15705 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14444, #14736, #14750, #14753, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15162, #15861 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15390 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #14445, #14446, #14782, #14982, #14986, #15066, #15490 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14448 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #14877, #15089 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14856 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14450, #14854 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15875 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #14451, #14453, #15011, #15057, #15059, #15086, #15087, #15538, #15633, #15648, #15649, #15886 | condizione ridondante × 7; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #15024, #15069, #15093, #15094, #15621, #15651 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #14459 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14461 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #15797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14462, #14727, #14742, #14821, #14822, #14916, #14943, #15084, #15383, #15704, #15801, #15802, #15813 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15447 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #14480, #15590 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14482, #14483, #14737, #14745, #14828, #15159, #15320, #15443, #15444, #15862 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14497 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.4, Type<=0) [RHS<=1]` | #14587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14507 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14509, #14511, #14516, #15748, #15750 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15752 `Ca <- (Ba<=0, ID<=12, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #14510, #14513, #14519, #15509, #15510, #15511, #15512, #15714, #15740, #15741, #15753 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15309, #15438, #15669, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #14540, #14698, #14699, #14725, #15028, #15199, #15664, #15665, #15779 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14542, #14544 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15213 `Ca <- (ID<=7, K<=1.2, Mg<=0.2, Na<=1.1, Si<=0.2) [RHS<=1]` | #14547, #15267 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14549 `Ca <- (ID<=5, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15503 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #14551, #15661, #15763, #15786 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14580 `Ca <- (Al<=0.3, ID<=12, K<=0.3, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14552, #14560, #14607 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14554, #14647, #14654, #14672, #14695, #15180, #15552 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15543 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14561 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14700 `Ca <- (Al<=0.3, ID<=7, K<=1.2, Mg<=1, Si<=0.3) [RHS<=1]` | #14563, #14630, #14631, #14632, #14633, #15736, #15737 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14564, #14565, #14566, #14567, #14609, #14613, #14648, #14690, #14701, #14702, #15606 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #14582, #15721 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14572, #14591, #14618, #15326 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14573, #15327 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15183 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14576, #15219, #15716 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14581 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=1, Na<=0.4, Si<=0.5) [RHS<=1]` | #14629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14589, #14602 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15205 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14597, #14694, #15909 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15225 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14599, #15200 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15206 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #14600, #14608, #14612, #14689, #15211, #15224 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14611, #14684, #15212, #15214 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14656 `Ca <- (Al<=0.7, ID<=12, K<=0, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14642 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14657 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14660, #14661, #14662, #14713, #14715, #15605 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15228, #15608 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14685 `Ca <- (Al<=0.8, ID<=4, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #14729, #14840, #15116 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788, #15865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14781 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14741, #14867, #14884, #14976, #15031, #15065 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14747, #14875, #15708, #15859, #15863, #15893 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14764, #14770, #14771, #14790, #14798, #14832, #14834, #14914, #15075, #15118, #15119, #15381, #15387, #15388, #15402, #15644, #15657, #15896 | condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #14754 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14780, #14783, #14913, #14920, #14984, #15064, #15067, #15468, #15470, #15489, #15636 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14756 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14755, #14928, #15039 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15894 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14757, #14844, #14904 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14795, #14830 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14761 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14815, #14908, #14927, #15891, #15900, #15905 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15362 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #14778, #15375, #15837 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #14817, #15063, #15386, #15632 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15399 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14792, #14842 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #14946, #15404 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14902, #14903 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14806 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14801, #15405 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15364 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #14808, #14838, #14883, #15591, #15709, #15830, #15843, #15846, #15847 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14813 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14809, #15408 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14811, #14987 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15414 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #14826, #15418 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14843, #15421, #15655 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15397 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #14851, #14866, #14937, #15639 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14868, #14874, #14885 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15867 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #14873, #15124, #15528 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14889 `Ca <- (Al<=0.9, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15464 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #14891, #15491 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14897 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14901, #14918, #14935 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15393 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #14898, #14921 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14973 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #14905, #14929 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14923, #14934, #14951, #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14922 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #14930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15803 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14933, #14955, #14964 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14936 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=1]` | #14944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15409 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14940 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #15484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14950 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14952, #14953, #14954 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15483 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15811 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #14989, #15532 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15170 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #14992, #15351, #15422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14993 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #15030, #15423 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15571 `Ca <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15027, #15122, #15579, #15881, #15882 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14997 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #14996, #15005, #15035, #15080, #15100, #15101, #15102, #15106, #15110, #15120 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15000, #15001, #15583 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15013 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #15002, #15003, #15023, #15026, #15079, #15105, #15109, #15121 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15128 `Ca <- (K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15127, #15539, #15872, #15873, #15897, #15899, #15903 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15014 `Ca <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15572 `Ca <- (K<=0.1, Mg<=1.2, Na<=0, Type<=0) [RHS<=1]` | #15018, #15021 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15104 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15081 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15034, #15071, #15076, #15638, #15641 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #15858 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15036, #15037, #15052, #15058, #15068, #15078, #15082, #15091, #15113, #15523, #15634, #15646, #15647 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15880 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.8, Si<=1.2, Type<=0) [RHS<=1]` | #15041, #15044, #15045, #15046, #15048, #15049, #15073, #15870, #15879, #15883 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15585 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15042, #15133, #15534, #15535, #15587, #15624, #15627, #15877 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15889 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15050, #15536, #15540, #15623, #15626, #15629, #15884 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15054 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #15055, #15056, #15631 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15828 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #15097, #15193, #15844 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15108 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15115 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #15654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15570 `Ca <- (K<=0, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=1]` | #15126, #15474, #15700, #15902, #15904 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15134 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #15586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15138 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #15446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #15244, #15742, #15747, #15751 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15288 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #15293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15304 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15670, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15517 `Ca <- (Al<=0, Ba<=0, ID<=4, Si<=0.9) [RHS<=1]` | #15425, #15427, #15519, #15544, #15546, #15553, #15776, #15784 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15578 `Ca <- (Al<=0, K<=1.2, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15473, #15868 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15521 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #15788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15869 `Ca <- (Al<=0.1, K<=1.2, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15529, #15537, #15885, #15890 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15574 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15581 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #15906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15689 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15685, #15692, #15725, #15726, #15728, #15729, #15730, #15732, #15733, #15734 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15701 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15794 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15702 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15798 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #15703 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15723 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #15724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #15806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16126 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #15920, #15969, #16051, #16428 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #15924 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #15931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16037 `Ca <- (Al<=0, Ba<=0, ID<=2, Si<=0.3) [RHS<=0]` | #15925, #15947, #15948, #15949, #15958, #15961, #15962, #15963, #15964, #15971, #15975, #15982, #15989, #16005, #16006, #16009, #16046, #16047, #16056, #16146, #16179, #16181, #16230, #16265, #16481, #16487 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #15926 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #15978, #15986, #16233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16030, #16189 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15956 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15957 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #15979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15967 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #16441, #16468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16458 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15985, #16387 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15997 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #16036, #16039, #16041, #16042, #16043, #16048, #16049, #16052, #16079, #16082, #16083, #16084, #16085, #16094, #16100, #16116, #16117, #16119, #16120, #16138, #16141, #16156, #16164, #16175, #16216, #16217, #16218, #16224, #16226, #16229, #16280, #16286, #16289, #16336, #16339, #16362, #16379, #16411, #16443, #16448, #16492, #16493 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #16000 `Ca <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16015, #16092, #16093, #16246 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16190 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16002, #16191, #16209, #16359, #16360, #16395 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16090 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #16029 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16035 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #16058, #16081, #16103 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16050 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16062, #16121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16060 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #16227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #16445 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16127 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #16128, #16129, #16134, #16178, #16180, #16206, #16253, #16446, #16482, #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #16288 `Ca <- (ID<=2, K<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #16145, #16185, #16405 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16228 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #16148, #16330 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16223 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16149, #16150, #16155, #16225, #16237, #16279, #16338, #16368, #16494 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16153, #16154, #16160 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16162 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #16163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16168 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #16207, #16314 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16170 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #16171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16239 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #16412, #16414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16320 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #16326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16331 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #16332, #16349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16350, #16429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16383 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16502 `Ba <- (Fe<=12) [RHS<=3]` | #16496, #16497, #16498, #16499, #16500, #16501, #16504 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #16759 `Ba <- (ID<=12, K<=0.5, Na<=0.6) [RHS<=2]` | #16505, #16595, #16597, #16681 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16779 `Ba <- (Mg<=1.2, Si<=0) [RHS<=2]` | #16507, #16619 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16844 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #16508, #16528 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16845 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #16509, #16529, #16533, #16547, #16599, #16638, #16657, #16679, #16774, #16793, #16826, #16829 | condizione ridondante × 12 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669, #16834 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16519, #16520, #16521, #16523, #16593, #16636, #16644, #16645, #16659, #16662, #16684, #16719, #16746, #16756, #16764, #16767, #16769, #16790, #16791, #16792, #16798, #16810, #16830, #16851 | condizione ridondante × 19; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16522, #16571, #16573, #16717, #16738, #16747 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16524, #16748 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16643 `Ba <- (Al<=0.4, K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16525, #16583 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16530, #16602, #16603, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16808 `Ba <- (Al<=1.2, Ca<=3, Mg<=1.2, Na<=0.5) [RHS<=2]` | #16535, #16646, #16754 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16536, #16594, #16633, #16635, #16637, #16651, #16705, #16706, #16712, #16752, #16753, #16755, #16781, #16784, #16786, #16787 | condizione ridondante × 16 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16639, #16665, #16713 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16538, #16541, #16550, #16575, #16627, #16642, #16647, #16710, #16749, #16782, #16807, #16811 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16539 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #16671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16840 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #16543, #16544, #16548, #16628, #16751 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16545 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16549, #16557, #16560, #16561, #16582, #16620, #16721, #16724, #16777 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16554, #16563, #16576, #16623, #16655 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16653, #16664, #16680, #16707, #16709 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16825 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=2]` | #16555, #16581, #16621, #16654, #16722, #16805, #16831 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16559, #16562, #16723, #16725, #16726 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16842 `Ba <- (Ca<=1, K<=0.7, Si<=0.1) [RHS<=2]` | #16564, #16570, #16624, #16660, #16661, #16698, #16699, #16702, #16772, #16776, #16780, #16833 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16566, #16625 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16587, #16611, #16626, #16630, #16634, #16701 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16818 `Ba <- (K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16569, #16600, #16605, #16631, #16672, #16700, #16728 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16675 `Ba <- (Al<=0.7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16572, #16580, #16716 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16794, #16795, #16796, #16802, #16847 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16577, #16601, #16606, #16617, #16729, #16730, #16731, #16819, #16839 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708, #16817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16579, #16714, #16733 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16588, #16610, #16629, #16686, #16697 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16693 `Ba <- (Al<=0.2, K<=1.2, Na<=0.7, Si<=0.7) [RHS<=2]` | #16589, #16695, #16696 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592, #16650, #16771 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16598 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #16678, #16720, #16768, #16809 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16607, #16614, #16618, #16715, #16750, #16785, #16841 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16608 `Ba <- (Al<=1, K<=0.5, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16656, #16788, #16852 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16612 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #16803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16762 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.2) [RHS<=2]` | #16632, #16658, #16685, #16689, #16763, #16778 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16783 `Ba <- (Ca<=3, ID<=12, K<=0.1) [RHS<=2]` | #16649, #16745, #16758, #16821 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16837 `Ba <- (ID<=12, Na<=1.2, Si<=1.2) [RHS<=2]` | #16663, #16741 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16670 `Ba <- (Na<=1.2, Si<=0, Type<=4) [RHS<=2]` | #16815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16676, #16683, #16691, #16692, #16761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16677, #16760, #16797 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16801 `Ba <- (Al<=0.1, K<=1.1, Na<=0.6) [RHS<=2]` | #16694 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16853 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #17424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16854 `Ba <- (Al<=0.7, ID<=12, Na<=0) [RHS<=1]` | #17335, #17574 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16856 `Ba <- (Al<=0.1, ID<=3, Na<=1.2) [RHS<=1]` | #16989, #17227, #17336 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17427 `Ba <- (ID<=1, K<=1.2, Na<=0.6) [RHS<=1]` | #16857, #17409, #17486 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045, #17046, #17051, #17506 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16860, #16883, #16899, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417, #17464 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17235 `Ba <- (Al<=0.5, ID<=9, Na<=0.5, Si<=0.9) [RHS<=1]` | #16863, #16951, #17053, #17065, #17232, #17305, #17543 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #16866, #16996, #17058, #17242, #17247, #17546 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #16934, #16963, #16968, #17060, #17073, #17250, #17252, #17281, #17341, #17395 | condizione ridondante × 4; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16869 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16868 `Ba <- (Al<=0.7, ID<=12, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #17526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #16875, #17153, #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17156 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #16872, #17332, #17569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #16894, #17147, #17206, #17322, #17508 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17072 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.2) [RHS<=1]` | #16880, #16956, #17059, #17230, #17241, #17285, #17455 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17284 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #16881, #16882, #17338, #17396 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16885, #16886, #16887, #16891, #16892, #16907, #16927, #16972, #17024, #17027, #17028, #17029, #17030, #17031, #17032, #17034, #17037, #17039, #17043, #17117, #17118, #17119, #17120, #17121, #17122, #17123, #17124, #17125, #17126, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17160, #17162, #17164, #17166, #17168, #17170, #17174, #17176, #17178, #17180, #17182, #17195, #17198, #17201, #17266, #17268, #17278, #17325, #17345, #17356, #17359, #17361, #17363, #17365, #17367, #17369, #17372, #17374, #17376, #17378, #17380, #17421, #17445, #17446, #17447, #17448, #17452, #17458, #17466, #17472, #17516 | condizione ridondante × 77; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16888, #16936, #16988, #17273, #17531, #17532 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17347 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=1]` | #16897, #17083, #17108, #17329, #17419, #17493 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16898, #16948, #17453, #17499, #17500, #17502 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193, #17525 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17429 `Ba <- (ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #16902, #17191, #17192 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #16903, #16920, #17271, #17471, #17552 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16905, #16919, #16941, #16943, #17022, #17110, #17135, #17136, #17140, #17185, #17205, #17270, #17314, #17315, #17320, #17381, #17468, #17469 | sbilanciata × 10; condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16915, #17004, #17018, #17183, #17589 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #16910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16909 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #17112, #17113, #17209 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17090 `Ba <- (K<=0.4, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17079, #17082, #17084, #17085, #17098, #17114, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #17507 `Ba <- (Al<=0.3, Mg<=1, Si<=1.2, Type<=0) [RHS<=1]` | #16912, #17212 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16914 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=1]` | #17490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #16922, #17197, #17269, #17311 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17001, #17009, #17312 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #16929, #16981, #16995, #17188, #17274, #17340, #17384, #17392, #17394 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17538 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.2) [RHS<=1]` | #16930 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #17539 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #16935, #16991, #17254, #17262, #17479 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17080 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17087, #17100, #17101, #17102, #17581, #17586, #17587, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17003, #17008, #17481, #17553, #17554 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17318 `Ba <- (Al<=0.4, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=1]` | #16944, #16973, #17145, #17213, #17215, #17317 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17253 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16952, #17237, #17544 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16953 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #17068, #17224, #17225, #17226, #17233 | sbilanciata × 5 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #17052, #17069, #17229, #17234, #17303, #17454, #17487, #17545 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16955, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17243 `Ba <- (Al<=0.2, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1]` | #16957, #16958, #17337 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #17245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #17246, #17339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #16967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16969 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #17348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16970 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16993 `Ba <- (Ca<=2, ID<=10, K<=0.4, Si<=1.2) [RHS<=1]` | #16976, #16982, #17542 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17388 `Ba <- (Ca<=2, ID<=10, K<=1.2, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16984, #16985, #16986 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17578 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #16990, #17228, #17425 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17275, #17536, #17537 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16997, #17239 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #16998, #17151 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17527 `Ba <- (Al<=0.1, Ca<=1, ID<=11, Mg<=1.2) [RHS<=1]` | #16999, #17528, #17533, #17551 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17000 `Ba <- (Al<=1.2, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #17002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17343, #17418 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17011, #17104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #17020, #17044 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17462 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #17021, #17184 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17023, #17207, #17353, #17441, #17442, #17496, #17517 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #17025, #17033, #17078, #17116, #17159, #17161, #17163, #17165, #17167, #17169, #17173, #17175, #17177, #17179, #17181, #17194, #17196, #17199, #17202, #17267, #17300, #17355, #17358, #17360, #17362, #17364, #17366, #17368, #17371, #17373, #17375, #17377, #17379, #17415, #17436, #17457, #17465, #17467, #17474, #17497, #17498, #17518, #17520, #17561, #17562 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #17324 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #17038, #17041, #17042, #17444, #17449, #17450, #17560 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049, #17050, #17105 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #17054, #17150, #17152, #17306, #17548 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #17055, #17255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17248 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.5) [RHS<=1]` | #17061, #17549 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17264 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #17062, #17240 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17480, #17514 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #17064, #17231, #17511, #17521 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17091 `Ba <- (K<=1.2, Mg<=1.2, Si<=0, Type<=1) [RHS<=1]` | #17334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17092 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #17109, #17111, #17144 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17155 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #17141, #17313, #17422, #17565 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17148, #17272, #17478, #17534 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #17408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17393 `Ba <- (Al<=1.2, ID<=12, K<=1.2, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17186, #17390 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17221 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #17187, #17211, #17282, #17342, #17530 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17189, #17297, #17488, #17489 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17294 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #17214, #17319, #17440, #17494 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #17218, #17331 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17522 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #17249 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #17256, #17524 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #17357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17576 `Ba <- (Ca<=2, ID<=3, Na<=0.5) [RHS<=1]` | #17280, #17299, #17428, #17577 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17286 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #17351, #17391, #17547 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #17485 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #17298, #17484 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17307 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #17308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17309 `Ba <- (Al<=0, K<=1.2, Na<=0.6, Si<=0.5) [RHS<=1]` | #17564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17344 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #17483 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17398 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17386 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #17510 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17410 `Ba <- (ID<=8, K<=0.1, Mg<=1.2) [RHS<=1]` | #17475, #17513 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17535 `Ba <- (Al<=0.7, ID<=10, K<=1.2, Si<=0.8) [RHS<=1]` | #17541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17592 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #17594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17596, #17612, #17750, #17805, #17873 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17797 `Ba <- (Al<=0.6, ID<=1, Mg<=0.2, Si<=0.1) [RHS<=0]` | #17597, #17690, #17693, #17696, #17788 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17869 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #17598, #17672, #17734, #17870 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17731 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.6, Si<=0.1) [RHS<=0]` | #17599, #17670, #17735, #17856 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17621, #17723, #17837 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17607 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #17807 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17644, #17760, #17761 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17746, #17747, #17755, #17759 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17645, #17776, #17879, #17888 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17622, #17631, #17706, #17712, #17722, #17778 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17618 `Ba <- (Al<=0.2, K<=0.3, Na<=0.8, Si<=0) [RHS<=0]` | #17715, #17779, #17818, #17840 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17619, #17687, #17688, #17707, #17783, #17833, #17834, #17841, #17852, #17853, #17854 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17714, #17757, #17774 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17632 `Ba <- (Al<=0.2, ID<=12, K<=1.2, Na<=0) [RHS<=0]` | #17858, #17874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17652 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #17810, #17868, #17883 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17653 `Ba <- (Al<=0.2, ID<=12, Si<=0) [RHS<=0]` | #17762, #17838 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17665 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17666, #17668, #17694, #17730, #17733, #17786, #17855 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17667, #17689, #17692, #17695, #17732, #17787 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #17806 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #17671, #17697 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17684 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #17685, #17713, #17756, #17886 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17766 `Ba <- (Al<=0.2, Mg<=1.2, Si<=0, Type<=1) [RHS<=0]` | #17729 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17871 `Ba <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17897 `Fe <- (RI<=1.2) [RHS<=1]` | #17892, #17894, #17896, #17898, #17900 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #18015 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #17902, #17982, #18016, #18139 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17903, #17904 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18164 `Fe <- (Ca<=2, ID<=5, Na<=0.3) [RHS<=0]` | #17905, #18102 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17910 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #17944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18153 `Fe <- (Ca<=4, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #17999 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17913 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #18034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17945 `Fe <- (Al<=0.3, Mg<=1.2, Si<=0.4) [RHS<=0]` | #17914, #17927, #17940, #18043 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #18152 `Fe <- (Ca<=4, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #17996 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17966, #17980, #18004, #18036, #18082 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17919 `Fe <- (Mg<=1.2, Si<=0.1, Type<=2) [RHS<=0]` | #17930, #17947, #18131 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18132 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #17920, #17929 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17943 `Fe <- (Al<=0.2, Mg<=1.2, Si<=1.2) [RHS<=0]` | #17921, #17974, #18005, #18020, #18021, #18041, #18054, #18104 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #18047, #18093, #18095 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17925 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #18019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17946 `Fe <- (Al<=0.4, Mg<=1.2, Si<=0.2) [RHS<=0]` | #17928, #17941 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931, #17969 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18151 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #17932, #17933, #17937, #17955, #17963, #17965, #17977, #17985, #18006, #18105, #18111, #18116, #18155 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #17934, #17986, #18087 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17942 `Fe <- (Al<=0.5, Ca<=1, Si<=0.1) [RHS<=0]` | #18000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948, #17988, #18056, #18059, #18069, #18138 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17949, #17968, #18024, #18025 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #17958, #18057, #18127 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17952 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #18017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18079 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #17953, #18018 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17954, #17976, #18031, #18115, #18130, #18133, #18134 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #18126 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #17956, #17957, #17971, #18103, #18122, #18123, #18128 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17972 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #17959, #18046 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #17960, #18051, #18124, #18143, #18144 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17962, #17978, #17987, #18003, #18107, #18136, #18147, #18148, #18149 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17970, #18045, #18173 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18075, #18083 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18013 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.2, Na<=1.2) [RHS<=0]` | #17989, #18097, #18108 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081, #18084, #18172 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17991 `Fe <- (Al<=0.2, ID<=12, Mg<=1.2) [RHS<=0]` | #18141 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17992 `Fe <- (Al<=0.4, ID<=6, Mg<=1.2) [RHS<=0]` | #18030, #18101 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18070, #18145 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #18014, #18112 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #17997, #18053 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18001 `Fe <- (Ca<=0, K<=0, Na<=1.2) [RHS<=0]` | #18110, #18154 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18096 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #18012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18011, #18080 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #18023, #18142 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18063 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #18027, #18163 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18091 `Fe <- (ID<=4, Mg<=0.7, Na<=1.2) [RHS<=0]` | #18028 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18099 `Fe <- (Al<=0.7, Ca<=1, K<=0.1, Na<=0) [RHS<=0]` | #18032 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18089 `Fe <- (Al<=0, Mg<=1.2) [RHS<=0]` | #18040, #18174 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18044, #18067, #18129 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18157 `Fe <- (Ca<=1, K<=0, Si<=0.9) [RHS<=0]` | #18052 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #18165 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18072 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #18077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18118, #18120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18090 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #18140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18119 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #18121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125, #18166 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18135 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #18182 `Type <- (RI<=1.2) [RHS<=6]` | #18177, #18179, #18181, #18183, #18184 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196, #18199 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18197 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18195 `Type <- (Ba<=0, Na<=0.1, Si<=0.2) [RHS<=5]` | #18200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 3 | #18226 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #18222 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18231 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #18228, #18229, #18247, #18265, #18267, #18268, #18300, #18301 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18306, #18350 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18332 `Type <- (ID<=3, K<=1, Na<=0.8) [RHS<=1]` | #18308, #18314, #18324, #18335, #18346, #18434, #18454 | sbilanciata × 7 |
| RHS=Type, soglia 1 | #18309 `Type <- (Al<=1, ID<=3, Na<=1.2) [RHS<=1]` | #18409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18455 `Type <- (ID<=7, Na<=0.5, Si<=1.2) [RHS<=1]` | #18310, #18329, #18344, #18431, #18443 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18446 `Type <- (ID<=8, Na<=0.3, Si<=1.2) [RHS<=1]` | #18311, #18330, #18345, #18432 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18404 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #18313, #18328, #18343, #18430 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18316 `Type <- (Al<=1.2, ID<=12, Na<=0) [RHS<=1]` | #18333, #18347, #18436, #18452 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18414, #18417, #18440, #18442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18441 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18358, #18370, #18435 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18327, #18352, #18357 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18339, #18361, #18371, #18444 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394, #18450 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18340, #18425 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18406 `Type <- (Al<=1.2, ID<=1) [RHS<=1]` | #18341, #18364, #18385, #18420 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18418 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.5) [RHS<=1]` | #18351, #18381, #18428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18411 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #18353, #18412 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18448 `Type <- (ID<=9, Na<=0.2, Si<=0.3) [RHS<=1]` | #18359, #18438 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18360, #18410, #18426, #18429, #18437, #18439, #18445, #18449 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18373 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #18392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18377 `Type <- (Al<=0.1, ID<=12, K<=0, Na<=1.2) [RHS<=1]` | #18388, #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18393 `Type <- (Al<=0.4, ID<=12, K<=0, Si<=0.4) [RHS<=1]` | #18396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18395 `Type <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.6) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18402 `Type <- (Al<=0.4, ID<=12, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #18399, #18401 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18433 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #18419 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18712 `Type <- (ID<=1, Na<=0.7, Si<=1.2) [RHS<=0]` | #18460, #18610, #18629, #18638, #18738 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #18739 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #18461, #18611, #18628 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18740 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #18463, #18630, #18714 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18464, #18631, #18715, #18718, #18741 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #18717 `Type <- (ID<=2, Na<=0.2, Si<=1.2) [RHS<=0]` | #18466, #18613, #18633, #18639, #18743 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #18484 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #18471, #18476, #18477, #18485, #18491, #18501, #18502, #18508, #18533, #18582, #18595, #18625, #18693, #18729, #18733 | sbilanciata × 8; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18500, #18599 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18478 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18486, #18504, #18600 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #18583 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #18492, #18503, #18528, #18602, #18612, #18732 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18493 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #18494, #18495, #18530, #18536, #18540, #18541, #18561, #18606, #18644, #18665, #18679, #18683 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Type, soglia 0 | #18648 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #18496, #18579, #18626, #18634, #18656, #18694, #18704, #18723 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18499, #18580, #18581, #18726, #18727 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #18719 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #18507, #18545, #18680 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18578 `Type <- (Ca<=0, ID<=12, K<=0, Mg<=0) [RHS<=0]` | #18509, #18538, #18584, #18585, #18646, #18654, #18655, #18670, #18678, #18681, #18682 | condizione ridondante × 11 |
| RHS=Type, soglia 0 | #18587 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #18525, #18526, #18624, #18689, #18690, #18691 | condizione ridondante × 6 |
| RHS=Type, soglia 0 | #18577 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #18539, #18645, #18685 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18542 `Type <- (Al<=1.2, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0]` | #18549, #18604, #18615 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18722 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #18543, #18548 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18544 `Type <- (Al<=0.6, ID<=12, K<=0, Mg<=0, Na<=0.3) [RHS<=0]` | #18550, #18643, #18677 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18721 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #18547, #18605 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18724 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #18554 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18573 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #18663, #18713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18597 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18647, #18710, #18731 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18650 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #18659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=10) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10754 | `Ca <- (Al<=0.7) [RHS<=10]` | 1615 |
| 10756 | `Ca <- (K<=1.2) [RHS<=10]` | 1890 |

Copertura: Cov(A→B) = 98.70%, Cov(B→A) = 77.02%; il minimo è 77.02%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 7870 regole riduce il termine quadratico di circa **5.7 volte** ((18747/7870)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3923 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_4/soglia_12/rfd_potate_glass_107_4_soglia_12.csv`
