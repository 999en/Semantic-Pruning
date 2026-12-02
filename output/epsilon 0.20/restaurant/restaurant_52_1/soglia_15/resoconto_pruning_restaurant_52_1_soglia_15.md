# Potatura semantica delle RFD — restaurant_52_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_52_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1127 |
| RFD rimosse | 834 |
| Riduzione | 42.5% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1127 |
| Cluster con più di una RFD | 245 |
| Cluster da una sola RFD | 882 |
| RFD con donor set vuoto (non fuse) | 377 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.03x |

## Lettura del risultato

La riduzione è 42.5% (834 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 245 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=10. Cluster di 3 regole; rappresentante scelta: #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 935 | `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | 3 | 31 | 0.0968 | 0.0000 | **rappresentante** |
| 939 | `phone <- (addr<=12, class<=12, type<=7) [RHS<=10]` | 3 | 30 | 0.1935 | 0.0968 | sbilanciata (somma distanze 0.1935 contro 0.0968) |
| 971 | `phone <- (addr<=11, city<=8, class<=15, type<=7) [RHS<=10]` | 4 | 31 | 0.0968 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #971 ha 4 attributi LHS contro 3 di #935, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=10. Cluster di 5 regole; rappresentante scelta: #889 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 885 | `phone <- (city<=4, name<=5, type<=10) [RHS<=10]` | 3 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.3667) |
| 889 | `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | 3 | 5 | 0.3667 | 0.0000 | **rappresentante** |
| 893 | `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | 3 | 5 | 0.3667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #889 ha la somma di distanze minima (0.3667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #885 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #25 `city <- (class<=2, phone<=8) [RHS<=15]` | #27 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 14 | #31 `city <- (name<=9, phone<=4, type<=10) [RHS<=14]` | #40 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #47 `city <- (addr<=13, class<=15, type<=3) [RHS<=14]` | #32, #43 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 14 | #61 `city <- (class<=2, name<=9) [RHS<=14]` | #37 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #52 `city <- (class<=14, name<=7, phone<=7) [RHS<=14]` | #62 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #97 `city <- (addr<=9, name<=8) [RHS<=13]` | #66 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #125 `city <- (class<=3, name<=5) [RHS<=13]` | #67, #86, #110, #119 | condizione ridondante × 4 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75, #134 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #89 `city <- (class<=15, name<=8, type<=3) [RHS<=13]` | #160 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #90 `city <- (class<=15, name<=9, type<=1) [RHS<=13]` | #91 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #92, #95, #115 | condizione ridondante × 3 |
| RHS=city, soglia 13 | #93 `city <- (class<=15, name<=7, type<=5) [RHS<=13]` | #94, #158 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #99 `city <- (addr<=8, name<=15) [RHS<=13]` | #120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #100 `city <- (addr<=15, class<=10, type<=1) [RHS<=13]` | #102, #103, #132 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #156 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #114 `city <- (class<=12, name<=7, phone<=7) [RHS<=13]` | #159, #161 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #118 `city <- (class<=6, name<=9, phone<=7) [RHS<=13]` | #163, #164 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #127 `city <- (addr<=14, class<=15, phone<=7, type<=3) [RHS<=13]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #150 `city <- (addr<=9, phone<=8, type<=4) [RHS<=13]` | #155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #206 `city <- (class<=15, name<=4) [RHS<=12]` | #166, #169, #171, #172, #174, #175, #176, #185, #190, #191, #193, #202, #205, #208, #211, #212, #214, #216, #217, #218, #219, #222, #223, #229, #230, #231, #245, #248, #263, #264, #283, #287, #288, #289, #290, #291, #292, #326, #329, #335, #337, #338 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=city, soglia 12 | #167 `city <- (addr<=9, name<=9, phone<=5) [RHS<=12]` | #246 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #170 `city <- (addr<=6, name<=8, phone<=6) [RHS<=12]` | #199, #204, #247 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #209 `city <- (class<=15, name<=5, type<=5) [RHS<=12]` | #173, #179, #180, #234, #254, #270, #293, #297, #336 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #184 `city <- (phone<=3, type<=10) [RHS<=12]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #187 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #306 `city <- (addr<=9, class<=1, phone<=7) [RHS<=12]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #286 `city <- (name<=2) [RHS<=12]` | #213, #327 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #220 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #323 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #233, #235, #236 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #238 `city <- (addr<=15, name<=13, phone<=6, type<=1) [RHS<=12]` | #255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #239, #256 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #243 `city <- (addr<=14, name<=15, phone<=5, type<=4) [RHS<=12]` | #250, #251 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #325 `city <- (addr<=10, name<=8, type<=4) [RHS<=12]` | #249 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #253 `city <- (addr<=15, name<=14, phone<=5, type<=3) [RHS<=12]` | #269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #259 `city <- (addr<=15, name<=8, phone<=8, type<=3) [RHS<=12]` | #260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #330 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #265 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #309 `city <- (addr<=15, class<=8, phone<=5) [RHS<=12]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #318 `city <- (addr<=10, phone<=4, type<=8) [RHS<=12]` | #319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #324 `city <- (addr<=15, name<=5, type<=5) [RHS<=12]` | #333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #374, #461 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #340 `city <- (addr<=10, class<=15, name<=10, type<=4) [RHS<=11]` | #452 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #402 `city <- (name<=1, type<=9) [RHS<=11]` | #341, #343, #344, #345, #346, #347, #348, #349, #357, #358, #365, #369, #371, #376, #377, #383, #384, #387, #403, #410, #413, #414, #415, #416, #417, #418, #419, #423, #424, #425, #426, #430, #431, #432, #433, #434, #439, #440, #441, #442, #450, #455, #462, #464, #468, #469, #472, #491, #493, #494, #496, #497, #498, #499, #502, #503, #505, #506, #508, #509, #510, #511, #516, #520, #522, #523, #525, #528, #529, #530, #536, #545, #549, #550, #553, #555, #556, #558, #559 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #463 `city <- (class<=15, name<=5, type<=4) [RHS<=11]` | #342, #356, #359, #443, #446, #451, #465, #504, #513, #514, #515, #518, #524, #544, #547 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #373, #404, #437 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #360, #367, #477 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #385 `city <- (name<=2, phone<=9, type<=6) [RHS<=11]` | #492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #390 `city <- (addr<=11, class<=15, phone<=6, type<=3) [RHS<=11]` | #394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #393 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #406 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=6) [RHS<=11]` | #408, #411, #420, #428, #458 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=city, soglia 11 | #412 `city <- (addr<=15, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #532 `city <- (addr<=6, name<=8, phone<=6, type<=8) [RHS<=11]` | #422 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #456, #459 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #445 `city <- (addr<=15, class<=6, name<=10, phone<=6, type<=6) [RHS<=11]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #470 `city <- (class<=3, name<=6, type<=7) [RHS<=11]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #483 `city <- (addr<=5, phone<=6, type<=4) [RHS<=11]` | #534 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #485 `city <- (addr<=12, phone<=3, type<=9) [RHS<=11]` | #507 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #487 `city <- (addr<=8, phone<=4, type<=8) [RHS<=11]` | #540 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #527 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #543 `city <- (class<=15, name<=9, phone<=5, type<=8) [RHS<=11]` | #557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #548 `city <- (class<=11, name<=6, phone<=7, type<=6) [RHS<=11]` | #551, #552, #554 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 10 | #592 `city <- (name<=1, type<=6) [RHS<=10]` | #560, #561, #563, #569, #571, #572, #573, #576, #578, #579, #582, #583, #584, #586, #587, #591, #593, #600, #601, #604, #605, #606, #607, #612, #621, #622, #626, #627, #628, #633, #634, #635, #636, #637, #640, #644, #646, #647, #648, #649, #651, #652, #654, #655, #657 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #562 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #602 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #624 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #564, #568, #594, #596, #629, #641 | condizione ridondante × 6 |
| RHS=city, soglia 10 | #565 `city <- (addr<=7, class<=15, name<=10, type<=5) [RHS<=10]` | #595 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #619 `city <- (addr<=4, name<=9, type<=5) [RHS<=10]` | #566, #597 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #598, #603 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #570 `city <- (addr<=6, class<=15, name<=15, type<=5) [RHS<=10]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #613 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #575 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #615 `city <- (addr<=5, phone<=6, type<=2) [RHS<=10]` | #650 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #680 `city <- (addr<=2, name<=12, type<=5) [RHS<=9]` | #658, #659, #661, #663, #667, #670, #688 | condizione ridondante × 7 |
| RHS=city, soglia 9 | #660 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=9]` | #664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #665 `city <- (addr<=9, class<=6, name<=12, type<=3) [RHS<=9]` | #666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #673 `city <- (addr<=5, phone<=5, type<=4) [RHS<=9]` | #681 | condizione ridondante × 1 |
| RHS=city, soglia 8 | #689 `city <- (addr<=14, class<=1, name<=7, type<=5) [RHS<=8]` | #691, #692 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #743 `city <- (addr<=1, type<=5) [RHS<=5]` | #695, #696, #697, #701, #705, #706, #707, #710, #711, #714, #719, #720, #721, #722, #723, #724, #726, #729, #731, #733, #734, #735, #740, #746, #748, #749, #750, #751, #754, #763, #765, #770, #771, #772, #776, #785, #786, #787, #789, #791, #792, #793, #795, #797, #798, #799, #800, #801, #802, #803, #804, #805, #806, #807, #808, #809, #810, #811, #813, #814, #817 | condizione ridondante × 61 |
| RHS=city, soglia 5 | #779 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #698, #709, #718, #767, #780, #782 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #788 `city <- (addr<=4, name<=8, type<=5) [RHS<=5]` | #699, #752, #769, #796 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #704 `city <- (addr<=9, class<=6, name<=15, type<=3) [RHS<=5]` | #716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #708, #715, #717, #739, #741, #778, #781 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #784 `city <- (addr<=6, class<=13, type<=4) [RHS<=5]` | #713 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #728 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #773, #790, #794 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #730 `city <- (addr<=9, class<=15, phone<=5, type<=5) [RHS<=5]` | #742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #732 `city <- (addr<=12, class<=13, phone<=5, type<=4) [RHS<=5]` | #747 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #744 `city <- (addr<=10, class<=14, name<=10, phone<=6, type<=5) [RHS<=5]` | #745, #753, #757 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #758 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=1) [RHS<=5]` | #760, #762 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 12 | #821 `phone <- (city<=15) [RHS<=12]` | #820, #823 | sbilanciata × 2 |
| RHS=phone, soglia 11 | #845 `phone <- (addr<=11, city<=7) [RHS<=11]` | #834 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #849 `phone <- (addr<=10, name<=8) [RHS<=11]` | #835 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #881 `phone <- (addr<=14, class<=11, name<=13, type<=6) [RHS<=10]` | #878, #973 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #879, #972 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #882 `phone <- (addr<=15, class<=8, name<=14, type<=7) [RHS<=10]` | #974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #889 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #885, #893, #901, #983 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #928 `phone <- (addr<=5, name<=8) [RHS<=10]` | #890, #891 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #898, #905 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #897 `phone <- (addr<=13, city<=5, name<=6) [RHS<=10]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #909 `phone <- (name<=1) [RHS<=10]` | #900, #908, #930, #931, #941 | condizione ridondante × 5 |
| RHS=phone, soglia 10 | #932 `phone <- (addr<=6, name<=6) [RHS<=10]` | #902, #903 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #916 `phone <- (addr<=11, city<=5, type<=4) [RHS<=10]` | #914, #918, #1011, #1012 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #988, #990 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #917 `phone <- (addr<=14, city<=4, type<=3) [RHS<=10]` | #994, #1015 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #939, #971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #949 `phone <- (addr<=14, class<=12, name<=9) [RHS<=10]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #957 `phone <- (addr<=15, name<=2, type<=9) [RHS<=10]` | #958, #965, #981 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #976 `phone <- (addr<=9, city<=9, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001, #1006 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1017, #1093, #1098 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1019 `phone <- (addr<=13, city<=9, class<=3, type<=6) [RHS<=9]` | #1101 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1020 `phone <- (addr<=15, city<=10, class<=2, type<=5) [RHS<=9]` | #1094 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1022, #1052 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1023, #1126 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1029, #1139 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031, #1127 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1035 `phone <- (addr<=6, city<=9, class<=15) [RHS<=9]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039, #1115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1116 `phone <- (name<=1, type<=9) [RHS<=9]` | #1040, #1073, #1121, #1155, #1157, #1158, #1173, #1174, #1180 | condizione ridondante × 9 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1103 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1102 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1043 `phone <- (addr<=14, class<=2, name<=9, type<=9) [RHS<=9]` | #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1044 `phone <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=9]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1046 `phone <- (addr<=11, class<=3, name<=12, type<=8) [RHS<=9]` | #1053, #1099 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1129 `phone <- (addr<=9, class<=15, type<=2) [RHS<=9]` | #1049, #1050 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1091 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1056 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #1095 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1058 `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | #1057, #1059, #1092 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1061 `phone <- (addr<=9, class<=7, name<=14, type<=7) [RHS<=9]` | #1062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1064 `phone <- (addr<=13, class<=2, name<=10, type<=8) [RHS<=9]` | #1097 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1067 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #1066, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1105 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1134 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #1070 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1072, #1078, #1081, #1082, #1120, #1140, #1141, #1146, #1149, #1161, #1162 | condizione ridondante × 11 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1083, #1164, #1171, #1182 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1119 `phone <- (addr<=6, name<=5) [RHS<=9]` | #1084, #1085, #1087, #1172 | condizione ridondante × 4 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1089 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1111 `phone <- (addr<=14, city<=9, class<=2, name<=9) [RHS<=9]` | #1112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1135 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #1137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1175 `phone <- (addr<=11, city<=9, name<=4, type<=9) [RHS<=9]` | #1176, #1179, #1183 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1186 `phone <- (addr<=11, city<=4, class<=3, type<=6) [RHS<=8]` | #1280, #1296, #1297, #1298, #1310, #1311, #1337 | condizione ridondante × 7 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1187, #1361, #1362, #1363 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1188, #1190, #1196 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1191 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1364 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #1195, #1371 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1352, #1353 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1199 `phone <- (addr<=10, class<=2, name<=13, type<=5) [RHS<=8]` | #1204, #1219, #1227, #1229, #1244, #1328 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1200 `phone <- (addr<=8, class<=2, name<=14, type<=7) [RHS<=8]` | #1214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1292, #1332 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1210 `phone <- (addr<=9, class<=9, name<=14, type<=4) [RHS<=8]` | #1278, #1294, #1329 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1212 `phone <- (addr<=6, class<=8, name<=14, type<=6) [RHS<=8]` | #1211, #1279 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1215 `phone <- (addr<=8, class<=1, name<=14, type<=8) [RHS<=8]` | #1281, #1283, #1284, #1289, #1290 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1216 `phone <- (addr<=14, class<=1, name<=9, type<=6) [RHS<=8]` | #1286, #1416, #1417, #1420 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1232, #1233, #1235, #1312, #1313, #1314, #1325 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1236, #1238, #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1220, #1252, #1253, #1257, #1260, #1261, #1262, #1264, #1265, #1266, #1267, #1268, #1269, #1272, #1287, #1343, #1351, #1359, #1372, #1373, #1374, #1376, #1377, #1379, #1380, #1381, #1382, #1390, #1405, #1421, #1424 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 8 | #1221 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #1335 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1251 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #1222, #1228, #1234, #1254, #1393, #1395, #1398, #1400, #1404, #1408, #1410, #1415, #1418, #1419 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1299, #1327 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1369 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #1230 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1259 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #1231, #1339, #1342, #1348 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1240 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #1321 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1320 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1247 `phone <- (addr<=14, class<=3, name<=8, type<=4) [RHS<=8]` | #1334 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1248 `phone <- (addr<=13, class<=3, name<=6, type<=10) [RHS<=8]` | #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1270 `phone <- (addr<=9, city<=4, name<=5) [RHS<=8]` | #1344 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1360 `phone <- (addr<=3, name<=5) [RHS<=8]` | #1271, #1409 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1273 `phone <- (addr<=9, city<=4, class<=4, name<=15, type<=9) [RHS<=8]` | #1288, #1303, #1305, #1323 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1274 `phone <- (addr<=13, city<=4, class<=1, name<=11, type<=11) [RHS<=8]` | #1333, #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1275 `phone <- (addr<=11, city<=11, class<=3, name<=10, type<=7) [RHS<=8]` | #1304, #1306, #1307, #1308, #1309 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 8 | #1276 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #1324, #1336 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1293 `phone <- (addr<=9, city<=8, class<=15, name<=13, type<=5) [RHS<=8]` | #1291, #1295 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1301 `phone <- (addr<=9, city<=4, class<=13, name<=15, type<=5) [RHS<=8]` | #1326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1346 `phone <- (addr<=9, city<=4, class<=4, name<=11) [RHS<=8]` | #1347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1388 `phone <- (addr<=5, class<=4, name<=15) [RHS<=8]` | #1350, #1386, #1389 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1425 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #1525 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1430 `phone <- (city<=4, class<=15, name<=4, type<=8) [RHS<=7]` | #1431, #1471, #1511, #1528, #1535 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1437 `phone <- (city<=7, class<=3, name<=6, type<=4) [RHS<=7]` | #1450, #1495, #1497, #1498 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1438 `phone <- (city<=7, class<=2, name<=6, type<=5) [RHS<=7]` | #1446, #1499, #1522, #1536, #1539 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1546, #1552 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1440 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #1550 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1455, #1460, #1477, #1479, #1480, #1512, #1533, #1534 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1493, #1537 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1456 `phone <- (addr<=10, class<=3, name<=14, type<=3) [RHS<=7]` | #1507 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1459 `phone <- (addr<=6, class<=12, name<=13, type<=2) [RHS<=7]` | #1467, #1468, #1473, #1519, #1530, #1531 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1516 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1474 `phone <- (addr<=8, class<=4, name<=13, type<=3) [RHS<=7]` | #1532 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1484, #1485, #1486, #1487, #1488, #1489, #1542, #1543, #1544, #1547, #1548, #1549, #1555, #1564, #1565, #1566, #1569, #1570, #1573, #1578 | condizione ridondante × 20 |
| RHS=phone, soglia 7 | #1503 `phone <- (addr<=7, city<=4, class<=3, name<=14, type<=6) [RHS<=7]` | #1513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1505 `phone <- (addr<=4, city<=4, class<=8, name<=14, type<=7) [RHS<=7]` | #1521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1506 `phone <- (addr<=9, city<=4, class<=9, name<=13, type<=2) [RHS<=7]` | #1517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1575, #1582, #1583 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #1557 `phone <- (addr<=2, class<=15, type<=10) [RHS<=7]` | #1561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1559 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #1560, #1562 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1579 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #1580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1633, #1634 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1585 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1613, #1626, #1627, #1629, #1635 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #1589 `phone <- (addr<=3, class<=4, name<=12, type<=2) [RHS<=6]` | #1599, #1619, #1625 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1598 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1631 `phone <- (city<=4, name<=1) [RHS<=6]` | #1605, #1606 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1688 `phone <- (addr<=2, class<=13, name<=5) [RHS<=5]` | #1642, #1689 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1685 `phone <- (addr<=2, class<=10, type<=2) [RHS<=5]` | #1644 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671, #1679, #1690 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 5 | #1682 `phone <- (addr<=0, name<=6) [RHS<=5]` | #1692, #1694 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1691 `phone <- (addr<=0, class<=11, name<=15) [RHS<=5]` | #1695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1698 `phone <- (city<=4, class<=0) [RHS<=4]` | #1705, #1706, #1707, #1708, #1709, #1710, #1711, #1712, #1714, #1716, #1720, #1721 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=phone, soglia 4 | #1717 `phone <- (addr<=1, class<=1, name<=15) [RHS<=4]` | #1699, #1700, #1703, #1704, #1718, #1722, #1723 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1719, #1724 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #1746 `phone <- (class<=0, type<=9) [RHS<=2]` | #1741, #1742, #1747, #1755, #1756, #1757, #1758, #1759, #1760, #1761, #1762 | condizione ridondante × 11 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1781, #1784, #1785 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1839 `type <- (city<=4, name<=2) [RHS<=14]` | #1791, #1792, #1793, #1805, #1812, #1814, #1815, #1816, #1817, #1818, #1819, #1820, #1822, #1823, #1824, #1825, #1826, #1827 | condizione ridondante × 18 |
| RHS=type, soglia 14 | #1838 `type <- (city<=4, class<=1, name<=11, phone<=3) [RHS<=14]` | #1799, #1800, #1802 | condizione ridondante × 3 |
| RHS=type, soglia 14 | #1813 `type <- (addr<=4, city<=4, name<=6) [RHS<=14]` | #1844, #1845 | condizione ridondante × 2 |
| RHS=type, soglia 14 | #1834 `type <- (city<=4, class<=15, name<=4, phone<=5) [RHS<=14]` | #1835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1895, #1921, #1922 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1891 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1892, #1897, #1920, #1923, #1924, #1925 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1912, #1913, #1914, #1926 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 7603 |
| 822 | `phone <- (addr<=15) [RHS<=12]` | 2822 |

Copertura: Cov(A→B) = 36.63%, Cov(B→A) = 100.00%; il minimo è 36.63%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1127 regole riduce il termine quadratico di circa **3.0 volte** ((1961/1127)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 377 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_52_1/soglia_15/rfd_potate_restaurant_52_1_soglia_15.csv`
