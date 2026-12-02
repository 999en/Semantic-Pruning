# Potatura semantica delle RFD — glass_64_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_64_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 9433 |
| RFD rimosse | 9314 |
| Riduzione | 49.7% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 9433 |
| Cluster con più di una RFD | 2570 |
| Cluster da una sola RFD | 6863 |
| RFD con donor set vuoto (non fuse) | 5480 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.95x |

## Lettura del risultato

La riduzione è 49.7% (9314 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2570 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=1. Cluster di 9 regole; rappresentante scelta: #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7488 | `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | 5 | 559 | 0.5512 | 0.0332 | sbilanciata (somma distanze 0.5512 contro 0.4556) |
| 7489 | `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | 5 | 572 | 0.4556 | 0.0000 | **rappresentante** |
| 7551 | `K <- (Al<=0.9, Ba<=0, Ca<=5, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | 6 | 557 | 0.4557 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #7551 ha 6 attributi LHS contro 5 di #7489, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 26 regole; rappresentante scelta: #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11482 | `Ca <- (K<=1.2, Mg<=1.2, Si<=1.2, Type<=1) [RHS<=4]` | 4 | 464 | 2.1696 | 0.0741 | sbilanciata (somma distanze 2.1696 contro 1.5665) |
| 11483 | `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | 4 | 499 | 1.5665 | 0.0000 | **rappresentante** |
| 11484 | `Ca <- (K<=0.8, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=4]` | 4 | 436 | 3.4618 | 0.1323 | sbilanciata (somma distanze 3.4618 contro 1.5665) |
| 11492 | `Ca <- (Al<=1.2, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=4]` | 4 | 475 | 2.6284 | 0.1157 | sbilanciata (somma distanze 2.6284 contro 1.5665) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #11483 ha la somma di distanze minima (1.5665). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #11484 (3.4618). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43, #229 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #58 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #28, #62 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #30, #39, #132, #141, #176, #206, #243, #260, #281, #282 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Na, soglia 1.2 | #234 `Na <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1.2]` | #33, #224, #259, #280 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130, #235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #94, #110, #121, #133, #236 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #64, #116, #134, #246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #38 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #244 `Na <- (Al<=0.7, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.2]` | #41, #47, #113, #122, #278 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #42 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #135 `Na <- (Ca<=2, ID<=3, K<=0, Si<=0.3) [RHS<=1.2]` | #45, #232, #240, #242, #256 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #46, #126, #200, #209, #210, #277 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #55, #117 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #56 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #61, #214 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #261, #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71, #164, #167 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #220 `Na <- (Al<=0.1, ID<=3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #79, #80, #106 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #276, #290 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #107, #119 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #179, #274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #168 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #373 `Na <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.1]` | #294, #297, #340, #346, #379 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #381 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #295, #299, #344, #354, #355, #356, #399 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #341, #374, #384 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #305 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #364 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #307, #375 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #311, #314, #315, #318, #326, #386 | condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #363 `Na <- (Al<=0.2, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.1]` | #372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #368 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #403, #405 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #371 `Na <- (Al<=0.4, Ca<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #380 `Na <- (Al<=0.1, ID<=1, K<=0, Si<=1.2) [RHS<=1.1]` | #383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #427 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #410, #415, #444, #450 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #430, #435, #447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #463 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #470, #515, #516 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #484 `Na <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #478, #495, #498 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #543 `Na <- (Al<=0, Si<=0, Type<=1) [RHS<=0.8]` | #526, #527, #531, #548, #550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #569 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #753, #754 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #723 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #766, #776, #784 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #729, #731, #745, #756, #759, #793, #795 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #748 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #781, #786, #804 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #749 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #767, #768, #773, #783, #787, #803 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.2 | #769 `Mg <- (Al<=0.6, Ca<=1, K<=0.2, Na<=0.5, Si<=0, Type<=1) [RHS<=1.2]` | #774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #819 `Mg <- (Al<=0, Na<=0, Type<=2) [RHS<=1.1]` | #821, #825, #843, #886, #887 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #823 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #824, #836, #839, #851, #878, #879, #881 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #829 `Mg <- (Al<=0.5, Ca<=1, ID<=12, Na<=1.2, Si<=0) [RHS<=1.1]` | #901 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #918 `Mg <- (ID<=2, Na<=0.2, Si<=0.5) [RHS<=1.1]` | #833 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #846, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860, #894 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #863 `Mg <- (Al<=0.6, Ca<=4, ID<=2, Na<=0.2) [RHS<=1.1]` | #867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1009 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #986 `Mg <- (Al<=0.8, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=1]` | #922, #923, #1072 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #967 `Mg <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.4, Si<=0.7) [RHS<=1]` | #975, #976, #981, #1010, #1011, #1025, #1026, #1027, #1044, #1045, #1046, #1047, #1048, #1052, #1055, #1060, #1078, #1079, #1119 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #997 `Mg <- (Al<=0.6, Ca<=4, ID<=1, Na<=0.7) [RHS<=1]` | #1001, #1013, #1064 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #998, #1000, #1014, #1033 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #999 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1015, #1067, #1111 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1132 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #1125, #1160, #1166, #1232, #1289, #1375 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #1185 `Mg <- (Al<=0, Na<=0, Type<=0) [RHS<=0.9]` | #1134, #1379 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1169 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0, Type<=0) [RHS<=0.9]` | #1241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1216 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1176, #1180, #1437 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1207 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #1178, #1179 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1182 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1376 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1193 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1188, #1204 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1311 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1218, #1312, #1339 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1219 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1220 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.8, Si<=0.4) [RHS<=0.9]` | #1317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1444 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #1518, #1590, #1596 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1595, #1630, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #1462 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #1492 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1465 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1484 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1467, #1623 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1591 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #1493, #1512, #1516 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #1506 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1599 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #1532, #1624 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1654 `Mg <- (Al<=0.5, ID<=1, Na<=1.2, Si<=0.7) [RHS<=0.8]` | #1566, #1570, #1575, #1655 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1717, #1748, #1758, #1787 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1710 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1755, #1779 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771, #1772, #1782, #1790, #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.7 | #1781 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1895 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.5]` | #2015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017, #2041, #2043, #2044, #2052, #2060 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1965 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #1900, #1902, #1903, #1905, #1941 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1950 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.7) [RHS<=0.5]` | #1915 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1966 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #1936, #2014, #2023, #2026, #2034 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1944 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #1945, #1951 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #2118 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2086, #2107, #2119 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2105, #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #2108 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2152 `Mg <- (ID<=2, K<=0, Si<=0.1) [RHS<=0.3]` | #2207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2193, #2194, #2196, #2197, #2215, #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #2159 `Mg <- (ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2200, #2201 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2198 `Mg <- (Al<=0.1, ID<=2, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.3]` | #2208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2264 `Mg <- (ID<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2232, #2233, #2289, #2306 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2263 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2442 `Al <- (Ca<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=1.2]` | #2409 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2418 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #2410, #2414, #2443, #2460, #2461, #2463, #2511 | condizione ridondante × 7 |
| RHS=Al, soglia 1.2 | #2517 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #2412 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2522 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.3, Type<=3) [RHS<=1.2]` | #2413 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2419 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #2453 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2427 `Al <- (Ba<=0, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2420, #2471, #2473, #2487, #2499, #2509, #2515 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2421, #2472, #2483, #2502 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2422 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #2470, #2504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501, #2508, #2510, #2512 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2464, #2469, #2503, #2514 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2428 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2430, #2462, #2490 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444, #2445, #2457, #2459, #2489 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493, #2496, #2527 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2468 `Al <- (K<=1.2, Na<=0.1, Type<=0) [RHS<=1.2]` | #2437, #2480, #2533 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2446 `Al <- (Ca<=0, Mg<=1.2, Na<=0.2, Si<=1.2) [RHS<=1.2]` | #2449, #2450 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2448 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #2447, #2531 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2486, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2506 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2474 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2536, #2582, #2621, #2647, #2648, #2682, #2695, #2698 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546, #2733 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2537, #2541, #2545, #2547, #2551, #2594, #2595, #2600, #2601, #2615, #2622, #2701, #2702, #2713 | condizione ridondante × 14 |
| RHS=Al, soglia 1.1 | #2686 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #2538, #2544, #2604, #2605, #2684 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2717 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #2543 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2548, #2550, #2570, #2571, #2617, #2618, #2635, #2677, #2678, #2679 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667, #2724 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2555 `Al <- (ID<=8, Si<=0.1) [RHS<=1.1]` | #2680 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2556, #2565, #2580, #2616, #2630, #2631, #2632, #2645, #2668, #2669, #2690, #2699 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2568, #2628, #2673, #2692, #2700, #2703, #2710 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2726 `Al <- (ID<=9, Na<=0.2, Si<=1.2) [RHS<=1.1]` | #2561, #2649, #2651 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2671 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.6) [RHS<=1.1]` | #2562, #2579, #2588, #2607, #2653, #2655, #2657, #2670, #2719 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2627, #2663, #2666, #2694, #2696 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2650, #2709, #2727 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2646, #2683, #2728 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2659 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2661, #2737 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2575 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2583, #2603, #2660 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2613 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #2576, #2578, #2611, #2735 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2612, #2640, #2681, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581, #2697, #2730 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2589 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #2597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2596, #2720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2704 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2793 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2739, #2831, #2853, #2893, #2952, #2958, #2959, #2968, #2985, #3000 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2740 `Al <- (Ba<=1, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2794, #2861, #2967, #2984, #3001 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2838, #2894, #2986 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2837 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=1.2, Na<=0.2) [RHS<=1]` | #2743, #2868, #2927, #2941 | sbilanciata × 4 |
| RHS=Al, soglia 1 | #2744 `Al <- (ID<=12, K<=0.5, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1]` | #2859, #2939, #2940 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2745, #2797, #2884, #2890, #2938, #3005, #3021 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2747, #2805, #2845, #2852, #2857, #2858, #2866, #2914, #2922, #2947, #2949 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2752, #2803, #2809, #2810, #2830, #2846, #2848, #2849, #2901, #2902, #2903, #2933, #2978, #2981, #3017 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2770, #2827 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2750, #2781, #2869 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2751 `Al <- (Ba<=1, K<=0.4, Na<=0, Si<=0.3) [RHS<=1]` | #2771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2753, #2891, #3006 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2800, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755, #2860 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2885, #2916, #2937 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2757, #2917, #2936, #2970, #3022 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2779, #2784, #2911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2777, #2785, #2877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2906 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #2764, #2766, #2769, #2787, #2818, #2904, #2944, #2955, #2977 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2767 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #2976 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2982 `Al <- (Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #2768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821, #2888 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2774 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2873, #2990 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2791 `Al <- (Ca<=1, ID<=12, K<=0, Si<=0.6) [RHS<=1]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3010 `Al <- (Ba<=1, ID<=7, Na<=0.6, Si<=0.4) [RHS<=1]` | #2795, #2833, #2840, #2963, #3002, #3009 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2844, #2855, #2897, #2919, #2950, #2972, #3003 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2799 `Al <- (Ca<=1, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #2807, #2851, #2865, #2948 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2836, #2867, #2882, #2925, #2926, #2997, #3008, #3011 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2812 `Al <- (Ca<=0, ID<=12, Si<=0.6) [RHS<=1]` | #2988 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2824 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #2826, #2862, #2863, #2872, #2929, #2930, #2983, #2999 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2829 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #2991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2832 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #2839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2924, #2961 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2841 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #2842, #2843 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2850, #2910, #2956, #2957, #2998 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2935, #2954, #2992 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2896 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #2898, #2920 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2912 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=3) [RHS<=1]` | #2931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004, #3023 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2962 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #3007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3064, #3166, #3172, #3188, #3253, #3396 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3029, #3068, #3236, #3238, #3379, #3403 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3333, #3340 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3334 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3033, #3189 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3178 `Al <- (Ca<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3034, #3035, #3113, #3181, #3190, #3192, #3204, #3335, #3336, #3371 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3193, #3237, #3243, #3338 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232, #3432 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3215, #3280, #3297, #3309, #3352, #3406, #3412 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3045, #3046, #3112, #3141, #3144, #3212, #3214, #3289 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3058, #3060, #3115, #3275, #3312, #3314 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3075, #3086, #3109, #3207, #3283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3080, #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3051 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #3085, #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3054, #3131, #3358, #3418 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059, #3173, #3198 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3264 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #3061, #3315 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3063 `Al <- (ID<=2, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3164 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3066, #3171, #3197, #3272, #3276, #3277, #3290, #3295, #3317 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3223 `Al <- (Ca<=0, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3076, #3078, #3079, #3118, #3206, #3208, #3285, #3318, #3353, #3354, #3355, #3363, #3384, #3385 | condizione ridondante × 14 |
| RHS=Al, soglia 0.9 | #3081 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #3090, #3439 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3157 `Al <- (Ca<=1, K<=0, Mg<=1.2, Si<=0.2) [RHS<=0.9]` | #3082, #3110, #3221, #3438 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3341, #3368, #3391 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3091 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3092, #3093, #3134, #3135, #3219, #3324, #3381, #3382 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3094, #3099, #3136, #3137, #3138, #3229, #3386 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3096, #3139, #3140, #3288, #3323, #3387 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3105 `Al <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0, Si<=0.5) [RHS<=0.9]` | #3220 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3106 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3111, #3187, #3252, #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3216, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3119 `Al <- (Ca<=1, K<=0.2, Si<=0, Type<=3) [RHS<=0.9]` | #3209 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3120 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #3299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3307 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #3121, #3122, #3278 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3123 `Al <- (ID<=9, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=0.9]` | #3305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3408 `Al <- (ID<=2, Na<=0.2, Type<=1) [RHS<=0.9]` | #3126, #3325, #3326, #3344, #3347, #3421 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3146 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #3128, #3163, #3254, #3255, #3256, #3257, #3258, #3301, #3313, #3375, #3397, #3398, #3399, #3400, #3401 | condizione ridondante × 15 |
| RHS=Al, soglia 0.9 | #3442 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #3129, #3225, #3230, #3423 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202, #3203, #3417 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3261, #3273, #3303 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3161 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #3342 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3165 `Al <- (ID<=7, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3168 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3167, #3372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3175 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3170, #3196, #3270, #3373 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3268 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3174, #3194, #3195, #3267 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #3235 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #3179, #3183, #3185, #3191, #3263, #3265, #3337, #3339, #3446 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3356 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3357, #3359, #3420 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3239, #3332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3304, #3306, #3380 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3410 `Al <- (Mg<=0, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.9]` | #3319 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3521 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3450, #3453, #3534, #3535, #3558, #3571, #3576, #3583, #3587, #3589 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451, #3588 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3543, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3469, #3636, #3754 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3460 `Al <- (ID<=12, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #3463, #3712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3493, #3599, #3711, #3726 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3473 `Al <- (ID<=7, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #3462, #3657, #3713 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3476, #3478, #3524, #3563, #3684, #3699, #3700, #3701, #3710, #3720, #3721, #3722 | condizione ridondante × 12 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3512, #3528 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3670 `Al <- (Ca<=0, ID<=1, Si<=0.6) [RHS<=0.8]` | #3481, #3483, #3690 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3511, #3527, #3590 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3492 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3486, #3495, #3561 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3509, #3525, #3591 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3510, #3526, #3592, #3724 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3490, #3513, #3560, #3593 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3723 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3491, #3500, #3516, #3532, #3533, #3562, #3596, #3672, #3704, #3706, #3709, #3730 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3514, #3530, #3594, #3707, #3728 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3515, #3531, #3595 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3501 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3498, #3499, #3731 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3505 `Al <- (K<=1.2, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3508, #3539, #3573, #3574, #3575, #3577, #3623, #3647, #3649, #3650, #3653, #3654, #3678, #3680, #3681, #3698, #3715 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.8 | #3694 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #3507, #3645 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3520 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3517, #3566, #3569, #3642, #3746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3518 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #3565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3597 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3519, #3568, #3582, #3625, #3697, #3745 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #3523 `Al <- (Ca<=0, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=0.8]` | #3555, #3556, #3578, #3624, #3632, #3673, #3676, #3677 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3659 `Al <- (ID<=1, K<=0.4, Na<=1.2, Si<=0.4) [RHS<=0.8]` | #3536, #3618, #3658 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3538 `Al <- (ID<=1, K<=1.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #3665, #3735, #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3696 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #3542 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3736 `Al <- (Ba<=1, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3564, #3629, #3656, #3666 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606, #3608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3611, #3641 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3627 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3664, #3734 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3662, #3737 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3651 `Al <- (K<=0.3, Mg<=1.2, Na<=0.3, Si<=0, Type<=1) [RHS<=0.8]` | #3635, #3652, #3682 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3667 `Al <- (ID<=12, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3777, #3780, #4059 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3760, #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #3814, #3881, #3907, #3957, #3964, #3992, #4075 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.7 | #3798 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #3785, #3837, #3839, #3951, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3786 `Al <- (Ca<=1, K<=0, Na<=0, Si<=0.1) [RHS<=0.7]` | #3840, #3849, #3981, #3982, #4018 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3792 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.7]` | #3865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3809 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #3793, #3821, #3857, #3866 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3808 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #3795, #3820, #3860, #3861 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3946, #3947, #4007 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3805, #3922, #3971, #4012, #4058 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3926 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #3806, #3855 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3906 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3807, #3859 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3988 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #3813, #3816, #3882, #3941, #4034, #4037 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3815, #3896, #3910, #4076 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #3817 `Al <- (Ca<=0, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #3830, #3831, #3962, #3966, #3968, #4072 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3989, #4050 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3980, #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4089, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #4004, #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3921, #4048, #4091 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4038, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4088 `Al <- (Ba<=1, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3833, #3995, #4040, #4044 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3844, #3883, #3884, #3938, #3952, #3994, #4003, #4042 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3843, #3897, #3939, #4035 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4052 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3845 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4024 `Al <- (Ca<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #3850, #3932, #4005, #4065, #4066, #4068 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3894 `Al <- (ID<=8, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3856, #3903, #3904, #3972, #3974 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3891 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.7]` | #3862 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3916 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3878 `Al <- (ID<=8, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4056 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3905, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3890 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3892, #3918, #3925 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3893 `Al <- (ID<=2, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=0.7]` | #3923, #4078 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4071 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #3895, #3908, #4060, #4077, #4099 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #3919 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4031 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3990 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3993 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4041 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #3996 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4015 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #4057 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4100 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4101, #4109, #4110, #4163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4102 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #4179, #4180, #4334, #4342, #4346 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4125 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #4130, #4157 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129, #4159, #4277, #4446 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4169, #4190, #4317, #4322, #4427, #4469, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4289 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4138, #4381, #4405 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4291 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4139, #4406 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4151, #4383, #4391, #4408, #4413, #4436 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.6 | #4301 `Al <- (Ca<=0, ID<=1, Si<=0.4) [RHS<=0.6]` | #4144, #4146, #4182, #4207, #4361 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4198, #4199, #4202, #4213 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4158 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #4437 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4164 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=2) [RHS<=0.6]` | #4221, #4468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4167 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #4396, #4441, #4470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4181, #4310, #4315, #4316, #4339, #4458 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4335 `Al <- (Ba<=0, ID<=10, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.6]` | #4183, #4187, #4337, #4338 | sbilanciata × 4 |
| RHS=Al, soglia 0.6 | #4184 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #4343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4407 `Al <- (Ba<=0, ID<=6, Mg<=0, Na<=0.5, Si<=0.5) [RHS<=0.6]` | #4185, #4230, #4235, #4312, #4313, #4336, #4358, #4365, #4419, #4430, #4442 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4186, #4237, #4266, #4344, #4366 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4194 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=1.2, Si<=0.2) [RHS<=0.6]` | #4399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4222 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #4435 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4232, #4362 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4426 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4233, #4268 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4234 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #4240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4420 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4238, #4370 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4247 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4239, #4267, #4363 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4246 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #4457 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4296 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4297, #4439 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4303 `Al <- (Ba<=0, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4352, #4460 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4305 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4429 `Al <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4306 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4440 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0.6]` | #4367 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4515, #4553, #4659, #4717 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4731 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4627 `Al <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #4521, #4524, #4568 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4527 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #4531, #4613, #4702, #4708, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #4556 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #4600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4648 `Al <- (ID<=10, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.5]` | #4561, #4562, #4644, #4645, #4649, #4658, #4716 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4636 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4578, #4581, #4639, #4735, #4757, #4765 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4592 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #4607 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4733 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4610, #4693, #4742 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4650 `Al <- (ID<=2, K<=1.2, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4665 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=0.5]` | #4786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4680, #4684 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4683 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0, Si<=0.6) [RHS<=0.5]` | #4758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4760 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=1, Si<=0.1) [RHS<=0.5]` | #4789 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4929, #4933 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4906, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #4976 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5004, #5015 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #5057 `Al <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #5073, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5123 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #5124, #5128, #5162, #5164, #5165, #5172, #5173, #5203, #5204, #5205, #5206, #5229, #5230, #5231, #5276, #5277, #5278, #5279, #5281, #5282, #5284, #5299, #5310, #5311, #5312, #5314, #5320, #5321, #5322, #5326, #5327, #5328, #5332, #5334, #5338, #5389, #5394, #5396, #5418, #5420, #5433, #5436, #5439, #5459, #5460, #5465, #5466, #5482, #5483, #5484, #5485, #5486, #5490, #5491, #5492, #5493, #5494, #5497, #5498, #5512, #5513, #5514, #5515, #5522, #5525, #5527, #5528, #5529, #5530, #5535, #5536, #5540 | condizione ridondante × 65; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125, #5258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5127 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.2]` | #5178, #5215, #5432, #5455 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5335 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #5129, #5381 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5303 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5131, #5237, #5324, #5340, #5342, #5368, #5392, #5449, #5470, #5507, #5518 | condizione ridondante × 11 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5201, #5304 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5133 `Si <- (Ca<=3, ID<=12, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5196, #5300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5305 `Si <- (ID<=4, K<=1.2, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5135, #5298, #5307 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5245, #5395, #5468 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5137, #5160, #5233, #5257, #5265, #5425, #5426 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5150, #5190, #5194, #5517 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5488 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #5151, #5287, #5446, #5448, #5463 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5531 `Si <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #5155, #5533 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5158 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #5423 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5163, #5267, #5336 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5174, #5371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5500 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5301 `Si <- (ID<=4, K<=0.5, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5197, #5249, #5360, #5391, #5397, #5526 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5437 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511, #5516 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5370, #5393 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5270, #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5217 `Si <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.2, Na<=0.5, Type<=3) [RHS<=1.2]` | #5224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5414 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #5220 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5221, #5313 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5413 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #5222 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5380 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=1) [RHS<=1.2]` | #5228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5234 `Si <- (Ba<=0, K<=0, Na<=0, Type<=4) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5399 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #5238, #5349, #5417 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5440 `Si <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5239, #5438 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5385, #5411, #5520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5247 `Si <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5337, #5469 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5248, #5296, #5302 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5509 `Si <- (Fe<=0, ID<=9, K<=0.5, Na<=0) [RHS<=1.2]` | #5255, #5256, #5350, #5442, #5443, #5444, #5541, #5542, #5543 | condizione ridondante × 9 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5259 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5266 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5344, #5416, #5534 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5489 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #5286, #5447, #5464 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5471 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5294 `Si <- (Al<=0.7, Mg<=0.2, Na<=0) [RHS<=1.2]` | #5354, #5356, #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5362 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5317, #5318, #5323 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5365 `Si <- (Al<=0.2, ID<=5, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5461 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5388 `Si <- (Al<=0.7, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.2]` | #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5407 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #5405, #5477 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5523 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5544 `Si <- (Al<=0, ID<=3, Na<=1.2) [RHS<=1.1]` | #5546, #5548, #5549, #5550, #5551, #5555, #5557, #5571, #5573, #5575, #5576, #5578, #5583, #5585, #5586, #5622, #5623, #5628, #5630, #5631, #5632, #5633, #5636, #5641, #5647, #5648, #5649, #5730, #5738, #5739, #5746, #5747, #5765, #5773, #5774, #5775, #5776, #5778, #5779, #5786, #5787, #5788, #5789, #5790, #5792, #5793, #5794, #5806, #5809, #5810, #5820, #5831, #5832, #5833, #5834, #5835, #5837, #5839, #5840, #5841, #5856 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5547 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1.1]` | #5556, #5664, #5669, #5674, #5785 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5634 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #5553, #5638, #5696, #5715, #5716, #5807 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725, #5761 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5639, #5847 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5828 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5599 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5567, #5572, #5593, #5595, #5743 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5625 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5569, #5588, #5690, #5791 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5732 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5582, #5736, #5737 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5580 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #5600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5584 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #5594, #5598, #5688, #5741, #5745, #5748, #5826, #5836, #5838 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5782 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #5587 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5591 `Si <- (ID<=7, K<=1.2, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5602, #5646, #5749, #5851 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5605 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.2, Type<=1) [RHS<=1.1]` | #5714, #5759 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5705 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #5609 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830, #5842, #5853 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #5808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5626 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5848 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #5642, #5829 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5643 `Si <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=0, Type<=3) [RHS<=1.1]` | #5644, #5703 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5758 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5706 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=4) [RHS<=1.1]` | #5846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5717 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5708 `Si <- (K<=0, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.1]` | #5710, #5711, #5721, #5726, #5852 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5718 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5723 `Si <- (Al<=0.6, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.1]` | #5724, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5777 `Si <- (Ba<=2, Ca<=1, ID<=12, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #5796, #5797 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5799 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5815 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5801 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5802, #5803 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5857 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #5861, #5862, #5863, #5864, #5865, #5868, #5869, #5871, #5880, #5890, #5892, #5893, #5896, #5903, #5940, #5949, #5951, #5982, #5983, #5991, #5994, #5996, #5998, #6000, #6001, #6002, #6003, #6004, #6006, #6084, #6087, #6088, #6089, #6093, #6099, #6100, #6102, #6105, #6106, #6107, #6111, #6116, #6117, #6121, #6124, #6163, #6166, #6175, #6176, #6177, #6179, #6181, #6186, #6187, #6199, #6200, #6201, #6202, #6203, #6204, #6205, #6206, #6207, #6208, #6209, #6210, #6211, #6213, #6214, #6215, #6219, #6222, #6226, #6227, #6228, #6229, #6230, #6231, #6232, #6256, #6257, #6258, #6259, #6260, #6263, #6264, #6265, #6266, #6268, #6269, #6270, #6282 | condizione ridondante × 84; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5987, #6119, #6168 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #5859, #5866, #5937, #5941, #5995, #6013, #6134, #6153, #6223 | condizione ridondante × 9 |
| RHS=Si, soglia 1 | #5860 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #6130, #6135, #6146 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5867 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5870, #6082 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5907, #5908, #5909, #6238, #6246 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #6218 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5911 `Si <- (ID<=12, K<=1.2, Mg<=0, Na<=0.1) [RHS<=1]` | #5882, #5912, #6101, #6184 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5883, #5921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5888 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #5884, #6005 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5889 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #5885, #5886, #5920, #6008 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5887 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5894 `Si <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.3) [RHS<=1]` | #6091 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #6112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #5923, #6118, #6167, #6169 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5901 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #5900, #5914, #6122 | sbilanciata × 3 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5933 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #5904, #6159 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6051 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #5905, #6140, #6144, #6224, #6284 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5917 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6014, #6253 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6274 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5939, #6133, #6139, #6160 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5947, #6092, #6254 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6080, #6090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5950 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #5955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6113 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5952 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6096 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #5956, #6065, #6097, #6098, #6114, #6115, #6185, #6261 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #5988 `Si <- (Al<=0.6, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #6038, #6079, #6188, #6195 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6276 `Si <- (Al<=0.6, K<=0, Mg<=0.7, Na<=0) [RHS<=1]` | #5989, #5990, #6068, #6125, #6194, #6196 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6007 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6017 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.3) [RHS<=1]` | #6085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6057 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6064, #6189, #6212 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6108 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.7) [RHS<=1]` | #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6126 `Si <- (Al<=0.7, K<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6136 `Si <- (Al<=0.3, K<=0.4, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6220 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6151 `Si <- (Al<=0.1, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.6, Type<=0) [RHS<=1]` | #6155, #6162, #6178, #6180 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #6182 `Si <- (Al<=1.1, ID<=3, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #6183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6216 `Si <- (Ba<=0, K<=0, Na<=0, Type<=1) [RHS<=1]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6236 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1]` | #6237, #6252 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6262 `Si <- (Al<=0.3, Ca<=1, ID<=12, Mg<=0, Na<=0.4) [RHS<=1]` | #6278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6293 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #6285, #6286, #6287, #6288, #6289, #6290, #6291, #6292, #6304, #6328, #6334, #6363, #6367, #6370, #6455, #6472, #6476, #6477, #6479, #6480, #6482, #6508, #6511, #6512, #6516, #6517, #6518, #6519, #6520, #6521, #6523, #6526, #6527, #6540, #6541, #6542, #6543, #6544, #6546, #6547, #6548, #6549, #6550, #6551, #6560, #6562 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6294 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #6303, #6312, #6313, #6474 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6307, #6318 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6305 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6319, #6362, #6364, #6413, #6423, #6425, #6436, #6473, #6481 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6306 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #6470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6309 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #6385, #6420 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6314 `Si <- (ID<=5, K<=1.2, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6411, #6475 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6372 `Si <- (Al<=0.1, K<=0, Na<=0, Type<=1) [RHS<=0.9]` | #6325, #6459, #6522, #6554 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6375 `Si <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6337, #6356, #6416 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6469 `Si <- (Al<=0.4, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6373 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6563 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #6374, #6415 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6410 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6561 `Si <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.4) [RHS<=0.9]` | #6412 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6417 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #6435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6449 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6440, #6456 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6450 `Si <- (K<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=0.9]` | #6454, #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6451 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #6453, #6460, #6465, #6556 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6452 `Si <- (K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6466 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6468 `Si <- (Al<=0.7, K<=0.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6505 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6639 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #6564, #6565, #6566, #6567, #6568, #6569, #6570, #6571, #6572, #6590, #6591, #6592, #6596, #6597, #6624, #6631, #6632, #6635, #6642, #6643, #6644, #6645, #6647, #6648, #6650, #6651, #6730, #6731, #6732, #6733, #6734, #6736, #6737, #6738, #6739, #6740, #6741, #6743, #6746, #6747, #6748, #6749, #6750, #6753, #6754, #6755, #6767, #6768, #6769, #6777, #6779, #6807, #6808, #6809, #6810, #6811, #6812, #6813, #6814, #6815, #6816, #6817, #6818, #6819, #6857, #6858, #6859, #6860, #6861, #6862, #6863, #6864, #6865, #6866, #6867, #6868, #6870, #6871, #6873, #6875, #6876, #6880, #6882, #6883 | condizione ridondante × 84 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6575, #6595, #6691, #6729, #6772, #6773, #6884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #6598 `Si <- (ID<=12, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6589, #6778 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6599, #6602, #6728, #6852 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6776 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #6594, #6601, #6869 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6600 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.1) [RHS<=0.8]` | #6719, #6783, #6786 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6877 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #6623 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6625, #6723, #6835 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6626, #6692, #6694, #6721, #6727, #6798, #6836 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #6627 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6628 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6634, #6770, #6796, #6839 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6744 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6629, #6667, #6668, #6699, #6702, #6707, #6708, #6745, #6874, #6879 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6633, #6881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6669 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6688 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6716, #6752 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800, #6804, #6840 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6886 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #6888, #6892, #6893, #6894, #6908, #6909, #6914, #6915, #6916, #6917, #6918, #6951, #6952, #6953, #6954, #6955, #6957, #6958, #6960, #6967, #6968, #6969, #6970, #6971, #6972, #6973, #6975, #6976 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6887 `Si <- (Al<=0.1, ID<=12, Na<=0) [RHS<=0.7]` | #6910, #6912, #6959, #6974 | condizione ridondante × 4 |
| RHS=Si, soglia 0.6 | #6979 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #6980, #6981, #6982, #6984, #6987, #6991, #6992, #6993, #6994, #7001, #7005, #7014, #7016, #7017, #7033, #7034, #7038, #7039, #7040, #7041, #7042, #7043, #7048, #7050, #7051, #7054 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7007 `Si <- (Al<=0.1, ID<=12, K<=1.2, Na<=0) [RHS<=0.6]` | #6998, #7002, #7009, #7011, #7012, #7013, #7015, #7018, #7020, #7026, #7031, #7032, #7035, #7046 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.6 | #7044 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #7045, #7047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #7061 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #7057, #7058, #7074, #7075, #7076, #7077, #7078, #7079, #7080, #7091, #7134, #7135, #7136, #7137, #7138, #7140, #7142, #7143, #7144, #7145, #7146, #7147, #7148, #7155, #7156, #7157, #7158, #7159 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7102 | condizione ridondante × 1 |
| RHS=Si, soglia 0.4 | #7179 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #7161, #7162, #7163, #7166, #7180, #7181, #7182, #7183, #7184, #7185, #7186, #7189, #7190, #7191, #7192, #7193, #7194, #7195, #7196, #7197, #7198, #7199, #7207, #7208, #7209 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Si, soglia 0.3 | #7214 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #7215, #7223, #7224, #7225, #7226, #7227, #7228, #7229, #7230, #7231, #7234, #7235, #7236, #7237, #7238, #7239, #7240, #7241, #7245 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #7246 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #7248 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7278, #7303 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7251 `K <- (Al<=0.8, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7270, #7276 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7265, #7277 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7260 `K <- (Al<=0.6, Ca<=3, Si<=0) [RHS<=1.2]` | #7255, #7259, #7263, #7264, #7275, #7293, #7294 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7288 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7261, #7273, #7300 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7262 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #7290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7267 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=1.2]` | #7268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7269, #7302 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7286, #7299 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7308 `K <- (Al<=0.2, Na<=1.2, Si<=0) [RHS<=1.1]` | #7315, #7317, #7319, #7327, #7338, #7419, #7424 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7416 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #7311, #7380, #7387 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7313, #7322, #7324, #7342, #7366, #7369, #7370, #7384, #7389 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7336 `K <- (Al<=0.5, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7314, #7404, #7425, #7429 | sbilanciata × 4 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7320, #7321, #7326, #7345, #7390, #7391, #7414 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7325 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=1.2, Type<=1) [RHS<=1.1]` | #7323, #7376 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7328, #7344, #7365, #7377, #7379, #7385 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7329, #7347, #7421, #7427 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7330, #7420, #7423 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7426 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7331, #7428 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7333 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.9) [RHS<=1.1]` | #7335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7337 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #7354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7348 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7399 `K <- (Al<=0.4, Ba<=2, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7349, #7350, #7400 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7381 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395, #7396 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7361 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.2) [RHS<=1.1]` | #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7363, #7372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7402 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #7371 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7417 `K <- (Ca<=1, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7392, #7413 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409, #7415 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7434 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7433, #7474, #7498, #7500, #7515, #7516, #7548, #7565, #7568 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 1 | #7484 `K <- (Al<=1.2, Ba<=0, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=1]` | #7435, #7483, #7540, #7569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #7587 `K <- (Ba<=0, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7463, #7528, #7560, #7586 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #7437 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Type<=1) [RHS<=1]` | #7464 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7440, #7470, #7482, #7494, #7547, #7561, #7563, #7575 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7537 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | #7443, #7444 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7453, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7454, #7532, #7542, #7546 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7476 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #7448, #7472, #7473, #7499, #7501, #7514, #7517, #7566, #7567 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7452, #7588 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7507 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #7455, #7531, #7534 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456, #7466 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460, #7544 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7509 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7520, #7530, #7541 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7479 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.6) [RHS<=1]` | #7480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7487 `K <- (Al<=1.1, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=1]` | #7486, #7555, #7557 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | #7488, #7490, #7529, #7550, #7551, #7552, #7553, #7554 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 1 | #7576 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7503, #7518 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7579 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7564, #7571, #7572 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7524 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #7535 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7581 `K <- (Ca<=0, Si<=1.2, Type<=2) [RHS<=1]` | #7526, #7558, #7559, #7573, #7574, #7592 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7536, #7556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7582 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #7577, #7584 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7583 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #7578 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7742 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7596, #7634, #7646, #7648, #7652, #7653, #7672, #7680, #7726 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #7698 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.9, Type<=3) [RHS<=0.9]` | #7597, #7628, #7697 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7639 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #7598, #7642, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7747 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7600, #7619, #7620, #7625, #7626, #7709, #7710, #7751 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7686 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #7602, #7607, #7608, #7609, #7612, #7614, #7624, #7636, #7637, #7638, #7654, #7655, #7684, #7688, #7713, #7714, #7715, #7717, #7736, #7737, #7739, #7743, #7744, #7755, #7756 | condizione ridondante × 24; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7687 `K <- (Ca<=1, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7610, #7615, #7617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7627, #7676, #7690, #7750 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #7712 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #7613, #7640, #7657, #7723, #7732, #7738, #7741 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7618 `K <- (Al<=0.5, Ca<=0, Si<=1.2) [RHS<=0.9]` | #7661, #7662, #7685, #7700, #7706, #7734, #7735, #7754 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7622, #7623, #7692 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7630, #7635, #7668, #7683, #7696 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7632 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7633, #7641, #7721 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7643 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=0.9]` | #7645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7729 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1) [RHS<=0.9]` | #7647, #7656, #7665, #7670, #7681, #7719, #7731 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7649, #7703, #7740 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7650, #7671, #7673, #7699, #7704, #7705 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #7691 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7663, #7664, #7720 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7711 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7682 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.9) [RHS<=0.9]` | #7678, #7702 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7722 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7727 `K <- (Al<=1.2, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7749 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8142 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #7761, #7784, #7787, #7888, #7893, #7957, #7969, #7996 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #7935 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #7762, #7800, #7829, #7958, #7971 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8030 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #7763, #8099 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8103 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.8]` | #7765, #7947, #8078 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7766, #7791, #7794, #7880, #8080, #8109 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7789, #7869, #7870, #7871, #7874, #7890, #8004, #8026, #8027, #8033, #8090 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7786, #7974 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7830, #7889, #7900, #7931 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7772, #7812, #7840, #7841, #7843, #7847, #7912, #7915, #7918, #7985, #8045, #8091, #8096, #8131 | condizione ridondante × 14 |
| RHS=K, soglia 0.8 | #7773 `K <- (Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7781, #7844, #7987, #7989, #8044, #8115, #8116 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7913, #7914, #7919, #7920, #7986, #8046, #8051, #8062, #8063, #8092, #8093, #8097, #8098 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8137 `K <- (Ba<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #7777, #8038 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7806 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #7778, #7927, #8054, #8057, #8058, #8064, #8112, #8127, #8130, #8132, #8154 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #7779 `K <- (Ca<=1, ID<=12, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #8118, #8134 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7837, #7865, #7904, #8119 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7908 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #7782, #7836, #7906, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #8041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8083 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=4) [RHS<=0.8]` | #7785, #7792, #7954, #7955, #8100 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7881, #7894, #7933, #7934, #7960, #7966, #7999, #8000, #8003, #8013, #8072, #8073 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7964, #8001, #8002, #8007, #8009, #8017 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7802 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.2) [RHS<=0.8]` | #8037, #8150 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7805, #7860, #7905, #8035 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8021 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #7807, #7810, #7885, #7994, #8067 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7887 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.1, Type<=1) [RHS<=0.8]` | #7809, #7882 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7811, #7988, #7990 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #8082 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #8101 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7956 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8075 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #7820, #7835, #7995 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7821, #7825, #7827 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7826, #7896, #7963, #8008, #8010, #8015 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7967 `K <- (Al<=1, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #7828, #7854, #7965, #7968, #7975, #7976, #7978, #7979, #8016, #8040 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7832, #7833, #7875, #8025 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #7838, #7853, #8095 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8049, #8050 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8066 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #7850 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8157 `K <- (Ca<=1, ID<=7, Na<=1.2) [RHS<=0.8]` | #7852, #7879, #8158 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #7859, #8110 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7937 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.2) [RHS<=0.8]` | #7861, #8043 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7928 `K <- (Al<=0.4, Ca<=1, ID<=12, Na<=1) [RHS<=0.8]` | #7862, #7929, #7939, #8133 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7922, #8094 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884, #7962, #7977 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7886, #7898, #7993, #8069, #8070 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #8005 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #7891, #7970, #8011 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8006 `K <- (Al<=0.3, Ba<=0, Ca<=6, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7892, #7959 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7895, #7950, #7961, #8014 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7897 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #7899, #8068, #8071 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7909, #8081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7903 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924, #8047, #8125 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7925 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=1.1) [RHS<=0.8]` | #8048 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #8126 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7981 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8085, #8124 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7984 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8102 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #7946, #7953, #8077, #8084 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7980 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8147 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7973, #8146 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7982 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8024 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7992 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7998 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #8074 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8107, #8108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #8104, #8105, #8120, #8121, #8143, #8144 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #8055 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #8114 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8060 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=10, Si<=1.2) [RHS<=0.8]` | #8061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8076 `K <- (Ca<=0, Na<=0.5, Type<=3) [RHS<=0.8]` | #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8086 `K <- (Al<=1.2, Ca<=2, Si<=0, Type<=4) [RHS<=0.8]` | #8087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8122 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #8106, #8145 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8705 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8159, #8706 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8161, #8234, #8235, #8556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8162, #8166, #8200, #8236, #8301, #8303, #8382, #8385, #8396, #8472, #8655 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8169 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.2) [RHS<=0.7]` | #8163, #8555, #8558 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8440 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8574 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8170 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.2) [RHS<=0.7]` | #8366 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8615 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=12, Na<=0.6) [RHS<=0.7]` | #8174, #8339, #8515 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8177, #8346, #8452, #8469, #8476, #8659 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8179, #8347, #8348, #8451, #8468, #8477, #8561, #8660 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370, #8373, #8424 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8182 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.2) [RHS<=0.7]` | #8263, #8294, #8406, #8439, #8479 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8362, #8459, #8460, #8566, #8618, #8658, #8668, #8734 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8212, #8239, #8290, #8360, #8667, #8733 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8185 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8211, #8225, #8240, #8264, #8296, #8407, #8431, #8438, #8455, #8475, #8495, #8520, #8564, #8612, #8669, #8713, #8735 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8386, #8593 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8189 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #8187, #8213, #8461 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8508 `K <- (Al<=0.3, Ca<=1, ID<=12, Si<=0.4) [RHS<=0.7]` | #8188, #8624 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8467 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8191, #8197, #8238, #8367, #8661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8217, #8281, #8282, #8597, #8600, #8604 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8584, #8636, #8645 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8398 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8416, #8664, #8696, #8716 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8204, #8205, #8206, #8207, #8208, #8218, #8237, #8262, #8280, #8283, #8288, #8305, #8306, #8390, #8413, #8437, #8441, #8443, #8489, #8490, #8491, #8516, #8519, #8521, #8528, #8530, #8571, #8577, #8579, #8580, #8583, #8611, #8622, #8627, #8714, #8727, #8730, #8731, #8732, #8750, #8759, #8760, #8761 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8209 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8518, #8563, #8567 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8751 `K <- (Ba<=0, ID<=2, Na<=1.1, Si<=1.2) [RHS<=0.7]` | #8214, #8223, #8265, #8297, #8298, #8458, #8494, #8499, #8565, #8728 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8606 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #8215, #8676, #8691, #8711 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8737 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #8216, #8277, #8285, #8349, #8421, #8601, #8634, #8641, #8648, #8700, #8766 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8581 `K <- (Ca<=0, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8219, #8247, #8312, #8313, #8742 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8483, #8536, #8677 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8753 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8222, #8492, #8592 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8224, #8500, #8617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228, #8233 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8701 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.2) [RHS<=0.7]` | #8241, #8704 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8242, #8628, #8703, #8707 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8243 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #8629 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8244 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #8279, #8513, #8619, #8630, #8631, #8708 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8245 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #8271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8246 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #8487 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8422, #8639, #8709 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8522, #8748 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8531 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8250, #8273, #8449, #8524, #8541, #8552, #8553, #8749 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8744 `K <- (Ca<=0, Na<=0.5, Si<=1.1) [RHS<=0.7]` | #8251, #8317, #8638 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8272, #8302, #8523, #8543, #8544, #8550, #8573, #8602, #8607, #8697, #8746, #8747 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #8253 `K <- (Ca<=1, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8640, #8673, #8710, #8769 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8698 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.9, Type<=1) [RHS<=0.7]` | #8255, #8258 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8512 `K <- (Ca<=2, Mg<=1.2, Si<=0) [RHS<=0.7]` | #8259, #8428, #8637, #8642, #8653, #8712 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8408, #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8319 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311, #8689 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8320, #8529 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8274 `K <- (Ba<=0, Mg<=1.2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8286, #8596, #8632 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8276 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #8275, #8284, #8599 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8699 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8278, #8409, #8411, #8426, #8427, #8675 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8292, #8623 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8364, #8365, #8616, #8625 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8304 `K <- (Al<=1, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #8381, #8383, #8557 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8395 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8393 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #8309, #8389 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8644 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #8314, #8369, #8374, #8633, #8684, #8765 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8315 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8554 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8316, #8322, #8721 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8745 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #8321, #8404, #8635, #8650, #8652, #8715, #8740, #8762, #8764 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8608 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #8323, #8527, #8722 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8445 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8324, #8450 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8325 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8328, #8379 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8331, #8403, #8436 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8356 `K <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=0.7]` | #8335, #8354, #8415, #8663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8355 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8336, #8665, #8694, #8718 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8337, #8338, #8340, #8614, #8729 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8345 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8466, #8657 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8368, #8371, #8372, #8401, #8423, #8425, #8444, #8539, #8547, #8572, #8598, #8720, #8767, #8768 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #8375 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8376, #8540, #8548 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8387 `K <- (Ca<=1, ID<=1, Si<=1.2) [RHS<=0.7]` | #8621, #8758 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8429 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #8410 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8417, #8560 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8419 `K <- (Al<=0, Ba<=0, Mg<=1.2) [RHS<=0.7]` | #8683 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8432 `K <- (Ba<=0, Na<=0, Si<=1.2, Type<=0) [RHS<=0.7]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8595, #8646, #8685 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8686 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #8447, #8532, #8586, #8587, #8588, #8590, #8647, #8679 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8510 `K <- (Ca<=0, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8448 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8656 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8456, #8457, #8462, #8585 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8463 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8474, #8493 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8526 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8481, #8546, #8551 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8484, #8488, #8533, #8662 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8507 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=0.2) [RHS<=0.7]` | #8754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8725 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #8511, #8687 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8514 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=11, Type<=0) [RHS<=0.7]` | #8517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8670, #8671, #8672 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8610 `K <- (Al<=0, Ca<=1, Mg<=1.2) [RHS<=0.7]` | #8643, #8688 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8724 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #8692 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9104 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9658 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9529 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8925 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #8774, #8806, #8843, #8844, #8848, #8851, #8852, #8855, #8868, #8869, #8870, #8892, #8904, #8941, #8942, #8943, #8972, #8974, #8993, #9005, #9021, #9022, #9116, #9151, #9190, #9236, #9238, #9239, #9240, #9242, #9294, #9295, #9297, #9342, #9343, #9353, #9354, #9387, #9392, #9402, #9403, #9409, #9461, #9463, #9464, #9475, #9476, #9479, #9480, #9486, #9507, #9564, #9565, #9586, #9591, #9603, #9604, #9606, #9611, #9613, #9701, #9702, #9704, #9706 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9692 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9656 `K <- (Ca<=1, Na<=0.4, Si<=0) [RHS<=0.6]` | #8777, #8911, #8912, #9033, #9039, #9136, #9173, #9491, #9497, #9502, #9558, #9567, #9572, #9655, #9663, #9672 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9108, #9429, #9665 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8781, #8919, #9038, #9040, #9131, #9177, #9503, #9538, #9683 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #8786, #9065, #9094, #9225, #9235, #9245, #9518 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8790 `K <- (Al<=0.5, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8792 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056, #9364 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8794 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8900, #9055, #9057, #9471, #9473 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9086 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8795, #8802, #8862, #8901, #9012, #9058, #9082, #9517 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9366 `K <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #8798, #9223, #9365 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9218 `K <- (Ba<=1, ID<=12, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8799, #9062, #9248, #9369 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9096 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8902, #9063, #9367 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164, #9216, #9368 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804, #8928, #8931, #9544, #9546 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8927 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #8805, #8933, #9545 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8807 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.2) [RHS<=0.6]` | #8837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8809, #8877, #8881, #9036, #9101, #9168 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8810, #9292, #9451 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9351 `K <- (Al<=0.2, Ca<=1, Na<=0) [RHS<=0.6]` | #8811, #8882, #8884, #8885, #8887, #8953, #8979, #9035, #9099, #9181, #9269, #9298, #9395, #9511, #9535, #9536, #9657 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313, #9594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8813, #8886, #9273 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8814 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8820, #8824, #8938, #9390, #9457, #9559 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8834, #8835, #9202, #9214 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8816 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0) [RHS<=0.6]` | #9182, #9622 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8861, #9213, #9519, #9522, #9621 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8898, #8940, #8994, #9007, #9456 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9688 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #8821, #9233 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8907 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #8822, #8954, #8977, #9024, #9127, #9188, #9231, #9234, #9282, #9406, #9425, #9445, #9495, #9521, #9568, #9570, #9599, #9615, #9620, #9624, #9676 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #9095, #9115, #9447, #9585, #9699 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9204 `K <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #8825, #8827, #8860, #9206, #9401 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8828 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8857, #8859, #9203, #9371, #9372, #9374, #9383, #9398, #9400, #9560 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #8858, #8992, #9205, #9399 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9379 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Na<=1.1) [RHS<=0.6]` | #8830, #8832, #9212, #9378 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9002 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #8831, #9380, #9562 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #8833, #9209, #9210, #9370, #9381, #9465, #9466, #9467, #9514, #9520 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8836, #9000, #9296, #9373, #9384, #9600 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9119, #9120, #9122, #9437, #9481, #9485, #9527 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9125 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9577 `K <- (Ca<=1, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8845, #9605 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9578 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8846, #8847, #8849, #9084, #9161, #9566 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9080 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8850, #9614 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #8853, #9006, #9085, #9386, #9690 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8854 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #9388 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9091 `K <- (Ca<=2, ID<=3, Na<=0.4, Si<=1.2) [RHS<=0.6]` | #8856, #8987, #9250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8863 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #9029, #9337, #9631 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8865 `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | #8864, #8960, #8980, #9184, #9186, #9267, #9339, #9417, #9418, #9419, #9420, #9421, #9426, #9443, #9488, #9489, #9490 | condizione ridondante × 12; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9435 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8932, #8958, #9556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9432 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #8871 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8873 `K <- (Al<=0, Ba<=1, Ca<=2, Na<=0.5, Type<=4) [RHS<=0.6]` | #8874, #9100 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9344 `K <- (Al<=0, Ca<=2, Na<=0.4, Type<=4) [RHS<=0.6]` | #8875 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #8880, #9069, #9103 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9048 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #8883, #9049, #9707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8888 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9004 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #8889, #8890, #8939, #9207, #9208, #9222, #9389, #9454, #9455, #9458, #9474, #9563, #9687 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8891, #9200, #9385 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8894 `K <- (Al<=0.2, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #9251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9243, #9257 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8899 `K <- (Al<=1.2, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8905 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #9345, #9512 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8908 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9289 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8909, #8910, #8936, #9412 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8913 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8917, #8935, #9547, #9548, #9638, #9639 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9287 `K <- (Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | #8915, #8923, #8937, #8970, #8981, #9290, #9413, #9492, #9498, #9499, #9501, #9571, #9574, #9598, #9623 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #8916, #9307, #9316, #9394 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8921 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9281, #9664 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9436, #9555 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9325, #9643 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8926 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #9299, #9444, #9630 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8930 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.6]` | #8934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8945 `K <- (Al<=0, Ca<=1, Si<=0) [RHS<=0.6]` | #8975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8947 `K <- (Ba<=0, ID<=11, Si<=0) [RHS<=0.6]` | #8985, #9431, #9684 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9433 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8950 `K <- (Ba<=1, ID<=7, Si<=0) [RHS<=0.6]` | #9446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8957 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8955, #9434, #9523, #9525 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9438 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=0.6]` | #8956, #8973, #9117, #9118, #9482, #9483, #9484, #9524 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959, #9414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9573 `K <- (Al<=0.8, Mg<=0.4, Si<=0, Type<=4) [RHS<=0.6]` | #8961, #9195, #9496, #9617, #9619, #9662 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9265 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #8962, #9150, #9329, #9534, #9551, #9647 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8965 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #9645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9268 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #8967, #9019, #9311, #9312, #9314, #9348, #9350, #9450 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9070, #9072, #9552 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9550 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #8971, #9142, #9145, #9557 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8976 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #9277, #9671, #9677 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9175, #9415, #9422 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9112 `K <- (Ca<=2, ID<=12, Si<=0) [RHS<=0.6]` | #8986, #9230 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9220 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8991 `K <- (Al<=0, ID<=12, Mg<=1.2, Na<=0.5) [RHS<=0.6]` | #8996, #9227, #9241, #9244, #9293, #9462, #9602, #9610 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #9612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9629 `K <- (Al<=1, Ca<=1, ID<=8, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #9009, #9011, #9152, #9285, #9355 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #9010, #9162, #9286, #9357 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9110, #9508 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9018 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9016, #9303, #9304, #9441, #9634, #9635 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #9017 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.1, Si<=1) [RHS<=0.6]` | #9302, #9315, #9439 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9031 `K <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9341, #9346 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9032 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=1.2) [RHS<=0.6]` | #9543, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9043 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0) [RHS<=0.6]` | #9670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9050, #9075, #9159, #9359, #9625 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9361, #9626 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9052, #9362 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9053, #9542, #9581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9060 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9061, #9247 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066, #9067 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9068, #9640 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9666 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9074, #9333, #9650 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9089 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9263, #9700 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9376 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9097, #9215, #9469, #9516 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9106, #9140, #9320, #9322, #9528 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9593 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #9124, #9310, #9393, #9411, #9442 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9191 `K <- (Al<=0, Ca<=1, Mg<=1.2, Si<=0.1) [RHS<=0.6]` | #9139, #9192, #9300, #9526 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9178 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #9141, #9549 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9143, #9169, #9530, #9553 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9644 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9144, #9326, #9531 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9170 `K <- (Al<=0.8, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #9146, #9172 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9148, #9149, #9330, #9532, #9533, #9648 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9155 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9154, #9356, #9358 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9156, #9158, #9160, #9580, #9627, #9628 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9608 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #9157, #9561 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9176, #9179, #9554 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9196 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #9197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9637 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9309, #9440, #9592 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9211 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9382, #9468, #9515 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9232 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #9689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9693 `K <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9254, #9256, #9694 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9318, #9319, #9324 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9276 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=0.6]` | #9682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9678 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9284, #9681 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9306 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #9301, #9305, #9308 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9335 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9407 `K <- (Al<=0, Ca<=1, Mg<=1.2, Type<=3) [RHS<=0.6]` | #9494, #9589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9452 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #9408, #9587 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9423 `K <- (Al<=0.8, Ba<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #9428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9478 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #9601, #9607 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9569 `K <- (Al<=0.8, Mg<=0.2, Si<=0, Type<=5) [RHS<=0.6]` | #9618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9632 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9649 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9757, #9969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9973 `K <- (Al<=0, Ca<=1, ID<=12, Si<=0.3) [RHS<=0.5]` | #9714, #9823, #9836 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9815, #9838, #9842, #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9959 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9719, #9721, #9843, #9858, #9924, #9935, #9960 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9925, #9928, #9936, #9955 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9889 `K <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0) [RHS<=0.5]` | #9724, #9782, #9886, #9916 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9761 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #9726, #9732, #9735, #9736, #9737, #9739, #9740, #9743, #9747, #9749, #9750, #9759, #9760, #9762, #9764, #9765, #9766, #9767, #9771, #9773, #9781, #9787, #9788, #9797, #9798, #9799, #9802, #9804, #9805, #9806, #9810, #9812, #9813, #9814, #9816, #9817, #9819, #9862, #9870, #9871, #9880, #9881, #9890, #9891, #9892, #9893, #9906, #9907, #9908, #9910, #9911, #9914, #9945, #9946, #9947, #9948, #9949, #9950, #9951, #9970, #9971, #9972 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #9795 `K <- (Al<=0.1, Mg<=0, Si<=0) [RHS<=0.5]` | #9727, #9774, #9828, #9851, #9860, #9866, #9873, #9875, #9885, #9887, #9898, #9903, #9904, #9933, #9937, #9957, #9967, #9968 | condizione ridondante × 18 |
| RHS=K, soglia 0.5 | #9733 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9751, #9758, #9801, #9848, #9927, #9953, #9954 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9734 `K <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9744, #9807, #9899 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9800 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0) [RHS<=0.5]` | #9742, #9786, #9864 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9745 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #9905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9748 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9756, #9789, #9809, #9863, #9901 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9754, #9755, #9900, #9902, #9930 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9768 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #9808, #9811, #9832, #9849 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9769 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #9840, #9913, #9962 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9770 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #9803, #9820, #9944, #9963 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9772 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #9834, #9912 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9776 `K <- (Al<=0, Si<=0, Type<=2) [RHS<=0.5]` | #9796, #9846, #9872, #9874 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9777 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9780, #9879, #9920, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9818 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #9878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9977 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #9978, #9979, #9980, #9982, #9983, #9994, #9997, #9998, #9999, #10005, #10007, #10008, #10009, #10010, #10011, #10019, #10020, #10021, #10025, #10026, #10027, #10028, #10029, #10030, #10031, #10032, #10033, #10051, #10052, #10059, #10060, #10061, #10062, #10063, #10068, #10070, #10071, #10115, #10136, #10137, #10151, #10159, #10160, #10161, #10162, #10163, #10174, #10175, #10176, #10177, #10178 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.4 | #9981 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #9986, #10066, #10085, #10088, #10118 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10004, #10035, #10102, #10103, #10106, #10107, #10108 | condizione ridondante × 7 |
| RHS=K, soglia 0.4 | #10114 `K <- (Al<=0.1, Mg<=0, Si<=0, Type<=1) [RHS<=0.4]` | #9988, #9989, #10015, #10016, #10017, #10053, #10065, #10077, #10078, #10081, #10083, #10113, #10126, #10153, #10154, #10155, #10166 | condizione ridondante × 17 |
| RHS=K, soglia 0.4 | #10006 `K <- (Al<=0.5, Ba<=0, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.4]` | #9995, #9996, #10024, #10055, #10064 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #10036 `K <- (Al<=0, Si<=0, Type<=1) [RHS<=0.4]` | #10000, #10003, #10044, #10045, #10046, #10048, #10049, #10095, #10096, #10139 | condizione ridondante × 10 |
| RHS=K, soglia 0.4 | #10023 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #10094, #10100, #10164 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #10165 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #10034 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #10168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10079 `K <- (Al<=0.1, Mg<=0, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.4]` | #10122 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10116 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10297 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #10179, #10182, #10195, #10198, #10199, #10217, #10218, #10219, #10240, #10242, #10252, #10253, #10254, #10255, #10280, #10288, #10294, #10295, #10307, #10308, #10309, #10323 | condizione ridondante × 22 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10201, #10215, #10241 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10183 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #10311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10196 `K <- (Ba<=1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #10184, #10191, #10212, #10268, #10269, #10270, #10283, #10285, #10287, #10291, #10292, #10301, #10312, #10316, #10317 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10223 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10200 `K <- (Ca<=1, ID<=10, Mg<=0, Na<=0.1) [RHS<=0.3]` | #10189, #10190, #10209, #10226, #10299 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #10192 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10222, #10314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10193 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10211, #10251, #10298, #10310, #10318 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.3 | #10194 `K <- (Al<=0, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #10224, #10264 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10306 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10210, #10275, #10300, #10319 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10313 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.3]` | #10221 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10232 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #10225, #10267 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10326 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #10327, #10328, #10329, #10353, #10354, #10357, #10358, #10360, #10361, #10362, #10363, #10385, #10386, #10387, #10388, #10389, #10390, #10391, #10392, #10393, #10394, #10395, #10396, #10397, #10399, #10400, #10401, #10402, #10404, #10413, #10426, #10427, #10428, #10429, #10430, #10431, #10432, #10433, #10434, #10435, #10439, #10440, #10441, #10443, #10444, #10494, #10495, #10496, #10532, #10533, #10534, #10535, #10564, #10565, #10566, #10567, #10568 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.2 | #10493 `K <- (Al<=0.2, Mg<=0, Si<=0, Type<=0) [RHS<=0.2]` | #10332, #10351, #10373, #10375, #10415, #10452, #10453, #10454, #10484, #10502, #10505, #10514 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10333 `K <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #10449, #10451 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10334 `K <- (Al<=0, ID<=10, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #10352, #10458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10344, #10346, #10381, #10383, #10398, #10403, #10405, #10408, #10516 | condizione ridondante × 10 |
| RHS=K, soglia 0.2 | #10340 `K <- (Al<=0.8, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10384, #10518, #10525 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #10522 `K <- (Ba<=0, ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.2]` | #10364, #10368, #10370, #10420, #10422 | condizione ridondante × 5 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10537, #10550 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #10571 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #10572, #10594, #10595, #10596, #10597, #10625, #10626, #10627, #10628, #10629, #10683, #10684, #10685, #10686, #10687, #10688 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #10646 `K <- (Al<=0.2, ID<=9, Mg<=0, Si<=0) [RHS<=0.1]` | #10576, #10582, #10583, #10590, #10619, #10647, #10657 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #10691 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #10716, #10740, #10741, #10742, #10743 | condizione ridondante × 5 |
| RHS=Ca, soglia 11 | #10749 `Ca <- (RI<=1.2) [RHS<=11]` | #10748, #10750, #10751, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #10755 `Ca <- (Si<=1.2) [RHS<=10]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10764, #10768 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10771 `Ca <- (Al<=0.4) [RHS<=8]` | #10791, #10792 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10773 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10774, #10787 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10776, #10782 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10778 `Ca <- (K<=1.2, Na<=1.2) [RHS<=8]` | #10788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10785 `Ca <- (Al<=1.2, Ba<=0, Na<=1.2) [RHS<=8]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10796 `Ca <- (Al<=1.2, Mg<=1.2, Na<=1.2) [RHS<=7]` | #10795, #10800, #10824, #10830, #10843, #10844, #10852, #10863 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10798 `Ca <- (Mg<=1.2, Na<=0.6) [RHS<=7]` | #10828, #10829, #10864 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10801 `Ca <- (Ba<=1, K<=0.8, Si<=1.1) [RHS<=7]` | #10851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10803, #10806, #10842 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10813 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10816 `Ca <- (Al<=0.8, Na<=0.3, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10820, #10822 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10823, #10845 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10825 `Ca <- (K<=1.2, Na<=0) [RHS<=7]` | #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10837 `Ca <- (ID<=12, K<=0.4, Na<=0.8) [RHS<=7]` | #10840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10855, #10861 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11004 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #10867, #10956 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10975, #11006 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910, #10962 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10873 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #10959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10874 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #10875, #10931 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10883, #10884, #10916, #10934, #10935, #10938, #10941, #10943, #10950, #10964, #10981, #10986 | condizione ridondante × 12 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886, #10892 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10889 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #10887, #10888, #10936 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10890, #10973 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10891, #10952, #10953 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10899 `Ca <- (ID<=4, Na<=1.2) [RHS<=6]` | #10909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10900, #10923, #10940, #10984, #11000 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #10933 `Ca <- (Al<=1, Mg<=1.2, Si<=0.2) [RHS<=6]` | #10901, #10921, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10914 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #10903, #10960 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10915 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=6]` | #10963, #10976 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10920 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #10946 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10926, #10928 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10965 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10942 `Ca <- (Al<=0.2, Mg<=1.2, Type<=4) [RHS<=6]` | #10968, #10991 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10944 `Ca <- (Al<=1.2, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #10945, #10980 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10947 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.2) [RHS<=6]` | #10948, #10979 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10954 `Ca <- (Al<=0.7, Na<=1.2, Si<=1.2, Type<=1) [RHS<=6]` | #10955, #10966 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10969 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=1.1) [RHS<=6]` | #10998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10996 `Ca <- (Al<=0.3, K<=0.5, Si<=1.1, Type<=4) [RHS<=6]` | #10970, #10971, #10997 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11087 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #11011, #11155 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11012, #11259, #11260 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11013, #11141, #11158, #11283 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11014 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11016, #11086 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11117 `Ca <- (Na<=0, Si<=0.7) [RHS<=5]` | #11017, #11025, #11078, #11156, #11256 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11021, #11028, #11029, #11056, #11130, #11195, #11227, #11228, #11289 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11042, #11043 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11026 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #11040, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11239 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2) [RHS<=5]` | #11032, #11177 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11036, #11045, #11051, #11052, #11094, #11095, #11144, #11145, #11147, #11152, #11171, #11175, #11178, #11222, #11240, #11267, #11285, #11286, #11287 | condizione ridondante × 19; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11097, #11109, #11203, #11242 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154, #11207 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11046 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #11143, #11151, #11179, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11211 `Ca <- (Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=5]` | #11047, #11067, #11199 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11048, #11275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11050 `Ca <- (ID<=12, K<=0.3, Si<=1.2) [RHS<=5]` | #11137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11057 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #11191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11058, #11065, #11292 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11059 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #11068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11063 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.2) [RHS<=5]` | #11077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11232 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #11066, #11198 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11069, #11200, #11224 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11070, #11238 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11235 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #11071, #11072, #11075, #11233, #11236 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11073, #11074 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11274 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11099 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #11090 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11091, #11092 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11157 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11268, #11284 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11174 `Ca <- (ID<=12, K<=0.4, Na<=0.7, Si<=1.2) [RHS<=5]` | #11120 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11165, #11253 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11188, #11189 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11133 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #11184 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11219 `Ca <- (Mg<=1.2, Na<=0.9, Si<=1.2, Type<=2) [RHS<=5]` | #11146, #11150, #11202, #11220, #11223, #11263, #11266 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11167 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #11170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11218 `Ca <- (Al<=1, ID<=12, Mg<=1.2) [RHS<=5]` | #11168, #11270 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11204 `Ca <- (Al<=0, K<=0.2, Na<=1.2) [RHS<=5]` | #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11212 `Ca <- (Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=5]` | #11230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11225 `Ca <- (K<=1.2, Na<=0.1, Si<=0.7) [RHS<=5]` | #11213, #11291 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11246 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #11247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11276 `Ca <- (Al<=0.4, ID<=11, Na<=0.6, Si<=1.2) [RHS<=5]` | #11272, #11273 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11483 `Ca <- (K<=0.8, Mg<=1.2, Si<=1.2, Type<=3) [RHS<=4]` | #11293, #11308, #11310, #11324, #11352, #11373, #11380, #11383, #11386, #11413, #11434, #11435, #11446, #11447, #11474, #11481, #11482, #11484, #11492, #11510, #11512, #11544, #11594, #11595, #11597 | condizione ridondante × 15; sbilanciata × 10 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11389 `Ca <- (K<=0, Na<=0) [RHS<=4]` | #11296, #11300, #11307, #11321, #11350, #11363, #11409, #11472, #11506, #11519, #11570 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11407, #11523, #11602 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11410 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11520, #11605 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11338, #11381, #11451, #11469, #11485, #11528, #11552, #11596 | condizione ridondante × 9 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11382, #11450, #11555 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11411 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #11317, #11339, #11445, #11517, #11522, #11529, #11553, #11554 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11318 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.3, Type<=2) [RHS<=4]` | #11325, #11586 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11497 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11334 `Ca <- (Al<=1, Ba<=0, Mg<=0.7, Si<=1.2) [RHS<=4]` | #11323, #11332, #11385, #11414 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11326 `Ca <- (Al<=1, Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #11400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11556 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=4]` | #11327, #11448 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11593 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11329 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11335 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #11330, #11384, #11387 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11331 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #11333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11337 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #11379 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11342 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Si<=0.5) [RHS<=4]` | #11432 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11499 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.2, Type<=1) [RHS<=4]` | #11346, #11416 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11489 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #11347 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11353 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #11427 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11354 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #11359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11426, #11428 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11464 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Type<=0) [RHS<=4]` | #11364, #11365, #11376, #11575 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11477, #11551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11574 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #11371, #11405, #11490, #11518, #11538 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11408 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #11375, #11486 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11378 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11399 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=1.2, Type<=5) [RHS<=4]` | #11402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11588 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=4]` | #11401 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11412 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #11509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11502 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #11415, #11423 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11429 `Ca <- (Al<=0.4, K<=0.5, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11431 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11496 `Ca <- (Al<=1.2, Mg<=1.2, Na<=0.9, Type<=2) [RHS<=4]` | #11433, #11443, #11444, #11449, #11468, #11473, #11514, #11557 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11436 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=4]` | #11532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11558, #11560, #11567 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11604 `Ca <- (Na<=0, Si<=0.5, Type<=4) [RHS<=4]` | #11454, #11516 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11465 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #11535, #11536, #11578 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11475 `Ca <- (ID<=12, K<=0.3, Na<=1.1, Si<=1.2) [RHS<=4]` | #11476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11491 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #11599 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11493, #11550, #11565, #11566 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11531 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #11545, #11583 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11537 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11561 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11549 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11610 `Ca <- (Al<=0, ID<=12, Na<=0.3) [RHS<=3]` | #11611, #11612, #11621, #11628, #11641, #11673, #11683, #11799, #12013, #12098, #12160, #12302, #12314, #12374, #12457 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11613, #12246 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11614 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #11619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11681, #11905, #11967, #11982, #12199, #12352, #12359, #12382, #12433, #12487 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #11616 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=3]` | #11622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12305 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #11617 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11618 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11620 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11672 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #11623, #11639, #11729, #11926, #12030, #12040, #12207, #12212, #12307, #12362, #12366, #12377, #12477 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11625 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #11909, #11989, #12256 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11626 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12412 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #11629, #12010, #12161, #12411 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12238 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11632 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #12064, #12214, #12325 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11635, #11686, #11845, #11881, #12387, #12392, #12393 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11920, #12129, #12378, #12395, #12451, #12464 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #12228, #12469 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11649 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Na<=0.8, Si<=0.3) [RHS<=3]` | #11647, #11648 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12470 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #11650 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651, #12472 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11653 `Ca <- (ID<=12, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #11712, #12008, #12309, #12318 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #12002, #12007 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11655 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #11656, #12006, #12316, #12317 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11657 `Ca <- (ID<=12, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #11873, #12324 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11954 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #11658, #11805, #12070, #12323, #12424 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733, #12120 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11668 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #11664 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12128 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #11665, #11667, #11728, #11753 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11671, #11786, #11792, #11964, #12049, #12054, #12055, #12057, #12058, #12235, #12237 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #12479 `Ca <- (ID<=12, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #11670, #11793, #12304, #12480 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11674 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #11931, #11934 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11936 `Ca <- (Al<=0.1, K<=0.5, Mg<=1.2, Si<=0.9) [RHS<=3]` | #11675, #11676, #11937, #12074, #12488 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11796 `Ca <- (Al<=0, ID<=10, Na<=1.2, Type<=0) [RHS<=3]` | #11677, #11994, #12134, #12396, #12496, #12497 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #12078 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=3]` | #11679, #12016 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12080 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #11680, #11949 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11682, #12489 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12187, #12473 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11688, #11695, #11696, #12194, #12195, #12339 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11834 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11890 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=3]` | #11691, #11692, #11892 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11693 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=1, Type<=2) [RHS<=3]` | #11699, #11773 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12432 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12276 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11697, #12018, #12227 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12014 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11700 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11704, #11811, #11871, #11885, #11945 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11941 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=3]` | #11702, #11882 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12218 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #11705 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11706 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #11863, #12342 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11708 `Ca <- (Al<=0.6, ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11707, #11709, #12005 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11710, #11711, #11797, #12003, #12004, #12405 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11713 `Ca <- (Al<=0.5, ID<=12, K<=0.2, Na<=0.8, Si<=1.2) [RHS<=3]` | #11875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #11738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12173 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #11716, #12081 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11717 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11718 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #11743, #11744 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11720 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11722 `Ca <- (Al<=0.3, K<=0.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11725 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11726 `Ca <- (Al<=0.6, K<=0.2, Na<=0.8, Si<=0.9, Type<=0) [RHS<=3]` | #11742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11727, #11737, #12142 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11730 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.9, Type<=2) [RHS<=3]` | #11732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12137 `Ca <- (K<=0.3, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #12147 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11919 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #11745, #12450 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12389 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #11746, #12452 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12148 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11932 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11755 `Ca <- (Al<=0.4, K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #11756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #11942, #11944, #12145, #12381, #12383, #12386, #12400, #12463 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11948, #12039, #12385 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11763, #11772, #11777, #11847, #11852, #11854, #11855, #11879, #12033, #12267, #12268 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11876 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #11766, #11818, #11822, #11826, #11836, #11872, #11880, #11886, #11887, #12153 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11767 `Ca <- (Ba<=1, K<=1.2, Mg<=0, Na<=1.2, Si<=1.1) [RHS<=3]` | #12086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12279 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #11768, #11778, #11860, #11861 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12431 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #11769, #11770, #11853, #12091, #12095 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12273 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.7, Si<=0.9) [RHS<=3]` | #11771, #11813, #11835, #11848, #11856, #11865, #12272, #12284, #12290 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11774 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=3]` | #11832, #12345, #12349 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12023 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #11775, #12100 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #11839, #12106 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12127 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12229 `Ca <- (ID<=1, Mg<=1.2, Si<=1.1) [RHS<=3]` | #11780, #12052, #12063, #12478 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #11784, #12056, #12109, #12236, #12300 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #11787, #12111 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790, #12404, #12481 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12031 `Ca <- (Na<=0, Si<=0.3, Type<=2) [RHS<=3]` | #11795, #11929, #12361 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11800 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #12415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11801 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #12416, #12417 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11802 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #11803, #12418, #12421, #12423 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11804, #12065 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11807 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #12042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11819 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11844 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11810 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1) [RHS<=3]` | #11812, #11823, #11841, #11849, #11850 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11815 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.8, Si<=1.2) [RHS<=3]` | #11814, #11821, #12242 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12245 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.2, Na<=1.2, Type<=3) [RHS<=3]` | #11816, #12247, #12262, #12373 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12271 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | #11817, #11866, #11878, #12225, #12243, #12251, #12295, #12485 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12094 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=3]` | #11820, #11824, #12192, #12493 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #11842, #12283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11827 `Ca <- (Al<=0.7, K<=1, Mg<=1.2, Na<=1, Si<=0.8) [RHS<=3]` | #11851, #12154, #12156 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11877 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #11828, #12200, #12341, #12492, #12495 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11829, #11862, #11864, #12285 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830, #11867, #11869 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12484 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #11831, #11843, #12344, #12494 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #11858, #11870, #12346 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11837 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=3]` | #12105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12084 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=1.2, Si<=1) [RHS<=3]` | #11838, #12088 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11840 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #12107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12394 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.2, Type<=3) [RHS<=3]` | #11846, #12294 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11859, #12045, #12343, #12348 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11874 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #12216, #12280, #12491 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11884 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #12219, #12223, #12252, #12490 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12379 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #11888, #12189, #12239, #12240, #12351, #12353, #12380, #12482 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12249 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11893, #11912 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11894 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=3]` | #12193, #12331, #12332, #12335 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12254 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #11895, #11896, #11911, #11915, #12258 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11897 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=1.2, Type<=3) [RHS<=3]` | #12336 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11899 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #11898, #12334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #11993, #12089, #12090, #12438 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12355 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #11901, #12093, #12197, #12384, #12439 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11902 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Na<=1.2, Type<=4) [RHS<=3]` | #11906, #12440 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | #11903, #12155, #12198 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11904 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=3]` | #12445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11907 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1, Type<=3) [RHS<=3]` | #12446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11908, #12253 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12257 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #11910, #12259, #12261 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11913 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #12435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12217 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #11914, #11984, #12022, #12096, #12102, #12222, #12248 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11917 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11921 `Ca <- (Al<=0.5, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11928, #12140 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12455 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #11922, #12075 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #11924, #12356, #12453 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11935 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #12077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11947 `Ca <- (Al<=0.9, K<=1.2, Mg<=0.2, Si<=0.1) [RHS<=3]` | #11946, #12269 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #12062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11957 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #12171 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11966, #11980, #12241, #12434 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #12260, #12447 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #12437 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11973 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Na<=1) [RHS<=3]` | #12441, #12442 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11978, #11992, #12436 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11977 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.6, Na<=0.9) [RHS<=3]` | #12364, #12365, #12466 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11979 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #12221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11985 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.2, Na<=0.6) [RHS<=3]` | #12226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12206 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=3]` | #11988, #12354, #12458 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12012 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #12322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12104 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12017 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #12099 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #12087 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #12026, #12360, #12399, #12459 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #12101, #12460, #12461 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12430 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #12043, #12196 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12044 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Si<=0.7, Type<=2) [RHS<=3]` | #12151 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12061 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #12060, #12164, #12166 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12419 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12082 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #12190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12277 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #12083, #12085, #12215, #12292 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12281 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #12097, #12103 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12112 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12114, #12167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12115 `Ca <- (Al<=1.2, Ba<=0, ID<=12, Mg<=1.2, Na<=1) [RHS<=3]` | #12168 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12116 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #12118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #12170 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12163, #12308, #12320 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12159 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #12311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12321 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #12165, #12313 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12180 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12388 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #12203 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12428 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #12204 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #12410 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12244 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=3]` | #12372, #12486 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12255 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=3]` | #12263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12264 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.7, Type<=4) [RHS<=3]` | #12448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12327 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=1.1, Si<=1, Type<=3) [RHS<=3]` | #12328, #12329, #12330, #12333 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12337 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=3) [RHS<=3]` | #12338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #12501, #12502, #12509, #12512, #12513, #12534, #12579, #12580, #12595, #12597, #12602, #12627, #12643, #12695, #12726, #12746, #12766, #12782, #12796, #12817, #12847, #12898, #12930, #13213, #13262, #13277, #13351, #13388, #13423, #13531, #13539, #13562, #13565, #13566, #13567, #13573, #13590, #13602, #13606, #13607, #13608, #13610, #13623, #13654, #13718, #13723, #13880, #13928, #13929, #13958, #13965, #13989, #14046 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #13362 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13961 `Ca <- (Al<=0.8, ID<=4, K<=0.2, Si<=0.2) [RHS<=2]` | #12505, #12820, #13102, #13639, #13876 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12506, #12510, #12642, #14017 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12630, #13649, #13869 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13972 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #12508, #12840, #12846, #13971, #13973 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13970 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #12511, #12654 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12514 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12793 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #12515, #13279, #13681 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12516 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12517, #12527 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12818, #12831, #13285, #13296, #13888, #13983, #14065 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12519 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=1.2, Si<=1.2) [RHS<=2]` | #12590, #12591, #12592, #12593, #12824 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #12805, #13559, #13809 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #12811, #13560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12809 `Ca <- (Al<=0.5, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=2]` | #12523 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #13303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12835, #12838, #13304, #13982 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12526 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=2]` | #12649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12528 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #13314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12529 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #13389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12530 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #13201, #13460, #13925, #14003 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12532 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #13635 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12533 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=2]` | #13317, #13898 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12536 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13211, #14004 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #12538, #12567, #12584, #12599, #12601, #12625, #12641, #12684, #12710, #12745, #12762, #12769, #12852, #12904, #13004, #13225, #13265, #13306, #13320, #13359, #13379, #13418, #13421, #13424, #13511, #13520, #13524, #13585, #13597, #13622, #13650, #13660, #13719, #13737, #13834, #13903, #13904, #13930, #13962, #14043, #14056 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #13946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12542, #12842, #12843, #13910 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12547 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #13981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12555 `Ca <- (ID<=12, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #12553, #12560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13437 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #12554, #13436, #13448, #13687, #13707, #13744 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12814 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=2]` | #12556, #13625, #13815 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13699 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12557, #13807 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13694 `Ca <- (Al<=1.2, ID<=12, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12558, #13750 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12564 `Ca <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #12559, #13704, #13753 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12561 `Ca <- (ID<=10, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12604 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #12562, #12606, #13433, #13713, #13743, #13754, #13909 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12563 `Ca <- (ID<=12, K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12570, #12571, #12760, #12829, #12863, #13589 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12572, #12611, #12780, #12830 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12574 `Ca <- (Ba<=1, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #13236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13254 `Ca <- (Fe<=0, ID<=9, K<=1.2, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14054 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #13561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12825 `Ca <- (Al<=1.2, ID<=12, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #12585, #12587, #12827, #12828, #13889 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13288 `Ca <- (ID<=9, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12586, #12826, #13280, #13281, #13290 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12823 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12588, #13890, #13891 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12594 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #12596, #12614, #12621, #12777, #13234, #13247, #13250, #13764, #14090 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776, #14053 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12600 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Type<=2) [RHS<=2]` | #12783, #12785, #13572 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12608 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #12819, #12822, #13642, #13976 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12610 `Ca <- (ID<=10, K<=1.2, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #12844 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12612 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12867, #13591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13229 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #12613, #12615, #12775, #12868, #12929, #12931, #12963, #12968, #12969, #13005, #13079, #13143, #13180, #13230, #13231, #13242, #13571, #13578, #13580, #13584, #13596, #13667, #13668, #13670, #13672, #13797, #13936, #13940, #14041, #14066, #14089 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #13145, #13679, #14070 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13933 `Ca <- (Al<=0, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #12617, #12622, #12917, #12957, #13666 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13604 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=0.2) [RHS<=2]` | #12628, #13872 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13605 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.1) [RHS<=2]` | #12629, #12638, #12646, #12833, #12841, #13108, #13110, #13686, #13690 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12632, #12633, #13339, #13342, #13875 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12634, #12636, #12645, #14020 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13103 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #12637, #12648, #13107, #13260 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13885 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640, #13964, #13966 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12644 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #13657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13870 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #12650 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13105, #13283 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13615 `Ca <- (Al<=0.4, ID<=8, K<=0, Na<=1.2) [RHS<=2]` | #12652, #13109 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13051 `Ca <- (Al<=0.6, Ba<=1, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13034 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12657, #12658 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12677 `Ca <- (Ba<=1, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12659, #12660, #13047, #13823, #13824, #13825, #13826, #13827, #13828, #13829, #13830 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13062 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #12661, #12662, #12663, #12665 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13043 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12666, #12674, #13819 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13049 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #12667 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13848 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12668, #12671, #13141 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12918 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.2, Na<=1.1, Si<=0.2) [RHS<=2]` | #12669, #12869, #12893, #12894, #13022, #13139, #13140, #13837 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12670, #12881, #12883, #13136, #13147, #13845 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13046 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=1.2) [RHS<=2]` | #12672 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12954 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12676, #13077 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12678 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13849, #13855, #13862, #13867 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12680 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #12712, #12887 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13987 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12693, #12971, #12972, #13196, #13932, #14082 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13378 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #12682, #13205, #13207, #13630, #13831, #13916 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12716, #12717, #12730, #13019, #13020, #13513, #13833 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12700 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #12685, #12989 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12687 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.7, Type<=5) [RHS<=2]` | #12722, #13393 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12688 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #13481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #12689, #13221 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12690, #13219, #13392 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12706 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.2, Si<=1.2, Type<=3) [RHS<=2]` | #12691, #12754, #13394, #13858 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13931, #13985 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13487, #13507 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12699 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=1, Type<=0) [RHS<=2]` | #13210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12703 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #12708, #12725, #12755, #13402 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12757 `Ca <- (Ba<=0, K<=1, Mg<=0.6, Na<=0.3, Si<=1.1) [RHS<=2]` | #12705, #12734, #12735, #12736, #12753, #13491, #13493 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #12977 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.2, Si<=1.2, Type<=0) [RHS<=2]` | #12707, #12978 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12709 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #13209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12711 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=1.1) [RHS<=2]` | #12942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13054, #13913 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12728 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #12714, #12747, #13037, #13052, #13053 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12715 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.2) [RHS<=2]` | #12738, #13017, #13018, #13059, #13398, #13924 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #12718, #12874, #13847 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12719 `Ca <- (Ba<=1, K<=1.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #12933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12720, #12885, #13164, #13478, #13852 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14039 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #14047 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12926 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12723, #12877, #12921, #13169, #13395, #13475 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13325 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12727, #13006, #13212, #13222, #13397, #13637, #13785, #13792, #13907 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #13377, #13484 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12731, #12743, #12749, #13050, #13055, #13056, #13500, #13501, #13503, #13508, #13856, #13857 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12732, #13031, #13490, #13817, #13853 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #13499, #13502 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12751 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12752 `Ca <- (Ba<=1, K<=1, Mg<=0.7, Na<=0.1, Si<=1.1) [RHS<=2]` | #12994, #13391 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12758, #12767, #12855, #12952, #13206, #13261, #13401, #13624 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12864 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #12761, #14071, #14077 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13569 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #12772, #13570 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13574 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #12779, #12781, #12784 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #12789, #13086, #13094, #13587, #13770, #13781, #14079, #14080 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14001 `Ca <- (Al<=1.1, Ba<=1, K<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #12788, #13912, #13990 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #12791, #13577, #13603 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12792 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=1) [RHS<=2]` | #13432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #12821, #12848, #12849, #12850, #13282, #13294, #13367, #13429, #13430, #13535, #13641, #13683, #13726, #13738, #13955, #13974, #13979, #13980, #14092, #14093, #14094 | condizione ridondante × 21; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #13301, #13536, #13684, #13739 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12803, #13696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #13700, #13808 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13701, #13703, #13706, #13812 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12804 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13263, #13264 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #13708, #13810 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #12808, #13710, #13715, #13716, #13811, #13814 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12832, #14095 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13942 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12834, #14062, #14063 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12836 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13963 `Ca <- (Al<=0.8, ID<=12, K<=0.1, Si<=0.1) [RHS<=2]` | #12837, #13868, #14064 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12839, #13287 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12845, #13695, #13697 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12851 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #13361, #13960 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #12853, #12854, #14059 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12856, #13479 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12857 `Ca <- (Al<=0.7, K<=1.2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=2]` | #13452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #12947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12870 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.9, Si<=0.3) [RHS<=2]` | #12872, #12915, #12916, #12925, #13023, #13042, #13129, #13131, #13186, #13835, #13838 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12873 `Ca <- (Al<=1.1, K<=1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13142, #13144, #14074 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474, #13497 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12889 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #12878, #13135, #13476 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12882 `Ca <- (Al<=1.1, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #12937, #13480, #13482 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13457 `Ca <- (Al<=1.2, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #12888, #13515 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12892 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=2]` | #13148 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12896, #13016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14067 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=2]` | #12897, #13012, #13146 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12899 `Ca <- (Al<=1.2, K<=1, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13134, #13843 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12902 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #12900, #12903, #13121, #13123, #13157 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12901 `Ca <- (Al<=0.3, K<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=2]` | #13030 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12905 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #12907, #12908, #13189 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12906 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.3, Si<=1.2) [RHS<=2]` | #13863 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12909 `Ca <- (Al<=0.9, K<=0.4, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=2]` | #12938, #13013, #13120, #13124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12910 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #13125, #13126, #13128 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13822 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12912 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12913, #13127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13137, #13166, #13846 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #13167 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045, #13168 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12923 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=2]` | #12940, #12943, #13057, #13170, #13176, #13187 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14072 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #12924, #13182, #13183, #13184, #13185, #13663 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12935 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.2) [RHS<=2]` | #13133, #13159, #13818 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12936, #14091 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12941 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #13014, #13015, #13188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #13786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14031 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.2) [RHS<=2]` | #12946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13082 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.2, Si<=0.6, Type<=0) [RHS<=2]` | #12955, #13081, #13119 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13934 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=2]` | #12958, #12966, #13029, #13248 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13330 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #12961 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13425, #13426, #13937, #13939, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13088 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #12975, #13154, #13161, #13162, #13177 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12979 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12983 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12988 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12987 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13091 `Ca <- (K<=0.4, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12990, #13097 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12991 `Ca <- (Al<=0.5, Mg<=0.6, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #13152 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12992 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=1.2, Type<=4) [RHS<=2]` | #12993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12999 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=2]` | #13000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13798 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13007 `Ca <- (Al<=0.5, Ba<=1, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=2]` | #13009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13010 `Ca <- (Al<=1.2, Ba<=1, K<=0, Mg<=1.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #13011, #13592, #13599 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13024 `Ca <- (Al<=0.2, Ba<=1, K<=1.2, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #13048, #13840, #13866 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13027 `Ca <- (Al<=1.1, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #13844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #13028, #13058, #13404, #13462, #13820, #13839, #13861 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13033 `Ca <- (Al<=0.8, Ba<=1, K<=0.5, Mg<=0.9, Na<=1.2, Si<=0.4) [RHS<=2]` | #13040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13492 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=0.3, Si<=1) [RHS<=2]` | #13035, #13036 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14009 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #13044 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13226 `Ca <- (Al<=0.4, Na<=0, Si<=0.3, Type<=1) [RHS<=2]` | #13064, #13310, #13582 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13065 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #13071, #13255, #13256, #13406, #14051 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13069, #13533 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13076 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #13073, #13075, #13085, #13098, #13114, #13116, #13117, #13118, #13160, #13191, #13192, #13390, #13400 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13074 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #13115 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13084 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #13087, #13779 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13092 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #13089, #13163 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13093 `Ca <- (K<=0.3, Mg<=1.2, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #13158 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13733 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #13099, #13190, #13778 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13882 `Ca <- (ID<=12, K<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #13100 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13101 `Ca <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13340, #13348 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13353 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #13106, #13347 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13122 `Ca <- (Al<=1.2, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #13173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13841 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13132, #13865 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13179 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=1.2, Si<=0.9, Type<=0) [RHS<=2]` | #13151, #13153, #13178 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13769 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13155 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13174 `Ca <- (Al<=1.1, K<=1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #13171, #13172, #13175 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13204 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.6, Type<=2) [RHS<=2]` | #13197, #13454 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #13842, #13927, #14002 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13202 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13203 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #13464, #13465, #13466 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13208, #13920, #13996 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #13214, #13783 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13216 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #13471, #14011 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14012 `Ca <- (Al<=0.2, Ba<=1, K<=1.2, Mg<=0.1, Na<=0.9) [RHS<=2]` | #13217, #13459, #13461 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13218 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13220, #13921 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #13243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #13246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13251 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #13311, #13583 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #14013 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13999 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13705 `Ca <- (Al<=0.7, ID<=9, K<=0.5, Mg<=0.8, Na<=1) [RHS<=2]` | #13278, #13693, #13698, #13711 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13534 `Ca <- (Al<=0.8, Ba<=1, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #13284, #13295, #13740 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13289 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=2]` | #13714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #13298, #13300 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13557 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.6, Na<=0.3) [RHS<=2]` | #13299, #13749 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302, #13984 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #14078 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13316 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13901, #14032 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13319, #13760, #13761, #14008 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13321, #13993 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13757, #13758, #13762 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13759, #13766 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13326 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #13900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #13629, #13767, #14006 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13950 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.1) [RHS<=2]` | #13341, #13343 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13721 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #13345 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13355, #13874, #13959 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13363 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13887, #14057 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #14060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13370, #13620, #13638, #13796, #13957, #14038 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #14027 `Ca <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13372, #13794 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #13463, #13473, #13512, #13521 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #13518 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13514 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13399, #13403 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13652 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #13410, #13653, #13656 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13420 `Ca <- (Al<=0, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13894 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13428 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13435 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #13443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #13446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13712 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13445 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #13689, #13745 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13892 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #13451 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13468 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.3) [RHS<=2]` | #13678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469, #13498, #14028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13483 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13470, #13477, #13516 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #14026 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #13472 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13495 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=2]` | #13488, #13504 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #13851 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #13496, #13665 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13528 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Si<=1) [RHS<=2]` | #13517, #14040 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13519 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13832 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13537 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13540 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13543, #13742 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13544 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1.2, Na<=1) [RHS<=2]` | #13555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13547 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #13553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13549 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=2]` | #13550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13551 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13552 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=1) [RHS<=2]` | #13556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13662 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #13588 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13593 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #13598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13795 `Ca <- (K<=1, Mg<=1.2, Na<=0.5, Si<=0) [RHS<=2]` | #13594, #14035 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13680 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #13600, #13601 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13611 `Ca <- (Al<=0.1, ID<=3, K<=0.2, Na<=1) [RHS<=2]` | #13977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13612 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #14018 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13873 `Ca <- (ID<=2, K<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13614, #13975 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13883 `Ca <- (ID<=3, K<=0.1, Na<=1.2, Si<=1) [RHS<=2]` | #13616, #13644 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13918, #13995 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13917, #13919, #13922 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13633 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=2]` | #13765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13634 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #13636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13643 `Ca <- (ID<=2, K<=0, Si<=1.1, Type<=0) [RHS<=2]` | #13659, #13978 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13675 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #13676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13682 `Ca <- (Al<=1.2, ID<=12, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13691, #13692, #13741, #13747 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13685 `Ca <- (Al<=0.7, ID<=12, K<=1.1, Mg<=0.3, Na<=1) [RHS<=2]` | #13709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13729 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13734, #13775, #13789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13780 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #13790 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13776, #13788, #13906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13755, #13774 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13763 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13772 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #13777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13773 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13859 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=0.2, Si<=1.2, Type<=3) [RHS<=2]` | #13860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13911 `Ca <- (Al<=1.2, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=2]` | #13914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14000 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #13915 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14007 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #13923 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13991 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=2]` | #14015, #14016, #14019, #14021, #14022, #14023, #14024 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14096 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #14097, #14098, #14106, #14107, #14123, #14126, #14131, #14148, #14154, #14156, #14158, #14160, #14161, #14162, #14163, #14178, #14180, #14181, #14206, #14207, #14209, #14215, #14219, #14220, #14221, #14236, #14237, #14246, #14251, #14264, #14265, #14266, #14268, #14270, #14274, #14306, #14307, #14320, #14321, #14331, #14332, #14338, #14357, #14364, #14372, #14373, #14376, #14387, #14390, #14395, #14396, #14400, #14401, #14402, #14426, #14440, #14456, #14458, #14461, #14462, #14463, #14464, #14465, #14466, #14467, #14468, #14471, #14474, #14481, #14491, #14494, #14512, #14524, #14526, #14528, #14529, #14536, #14557, #14569, #14577, #14584, #14594, #14603, #14604, #14605, #14650, #14653, #14667, #14668, #14676, #14711, #14712, #14727, #14732, #14734, #14742, #14744, #14784, #14819, #14820, #14821, #14822, #14849, #14909, #14916, #14923, #14926, #14934, #14943, #14957, #14963, #14978, #15029, #15084, #15138, #15144, #15164, #15198, #15209, #15237, #15247, #15260, #15268, #15272, #15280, #15283, #15287, #15290, #15296, #15302, #15323, #15337, #15352, #15394, #15407, #15412, #15423, #15425, #15427, #15429, #15430, #15446, #15449, #15453, #15459, #15476, #15482, #15491, #15492, #15493, #15494, #15495, #15497, #15498, #15499, #15517, #15522, #15544, #15546, #15553, #15574, #15575, #15580, #15594, #15596, #15597, #15598, #15613, #15616, #15652, #15662, #15671, #15675, #15681, #15687, #15694, #15696, #15702, #15704, #15707, #15717, #15731, #15738, #15743, #15765, #15776, #15784, #15792, #15797, #15801, #15802, #15807, #15808, #15812, #15813, #15835, #15851 | condizione ridondante × 187; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 1 | #15766 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #14099, #14375 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14100, #14378, #14671, #14705, #14709, #15550, #15602, #15615 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15293 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14102, #14710, #15774 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14103, #14104, #14366, #14556, #14652, #14655, #14708, #15603, #15713 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15298 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #14105, #14365, #14399, #15771 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14108 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #14117, #14142, #14308, #14645, #15246 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14144, #14151, #14309, #14628, #14635, #15542 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14310, #14312, #14314, #14503 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14111 `Ca <- (Al<=0.2, ID<=3, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #14113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14112, #14125, #15301 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15780 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #14114, #14500, #14680, #15239 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14115 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14614 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14316, #14317, #14501 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14136 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14118, #14139, #14313, #14521, #14579, #14585, #14586, #14592, #14616, #15273, #15678 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14205, #14644 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #15191, #15250, #15279 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14121 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14145, #14260 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14315 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14128 `Ca <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #14624, #15185, #15186 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14663 `Ca <- (Al<=0.4, ID<=11, K<=1.2, Mg<=1, Si<=0.1) [RHS<=1]` | #14129, #14568, #14665 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14532 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #14130, #14134, #14141, #14497, #14572, #14587, #14636, #14643, #15232, #15234, #15236, #15554, #15563, #15600 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #14132 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=1]` | #14578, #14595, #14623, #15559, #15682, #15805 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14531 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14133, #15187, #15254, #15343, #15434 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15775 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #14135, #15240 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15241 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14137, #14138, #15248 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14140 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #15226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14143 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #15190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15300 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14146, #14596, #15249, #15310 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14147 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #15223, #15269, #15271 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14149 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14150, #14593, #15204 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14152 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14263, #14288, #14346, #14356, #14415, #14436, #14449, #14457, #14504, #14520, #14879, #15015, #15092, #15464, #15800 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15377 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15371, #15620, #15814 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #15751 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14189 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=1]` | #14165, #14230, #14239 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14166 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14231, #14254, #14259 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14168, #14243, #14247 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14171 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #14169, #14170, #14174, #14175, #14177, #15507, #15508 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14172 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #14173, #14217 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #15757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14183, #14190, #14271, #15253, #15270, #15428, #15754, #15755 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14241, #14244, #14257, #15265 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14240, #14242, #14249 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #15756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14203 `Ca <- (ID<=12, K<=0, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=1]` | #14191, #14281 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14328 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #14192, #14591, #14692, #15697 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15183 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14193, #14298, #14576 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14194 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #15347 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #14196, #14197, #15176 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14198 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #14302, #15173 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14199, #14297, #15188, #15189 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15345 `Ca <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #14534, #15601 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15564 `Ca <- (Al<=0.5, ID<=3, K<=1.2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14201, #15565 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14549 `Ca <- (ID<=5, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14202, #14554, #14555, #14686, #14695, #15172, #15227, #15545 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15595 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #14204, #15168, #15171, #15322, #15504, #15768 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14210 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14208, #14211, #14216 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14213, #14214 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14218 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15256 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14222 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15257 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=1]` | #14223, #14238, #14517 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15255 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #14224, #14498 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15258 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14232, #14234, #14235, #14258 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15672 `Ca <- (ID<=2, K<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14228, #14495, #15259 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15433 `Ca <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14229, #15436, #15501, #15577 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14250 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14252 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14515, #15736 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14262 `Ca <- (Al<=0.3, Ba<=1, K<=0, Na<=0.7, Si<=0.3, Type<=1) [RHS<=1]` | #14887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14267 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #14269, #15274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14527, #15338, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #15350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14276 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #14388, #14389 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14280 `Ca <- (ID<=6, K<=0.7, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14277, #14279, #14295, #14299, #15325 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15200 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #14278, #14588 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14283 `Ca <- (ID<=12, K<=0.5, Mg<=1, Na<=1.1, Si<=0.4, Type<=0) [RHS<=1]` | #14282, #14284, #14285 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15177 `Ca <- (ID<=9, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #14286 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14627 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14287, #14292, #14300, #15693 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15197 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14289, #14301 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14290 `Ca <- (ID<=12, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #14625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14291 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14293, #14304 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14294 `Ca <- (ID<=7, K<=1.1, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #14601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14296 `Ca <- (ID<=12, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #15716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14681 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14311, #14646, #14674 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14666 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #14319 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14327 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1]` | #14367, #14370, #14371, #14384, #14386, #14394, #14488, #14688, #15231, #15503, #15661, #15763, #15786, #15803 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14329 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #14703, #15349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14330 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #14697, #15221, #15351 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15695 `Ca <- (Al<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1]` | #14334, #14358, #14766, #14852, #14857, #14985, #15135, #15148, #15475 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15160 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #14336, #14341, #14359, #14746, #14748, #14765, #14767, #14773, #14797, #14808, #14827, #14833, #14838, #14846, #14863, #14872, #14875, #14883, #15161, #15466, #15533, #15589, #15591, #15592, #15709, #15830, #15831, #15847, #15859, #15876, #15893, #15901 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #14337 `Ca <- (Al<=1, Ba<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=1]` | #14886, #14892 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14412, #14743, #14893, #15465 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #15462 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14343, #14344, #14363, #15379 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14345 `Ca <- (Al<=0, Ba<=1, K<=0.6, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14361, #14775, #14776, #14786, #15033 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15581 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=1]` | #14349, #15794, #15906 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14799 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #14351, #14805 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14794 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14352, #14443 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14763 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14758, #15038 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14907, #15040 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14772 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #14360, #15117, #15895 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14368 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #14385, #15216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14369, #15180 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15785 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #14374, #14377, #14407 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15778 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #14379, #14380, #14392, #14550, #14558, #15230 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15315 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #14391 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15312 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #14393 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14397, #15299, #15781 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15758 `Ca <- (Al<=0.1, ID<=3, K<=1.2, Si<=0.9) [RHS<=1]` | #14398 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15314 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #14403 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15769 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #14406, #14538, #14551, #14670, #15773 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15348 `Ca <- (ID<=1, K<=1.2, Mg<=0.4, Na<=0.8) [RHS<=1]` | #14408, #14409, #14411, #14537, #14539, #14669, #14706, #14722, #14723, #14724, #15222, #15334, #15505, #15562, #15576, #15663, #15772, #15782, #15787, #15910, #15911, #15912, #15913 | condizione ridondante × 17; sbilanciata × 6 |
| RHS=Ca, soglia 1 | #15788 `Ca <- (Al<=0.7, ID<=1, K<=1.2, Si<=0.4) [RHS<=1]` | #14410 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14939 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14414, #14975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14924 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14958, #14972 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14925 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14417, #14441, #14970 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14418, #14912, #14942 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14932 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #14419, #15479 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14422, #14427, #14977 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14423 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #14433, #14435 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14949 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #14424, #14425, #14945, #14968 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14429, #14956 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14911 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.4) [RHS<=1]` | #14430 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #15622 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14989 `Ca <- (Al<=0.1, Ba<=1, K<=1.2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14438, #14439 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14847, #14848, #14991, #15114 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14445, #14446, #14982, #15066 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14990 `Ca <- (Al<=0.1, Ba<=1, K<=0.9, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14988 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15828 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #14448, #14877, #15089, #15097, #15193, #15844 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14856, #14878 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15633, #15648, #15649 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #15024 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14459 `Ca <- (Ba<=1, K<=0, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=1]` | #15320 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14522 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #14460, #14470, #14473, #14480, #14489, #14493, #14496, #14518, #14880, #14891, #14901, #14974, #14993, #15083, #15090, #15140, #15147, #15282, #15422, #15650 | condizione ridondante × 20 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14490, #14738, #14739 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14476, #14483, #14735, #14737, #14745, #14828 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14482, #14769 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14478 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #14740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14479 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #14553, #15548, #15549 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14487, #14649, #14733, #14917 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14507 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14499, #14511, #14516, #15748 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14535 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #14502, #14525, #15242, #15599 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15670 `Ca <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.9) [RHS<=1]` | #14505, #14506 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14508 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15749 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14509 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15750 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #14510, #14513, #14519, #15509, #15510, #15511, #15512, #15752 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15309, #15438, #15669, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14540 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #14698, #14699, #14725, #14726, #15915 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14542 `Ca <- (ID<=12, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #14545, #14677 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14716, #14717, #14719, #14720, #15907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14546 `Ca <- (ID<=5, K<=1.2, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #14547, #15213 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14548 `Ca <- (ID<=7, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15210 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14552, #14607 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14559 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.9) [RHS<=1]` | #15674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15543 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14561, #14563, #14580 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14562 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14564, #14565, #14566, #14567, #14613, #14702 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14570 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15328 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15218 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14571, #14574, #14617, #15721 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14573 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #14582, #14615 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15192 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14583, #14598, #14622, #14640 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14589, #14597, #15205 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14590, #15194 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14599 `Ca <- (Al<=0.6, ID<=6, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.8) [RHS<=1]` | #14602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15225 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14600, #15211 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15561 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #14606, #14637, #15558, #15560 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14689 `Ca <- (Al<=0.5, ID<=10, K<=1.2, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14608 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14684 `Ca <- (Al<=0.7, ID<=4, K<=1.2, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15206 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #14612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14618, #15219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14620 `Ca <- (Al<=1.2, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #15719, #15720 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14621, #15217 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14630, #14632, #15327 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14648 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14631, #15329 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14633 `Ca <- (Al<=0.3, ID<=6, K<=1.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15556 `Ca <- (Al<=0.5, ID<=4, K<=0.5, Mg<=0, Na<=1) [RHS<=1]` | #14638, #14704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14639 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.9, Na<=0.2, Si<=1.2) [RHS<=1]` | #14641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15762 `Ca <- (Al<=0.3, ID<=12, K<=0, Si<=0.2) [RHS<=1]` | #14642, #14656 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14654 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #14647, #14672, #15229, #15552 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14657 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=1.2, Si<=0.9) [RHS<=1]` | #14661, #14713, #14715, #15605, #15610 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14659 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Mg<=0.9, Si<=1.1) [RHS<=1]` | #14660, #14662, #14675, #14714, #14721 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14679 `Ca <- (Al<=1.2, ID<=12, K<=0.4, Mg<=0, Si<=0.1) [RHS<=1]` | #14687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15608 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14685 `Ca <- (Al<=0.8, ID<=4, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14691 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #15609 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14718 `Ca <- (Al<=1, ID<=12, K<=0.5, Mg<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #15908, #15914 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14793 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #14728, #14818 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14840 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14729, #15116 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788, #15865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14741 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14781, #14867, #14884, #15031, #15065 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14868 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #14751, #14851, #14866, #14885 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14771, #14790, #14832, #15075, #15118, #15119, #15896 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15861 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.2, Si<=0.2, Type<=2) [RHS<=1]` | #14753, #15032, #15123, #15125 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14783 `Ca <- (Al<=0.2, K<=0.5, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14779, #14780, #14817, #14913, #14920, #15063, #15064, #15067 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14756 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14755, #14811, #15039 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14844 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #14757, #15894 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15891 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #14761, #14815, #15900, #15905 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14834 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=1, Si<=0.1) [RHS<=1]` | #14764, #14798 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #14770, #15656, #15657 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15821 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14774, #14777, #14791, #14839, #14979, #14980, #15060, #15061, #15062, #15487, #15488, #15653, #15866 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15643 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #15404 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14903 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14806 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14801, #14823, #15405, #15411 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14803 `Ca <- (Al<=0.7, K<=0.4, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #14812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15642 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14807 `Ca <- (Al<=0.7, K<=1.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14813 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14809, #15408 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15149 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14814 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14816 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15151 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #14829, #14831, #15860, #15862 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14843, #15418, #15421, #15655 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15867 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #14873, #15124 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15463 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=1]` | #14888, #14890 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15170 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #14889, #14894, #15016, #15096, #15457 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14895 `Ca <- (Al<=0, Ba<=1, K<=1, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15136 `Ca <- (Al<=0.1, Na<=0, Si<=0.6, Type<=1) [RHS<=1]` | #14897, #14918, #14935, #15018, #15021, #15098, #15275, #15276, #15513, #15572 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14898 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #14921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #14902, #15484 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14905 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14908 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14910 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=1]` | #14967, #15481, #15486 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14928 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15145 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #14933, #14955, #14971, #14992, #15085, #15291, #15700 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14936 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=1]` | #14944, #14951, #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15397 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #14937, #15639 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14950 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14952 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #14964, #15030, #15281, #15588 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14966 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.6, Na<=0.4, Si<=1.1) [RHS<=1]` | #15699, #15701 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14981 `Ca <- (Al<=0.3, Ba<=1, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14986 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15027, #15122, #15570, #15579, #15904 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14996 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #14997, #15002, #15005 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15057, #15059, #15086, #15087, #15875, #15886 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15023 `Ca <- (K<=0.2, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15013, #15109 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15014 `Ca <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15104 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15100, #15101, #15105 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15665 `Ca <- (ID<=2, K<=0.1, Na<=1.2, Si<=0.5) [RHS<=1]` | #15028, #15506, #15664, #15779 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15036 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15880 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.8, Si<=1.2, Type<=0) [RHS<=1]` | #15041, #15044, #15045, #15048, #15049, #15073 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #15042 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.6, Na<=0.8, Si<=1.2, Type<=0) [RHS<=1]` | #15046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15871 `Ca <- (Al<=0, K<=1.2, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15043, #15047, #15051, #15878 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15885 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15050 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15054 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #15055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15858 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15058 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15113 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.1, Na<=1.2, Si<=0.7, Type<=0) [RHS<=1]` | #15068, #15078 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15069, #15094 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15081 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15071, #15076 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15077 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15079 `Ca <- (Al<=0.3, K<=0.3, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #15082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15897 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15088, #15112, #15872 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15102 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #15106, #15121 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15391 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1]` | #15115, #15654 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15899 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15132 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15530, #15531, #15578, #15625, #15628 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15134, #15537, #15623, #15624, #15626, #15627 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15159 `Ca <- (Al<=0.2, K<=0, Mg<=1.2, Si<=0.1) [RHS<=1]` | #15444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15163 `Ca <- (Ba<=1, ID<=5, K<=1.1, Mg<=0.9, Na<=1, Si<=1.1, Type<=0) [RHS<=1]` | #15330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15166 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.9) [RHS<=1]` | #15167, #15321, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15175 `Ca <- (ID<=3, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #15214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15179 `Ca <- (ID<=7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15201, #15203 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #15182, #15199, #15220, #15335, #15341, #15342 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15324 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #15184, #15208, #15235, #15238, #15251, #15284, #15285, #15286, #15303, #15305, #15311, #15313, #15317, #15319, #15383, #15406, #15410, #15417, #15440, #15448, #15451, #15458, #15474, #15477, #15485, #15496, #15516, #15519, #15566, #15604, #15660, #15668, #15673, #15679, #15683, #15690, #15698, #15715, #15727, #15735, #15739, #15759, #15770, #15783, #15790, #15818, #15838, #15854 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15202 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #15215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15212 `Ca <- (ID<=4, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15224, #15909 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15306 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #15233, #15277 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15435 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15243, #15437, #15500 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15742 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #15244, #15747 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15261 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #15263, #15266 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15264 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #15686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15288 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #15902 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15304 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15354 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #15527 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #15381, #15387, #15388, #15389, #15402, #15414, #15541, #15644 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #15384, #15618 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15367 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15825 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15368 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15372 `Ca <- (Al<=0, Ba<=0, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15382, #15471, #15472, #15473, #15635 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #15376, #15385, #15645 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15378 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=1]` | #15380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15390 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #15386, #15468, #15632, #15636 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15392 `Ca <- (Al<=0.1, Ba<=0, Mg<=1, Na<=0.1, Si<=0.9) [RHS<=1]` | #15415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #15399, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15409 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #15526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15431 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #15426, #15432 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15447 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #15849 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #15454, #15617 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15469 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #15478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15523, #15634, #15646 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15536 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #15534, #15535, #15540, #15629 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15551 `Ca <- (Al<=0.6, ID<=10, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #15614 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15586 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #15585, #15587 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15611 `Ca <- (Al<=0.5, Ba<=1, ID<=12, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15621 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15638 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15630, #15641 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15676 `Ca <- (Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=0.3, Si<=0.6) [RHS<=1]` | #15677, #15680 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15685 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #15714, #15741 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15688 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15692 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15689, #15725 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15799 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #15703, #15798 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15811 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #15705 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15816 `Ca <- (Al<=0.1, Ba<=1, K<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15706, #15815 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15733 `Ca <- (Al<=0.5, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #15718, #15728, #15729, #15730, #15734, #15740 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15722 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15732, #15737 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15724 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15723, #15726 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15791 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0, Na<=0.4) [RHS<=1]` | #15793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15845 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #15804 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15884 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.1, Si<=0.9, Type<=0) [RHS<=1]` | #15869, #15870, #15890 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15873 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15879 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #15877, #15883, #15889 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15881 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #15882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15916 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #15917, #15918, #15919, #15921, #15922, #15925, #15936, #15937, #15938, #15939, #15940, #15941, #15942, #15943, #15946, #15947, #15948, #15949, #15950, #15951, #15957, #15958, #15961, #15962, #15963, #15964, #15965, #15966, #15970, #15971, #15972, #15974, #15975, #15976, #15977, #15979, #15981, #15982, #15983, #15984, #15987, #15988, #15989, #15990, #15991, #15992, #15993, #15994, #15995, #15999, #16000, #16001, #16004, #16005, #16006, #16007, #16008, #16009, #16010, #16011, #16012, #16013, #16014, #16015, #16016, #16017, #16018, #16019, #16020, #16021, #16022, #16024, #16025, #16027, #16028, #16035, #16036, #16037, #16040, #16044, #16045, #16046, #16047, #16053, #16054, #16055, #16056, #16057, #16059, #16061, #16065, #16066, #16067, #16068, #16069, #16070, #16071, #16072, #16074, #16075, #16077, #16088, #16089, #16091, #16092, #16101, #16104, #16108, #16111, #16114, #16115, #16116, #16117, #16118, #16119, #16120, #16122, #16123, #16124, #16127, #16128, #16129, #16130, #16131, #16132, #16133, #16134, #16135, #16144, #16146, #16147, #16165, #16166, #16169, #16176, #16178, #16179, #16180, #16181, #16182, #16183, #16193, #16196, #16200, #16202, #16203, #16204, #16205, #16206, #16212, #16213, #16214, #16219, #16221, #16222, #16230, #16236, #16240, #16241, #16242, #16245, #16249, #16250, #16251, #16252, #16253, #16256, #16257, #16258, #16260, #16264, #16266, #16268, #16272, #16277, #16280, #16281, #16282, #16283, #16284, #16285, #16290, #16291, #16292, #16293, #16294, #16302, #16304, #16306, #16315, #16318, #16329, #16333, #16334, #16335, #16336, #16337, #16339, #16341, #16343, #16344, #16345, #16346, #16347, #16348, #16351, #16353, #16356, #16357, #16358, #16361, #16362, #16363, #16365, #16366, #16367, #16369, #16371, #16372, #16373, #16376, #16377, #16378, #16379, #16380, #16381, #16382, #16384, #16385, #16386, #16389, #16390, #16391, #16392, #16393, #16398, #16403, #16418, #16419, #16422, #16423, #16424, #16425, #16427, #16437, #16444, #16445, #16446, #16447, #16448, #16451, #16452, #16453, #16459, #16461, #16462, #16465, #16467, #16469, #16470, #16471, #16472, #16473, #16474, #16476, #16478, #16479, #16481, #16482, #16484, #16487, #16488 | condizione ridondante × 269; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16126 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #15920, #15923, #15969, #16051 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #15926, #15931, #16098, #16233, #16323, #16486 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16125 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #15930, #16139, #16407, #16413, #16454 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #15998 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #15952, #15978, #15980, #15985, #15986, #16029, #16030, #16090, #16121, #16189, #16192, #16259, #16279, #16359, #16360, #16368, #16458 | condizione ridondante × 17 |
| RHS=Ca, soglia 0 | #15956 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15967, #16050, #16062, #16168, #16207, #16300, #16441, #16466, #16468 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16483 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #15960 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15996 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #16039, #16042, #16052, #16058, #16064, #16080, #16081, #16095, #16103, #16105, #16141, #16156, #16164, #16217, #16218, #16229, #16247, #16287, #16430 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15997 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #16023, #16034, #16041, #16048, #16049, #16073, #16079, #16082, #16083, #16084, #16085, #16094, #16100, #16138, #16216, #16224, #16226, #16286, #16289, #16411, #16443 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #16223 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16002, #16149, #16150, #16155, #16170, #16171, #16188, #16190, #16191, #16209, #16225, #16237 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16032 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #16043, #16063, #16076, #16078, #16086, #16099, #16102, #16137, #16142, #16143, #16145, #16151, #16167, #16173, #16174, #16175, #16177, #16185, #16194, #16199, #16201, #16208, #16211, #16215, #16231, #16234, #16248, #16288, #16297, #16307, #16321, #16326, #16404, #16405, #16409, #16421, #16431, #16435, #16436, #16438, #16439, #16490 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #16110, #16113, #16136, #16262, #16265, #16267, #16269, #16276, #16298, #16303, #16305, #16308, #16317, #16324, #16370, #16374, #16394, #16402, #16475, #16489, #16492, #16493 | condizione ridondante × 22 |
| RHS=Ca, soglia 0 | #16140 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #16172, #16187 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16228 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #16148, #16426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16432 `Ca <- (ID<=3, K<=0.5, Mg<=0.2, Na<=0.2, Si<=0.2) [RHS<=0]` | #16152 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16153 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #16160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16154 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16428 `Ca <- (ID<=3, K<=0.5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #16161 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16429 `Ca <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0]` | #16162, #16163, #16406 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16220 `Ca <- (Al<=0.2, ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #16235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16450 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #16246 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16299 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #16320, #16327 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16331 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #16332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16480 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #16338, #16387 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16350 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16364 `Ca <- (Ba<=0, ID<=4, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16395, #16494 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16498 `Ba <- (Ca<=12) [RHS<=3]` | #16496, #16500, #16501, #16502, #16504 | sbilanciata × 5 |
| RHS=Ba, soglia 3 | #16497 `Ba <- (Na<=1.2) [RHS<=3]` | #16499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16741 `Ba <- (Al<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16505, #16837 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16528 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #16508, #16801 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16511 `Ba <- (Al<=0.7, Na<=0, Si<=1.2) [RHS<=2]` | #16834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16520, #16521, #16523, #16636, #16662, #16684, #16746, #16764, #16767, #16798, #16830 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16678 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #16519, #16644, #16645, #16659, #16719, #16756, #16791, #16809, #16810 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16522, #16571, #16573, #16717, #16738, #16747 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16525 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #16643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16529 `Ba <- (Al<=0, Na<=1.2, Type<=4) [RHS<=2]` | #16533, #16599, #16638, #16679, #16774, #16826, #16829 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16530, #16602, #16603, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16535, #16538, #16541, #16550, #16575, #16627, #16642, #16646, #16647, #16710, #16749, #16754, #16782, #16807, #16808, #16811 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16755 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=2]` | #16536, #16582, #16637, #16784, #16786, #16787 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16639, #16665, #16713 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16539 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #16671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16543, #16544, #16616, #16618, #16715, #16840, #16841 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16545, #16619, #16670, #16743, #16779, #16815 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #16845 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #16547 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16548, #16556, #16562, #16628, #16723, #16725, #16726 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16620, #16721, #16724 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16551, #16552, #16576, #16607, #16655, #16711 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16553, #16565, #16653, #16664, #16680, #16707, #16709, #16813 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #16623 `Ba <- (Al<=0.6, Ca<=2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16563 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16685 `Ba <- (Al<=0.2, K<=0.6, Na<=1.2, Si<=1.2) [RHS<=2]` | #16555, #16581, #16621, #16632, #16654, #16658, #16689, #16722, #16762, #16763, #16778, #16805, #16825, #16831 | sbilanciata × 8; condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16559, #16610, #16629, #16686 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16561 `Ba <- (Al<=0.4, K<=0.8, Na<=1.2, Si<=1.2, Type<=3) [RHS<=2]` | #16560, #16583 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16564, #16570, #16624, #16661, #16698, #16772 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16566, #16611, #16625, #16630, #16701 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569, #16631 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16580 `Ba <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=2]` | #16572, #16675, #16716 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16847 `Ba <- (K<=0.1, Si<=1.2) [RHS<=2]` | #16574, #16591, #16739, #16765, #16796, #16849 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16577, #16601, #16606, #16617, #16730, #16731, #16839 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708, #16817, #16842 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16579, #16600, #16605, #16672, #16714, #16728, #16733, #16818 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #16586 `Ba <- (Al<=0.2, Ca<=2, Na<=1, Si<=0.2) [RHS<=2]` | #16687, #16690 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16695 `Ba <- (Al<=0.2, K<=1.2, Na<=0.8, Si<=0.6) [RHS<=2]` | #16589, #16693, #16696, #16823 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592, #16771 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16769 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #16593, #16790, #16792, #16851 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16594, #16633, #16635, #16651, #16705, #16706, #16712, #16752, #16753, #16781 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #16597 `Ba <- (Ca<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16595, #16663 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16598 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #16720 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16608, #16656, #16788, #16819, #16852 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16613, #16748, #16836 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16776 `Ba <- (Al<=0.4, Ca<=3, Si<=0.1, Type<=4) [RHS<=2]` | #16660, #16702 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16669 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16676, #16683, #16691, #16692, #16761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16681 `Ba <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760, #16797, #16800 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16758 `Ba <- (ID<=12, K<=0.1, Na<=1.2) [RHS<=2]` | #16745, #16783 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16750 `Ba <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=2]` | #16751, #16785 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16795 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17409, #17427, #17486 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16858 `Ba <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1]` | #16990, #17576 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045, #17047, #17051, #17504 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17464 `Ba <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #16860, #16911, #16913 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #17235, #17240 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #17058, #17247, #17546 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #16934, #16968, #17060, #17073, #17250, #17281 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17242 `Ba <- (Al<=0.4, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #16866 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16869, #17526 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17535 `Ba <- (Al<=0.7, ID<=10, K<=1.2, Si<=0.8) [RHS<=1]` | #16868, #17351 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #17091, #17109, #17153, #17154, #17155, #17313, #17333, #17334, #17386, #17422, #17510, #17565 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #16871 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #17350, #17397 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17569 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16875 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #17141 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #16894, #17214, #17294, #17319, #17322, #17440, #17442, #17494, #17496 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #16880 `Ba <- (Ca<=2, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=1]` | #16956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17284 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #16881, #16882, #17338, #17396 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16883, #16899, #16937, #16940, #16974, #17080, #17085, #17087, #17100, #17101, #17102, #17265, #17328, #17330, #17412, #17416, #17417, #17581, #17586, #17587, #17588 | condizione ridondante × 21 |
| RHS=Ba, soglia 1 | #17531 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #16888, #17273 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16896, #16938, #17495 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16948 `Ba <- (K<=0.1, Na<=1.2, Type<=0) [RHS<=1]` | #16898, #17014, #17453, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17512 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #16900, #16987, #17389, #17523 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17471 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #16903, #16920, #17271, #17552 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16905, #16941, #16943, #17110, #17135, #17136, #17205, #17270, #17315, #17381, #17468, #17469 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16915, #16944, #16973, #17183, #17213, #17317, #17462, #17589 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16907, #16927, #16972, #17266, #17267, #17268, #17345, #17420, #17421, #17457, #17458, #17459, #17465, #17466, #17467, #17470, #17520, #17560, #17561, #17562, #17563 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #16910, #17010 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #16909, #16914, #17112, #17113, #17209, #17357, #17490 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17506 `Ba <- (Al<=0.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17044, #17557 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16921, #16922, #16942, #16945, #17269, #17311, #17481, #17553, #17554 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16923, #16926, #17143, #17216, #17217, #17310, #17434, #17435, #17572 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17312 `Ba <- (Al<=1.2, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #16925, #17002, #17009 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17340 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17283, #17384, #17392, #17394 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #16930, #17055, #17062, #17264, #17538 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17540 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #16976, #16982, #17189, #17391, #17489, #17539 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17071 `Ba <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16935, #17239 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988, #17187, #17211, #17282, #17342, #17530 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17064, #17231, #17253, #17401 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #17053, #17065, #17305, #17543 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17524 `Ba <- (Al<=0.3, ID<=10, Mg<=1, Si<=1.2) [RHS<=1]` | #16952, #17256, #17544 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17068 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.2) [RHS<=1]` | #16953, #17224, #17233 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17069 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.2) [RHS<=1]` | #16954, #16955, #17052, #17234, #17303, #17487, #17545 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17243, #17337 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #17245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #17246, #17339, #17533 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17219 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #16962 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16963, #17252, #17298, #17341, #17395, #17484 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17072 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.2) [RHS<=1]` | #16967, #17059, #17230, #17285, #17455 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #16969, #17348, #17398 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17279 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.2) [RHS<=1]` | #16970, #17519 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16975, #17079, #17082, #17084, #17090, #17098, #17114, #17218, #17331, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #17388 `Ba <- (Ca<=2, ID<=10, K<=1.2, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16984, #16985, #16986, #17191, #17192 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17262 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #16981, #16995, #17479 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #16991, #17254 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993, #17431, #17488, #17541, #17542 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17275, #17536, #17537 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #16999 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17003 `Ba <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #17008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17343 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17418 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17314 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #17006, #17011, #17320 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17021 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #17184 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17022 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #17140, #17185 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17023, #17147, #17206, #17207, #17309, #17353, #17441, #17508, #17517, #17564 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17050 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #17054, #17150, #17152, #17286, #17306, #17547, #17548 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17480 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17106 `Ba <- (Al<=0.8, Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17088, #17503 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17092 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #17111, #17144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17347 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=1]` | #17108, #17419, #17493 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17318 `Ba <- (Al<=0.4, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=1]` | #17145, #17215 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17272 `Ba <- (Al<=0.6, ID<=12, K<=0, Type<=0) [RHS<=1]` | #17148 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151, #17549 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17156 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #17332, #17423 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17393 `Ba <- (Al<=1.2, ID<=12, K<=1.2, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17186, #17390 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17383 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #17220, #17534 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #17228, #17578 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17229 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17255 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #17237, #17402 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #17249 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17577 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #17485 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17344 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #17483 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17429 `Ba <- (ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #17410, #17475, #17532 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17511 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17527 `Ba <- (Al<=0.1, Ca<=1, ID<=11, Mg<=1.2) [RHS<=1]` | #17528, #17551 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17652 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #17596, #17612, #17743, #17750, #17805, #17873 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #17797 `Ba <- (Al<=0.6, ID<=1, Mg<=0.2, Si<=0.1) [RHS<=0]` | #17597, #17690, #17693, #17696, #17788 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17598 `Ba <- (Al<=0.3, ID<=5, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17667, #17668, #17672, #17695, #17732, #17733, #17734, #17787, #17855 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 0 | #17599 `Ba <- (Al<=0.2, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #17735, #17856 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17600 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #17619, #17687, #17688, #17707, #17781, #17783, #17833, #17834, #17841, #17852, #17853, #17854 | condizione ridondante × 12 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17608, #17618, #17621, #17653, #17654, #17655, #17715, #17723, #17729, #17752, #17762, #17766, #17779, #17818, #17837, #17840, #17865 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #17607 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #17807 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17610, #17617, #17624, #17639, #17658, #17669, #17679, #17682, #17683, #17684, #17685, #17702, #17713, #17714, #17757, #17774, #17778, #17808, #17886, #17890 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17611, #17645, #17650, #17704, #17746, #17747, #17755, #17759, #17776, #17879, #17888 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17851 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #17637, #17638, #17659, #17660, #17661, #17663, #17673, #17674, #17675, #17676, #17677, #17698, #17700, #17701, #17737, #17738, #17739, #17740, #17789, #17790, #17791, #17792, #17793, #17794, #17799, #17800, #17801, #17802, #17811, #17812, #17813, #17814, #17815, #17845, #17846, #17847, #17878, #17880, #17884, #17885 | condizione ridondante × 40 |
| RHS=Ba, soglia 0 | #17662 `Ba <- (Al<=0, ID<=9, K<=1.2, Mg<=0.6, Na<=0.8) [RHS<=0]` | #17699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17665 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17666, #17670, #17694, #17730, #17731, #17786 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #17689 `Ba <- (Al<=0.3, Ca<=1, ID<=6, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=0]` | #17692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17711 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #17718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17744 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.2) [RHS<=0]` | #17775 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17810 `Ba <- (Al<=0.3, ID<=2, K<=1.2, Si<=0.1) [RHS<=0]` | #17868, #17870, #17883 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17898 `Fe <- (Ba<=12) [RHS<=1]` | #17892, #17894, #17896, #17897, #17900 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #18079 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #17904, #17953, #18018 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17999 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17996 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #18152 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #18036, #18170 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #18132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #18047, #18093, #18095 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17944 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #17927, #17945 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17928 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #17946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17930 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #17947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18051 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #17931, #18050, #18124 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17934 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #17986 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17943, #18041 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948, #18059 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17949, #17968 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #18057 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17952 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #18017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18115 `Fe <- (Ca<=2, Na<=1.1, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18128 `Fe <- (Ca<=2, ID<=9, Si<=0.6, Type<=0) [RHS<=0]` | #17956, #17957, #17970, #17971, #18103, #18122, #18123, #18126 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18127 `Fe <- (Ca<=1, ID<=9, Si<=1.2, Type<=0) [RHS<=0]` | #17958, #17969 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17959 `Fe <- (Ca<=2, ID<=12, K<=0.7, Si<=0.4) [RHS<=0]` | #17972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17960 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #18144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18073 `Fe <- (Al<=0.3, ID<=12, Si<=0.4) [RHS<=0]` | #17961, #18023, #18142 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17962 `Fe <- (Al<=0.5, Ca<=1, Na<=1.2, Si<=0.4) [RHS<=0]` | #18147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18175 `Fe <- (Al<=0.2, Type<=0) [RHS<=0]` | #17974 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17976 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17978 `Fe <- (Al<=0.5, Na<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #18022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18130 `Fe <- (Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=0]` | #17987, #18148, #18149 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17988, #18069, #18138 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17989 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=1.2) [RHS<=0]` | #18013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #18014, #18112 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18021 `Fe <- (Al<=0.2, K<=0.6, Si<=1.2, Type<=2) [RHS<=0]` | #18005, #18020 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18011, #18080 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18016 `Fe <- (Al<=0.2, ID<=12, K<=0.6) [RHS<=0]` | #18015, #18139, #18141 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18024 `Fe <- (Al<=0.5, ID<=9, Na<=1.1, Si<=0.7) [RHS<=0]` | #18025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18070 `Fe <- (Al<=0.3, ID<=7, Si<=1.2) [RHS<=0]` | #18026, #18145 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18120 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #18027, #18118 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18091 `Fe <- (ID<=4, Mg<=0.7, Na<=1.2) [RHS<=0]` | #18028, #18165 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18101 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18044 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #18042, #18129, #18157 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #18045, #18173 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #18046 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18143 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18054 `Fe <- (Al<=0.2, Ca<=1, Na<=1.2) [RHS<=0]` | #18104 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #18136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18067 `Fe <- (K<=0, Mg<=1.2, Na<=1.2) [RHS<=0]` | #18135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18137 `Fe <- (K<=0.1, Mg<=1.2, Si<=0.6) [RHS<=0]` | #18068, #18087 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18072 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #18077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18119, #18121 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18084 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #18172 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18108 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.2) [RHS<=0]` | #18097, #18106 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18133 `Fe <- (Mg<=0.7, Na<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #18134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18184 `Type <- (Ba<=12) [RHS<=6]` | #18177, #18179, #18181, #18182, #18183 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #18191 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #18185, #18187, #18190, #18193, #18196, #18199 | condizione ridondante × 6 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18188, #18195, #18197 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #18194 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #18189, #18201 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #18202 `Type <- (Al<=0.4, Mg<=0.1, Na<=0) [RHS<=4]` | #18209, #18214, #18217 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 4 | #18210 `Type <- (K<=0, Na<=0.1, Si<=0) [RHS<=4]` | #18203, #18221 | condizione ridondante × 2 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18204, #18207, #18213, #18216 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 3 | #18226 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #18222 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18231 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #18228, #18229, #18237, #18242, #18246, #18247, #18256, #18265, #18267, #18268, #18270, #18271, #18272, #18278, #18282, #18284, #18292, #18295, #18300, #18301, #18302, #18304 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #18255 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #18233, #18234, #18250, #18276, #18289, #18303 | condizione ridondante × 6 |
| RHS=Type, soglia 2 | #18254 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #18285 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18306, #18348, #18350 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18454 `Type <- (ID<=3, Na<=0.8, Si<=1.2) [RHS<=1]` | #18308, #18335, #18346, #18352, #18409 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #18332 `Type <- (ID<=3, K<=1, Na<=0.8) [RHS<=1]` | #18309, #18314, #18324, #18327, #18357, #18434 | sbilanciata × 6 |
| RHS=Type, soglia 1 | #18310 `Type <- (Al<=1.2, ID<=7, Na<=0.5) [RHS<=1]` | #18329, #18336, #18344, #18431, #18455 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #18345 `Type <- (Ba<=1, ID<=8, Na<=0.3) [RHS<=1]` | #18311, #18330, #18432, #18446 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18312, #18371, #18443, #18444 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18328 `Type <- (ID<=2, K<=1.2, Na<=1.2) [RHS<=1]` | #18313, #18343, #18430 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18373, #18392, #18414, #18417, #18440, #18442 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18319, #18441 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18358, #18370, #18435 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18376, #18395, #18398, #18416 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18355, #18375, #18378, #18391, #18393, #18396 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18368, #18394, #18410, #18426, #18439, #18449, #18450 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #18433 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #18339, #18361 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18385 `Type <- (ID<=1, K<=1.2) [RHS<=1]` | #18341, #18364, #18406, #18420 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18457 `Type <- (Ca<=2, ID<=9, Mg<=1.2) [RHS<=1]` | #18349 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18428 `Type <- (Al<=0.2, Ca<=2, ID<=12, Si<=0.6) [RHS<=1]` | #18351, #18381, #18418 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411, #18412 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18438 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18359, #18367 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18360, #18366, #18429, #18437, #18445 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18424 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18383, #18404, #18425 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18384 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #18405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18388 `Type <- (Al<=0.1, Ca<=2, ID<=12, K<=0) [RHS<=1]` | #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18419 `Type <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.4) [RHS<=1]` | #18399, #18401, #18402 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18427 `Type <- (Al<=0.4, Ca<=2, ID<=12, Si<=0.4) [RHS<=1]` | #18403 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18423 `Type <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=1]` | #18456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18610, #18629, #18634, #18638, #18656, #18694, #18712, #18738 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18461 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #18611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18466, #18613, #18630, #18633, #18639, #18714, #18717, #18740, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Type, soglia 0 | #18464 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #18631, #18715, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18467 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #18567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18468 `Type <- (Al<=0.2, ID<=12, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #18607 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18736 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #18470 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471, #18484, #18501, #18594 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18500, #18599 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18612 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #18477, #18485, #18491, #18492, #18595, #18602, #18625, #18693 | condizione ridondante × 8 |
| RHS=Type, soglia 0 | #18478 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18486, #18504, #18600 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18493 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #18525, #18526, #18622, #18624, #18689, #18690, #18691 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18648 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #18496, #18579, #18626, #18704, #18723 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18498, #18499, #18514, #18555, #18557, #18580, #18581 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18502 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.2) [RHS<=0]` | #18503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18582 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #18508 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18554 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18583 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #18729, #18732, #18733 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18593 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18628 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #18739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18650 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #18659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18663 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #18713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18721 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #18681, #18682 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18710 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #18731 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18726 `Type <- (Al<=0.8, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #18727, #18728 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 18179 | `Type <- (Ca<=12) [RHS<=6]` | 1206 |
| 18180 | `Type <- (Si<=1.2) [RHS<=6]` | 1087 |

Copertura: Cov(A→B) = 75.00%, Cov(B→A) = 100.00%; il minimo è 75.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 9433 regole riduce il termine quadratico di circa **3.9 volte** ((18747/9433)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5480 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_4/soglia_12/rfd_potate_glass_64_4_soglia_12.csv`
