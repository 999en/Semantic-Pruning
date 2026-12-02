# Potatura semantica delle RFD — restaurant_52_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_52_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1284 |
| RFD rimosse | 677 |
| Riduzione | 34.5% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1284 |
| Cluster con più di una RFD | 255 |
| Cluster da una sola RFD | 1029 |
| RFD con donor set vuoto (non fuse) | 408 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.33x |

## Lettura del risultato

La riduzione è 34.5% (677 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 255 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1055 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 14 | 0.0000 | 0.0000 | **rappresentante** |
| 1091 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 14 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1091 ha 5 attributi LHS contro 4 di #1055, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=12. Cluster di 8 regole; rappresentante scelta: #316 `city <- (addr<=9, phone<=6, type<=4) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 315 | `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | 3 | 5 | 1.4000 | 0.2000 | sbilanciata (somma distanze 1.4000 contro 0.4000) |
| 316 | `city <- (addr<=9, phone<=6, type<=4) [RHS<=12]` | 3 | 4 | 0.4000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #316 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #315 (1.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #6 `city <- (class<=3, phone<=8, type<=10) [RHS<=15]` | #21 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 14 | #43 `city <- (addr<=15, class<=15, type<=1) [RHS<=14]` | #32, #47 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 14 | #41 `city <- (addr<=10, type<=1) [RHS<=14]` | #42 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #100 `city <- (addr<=15, class<=10, type<=1) [RHS<=13]` | #71, #72, #75, #76, #102, #103, #128, #129, #132, #134 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 13 | #77 `city <- (addr<=15, class<=7, name<=15, phone<=7) [RHS<=13]` | #79 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #154 `city <- (addr<=15, name<=7, type<=1) [RHS<=13]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84, #155 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #90 `city <- (class<=15, name<=9, type<=1) [RHS<=13]` | #160 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #99 `city <- (addr<=8, name<=15) [RHS<=13]` | #120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #104 `city <- (addr<=9, class<=15) [RHS<=13]` | #107 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #115 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #135 `city <- (addr<=9, type<=3) [RHS<=13]` | #150, #151 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #163 `city <- (class<=7, name<=9, phone<=8, type<=9) [RHS<=13]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #170 `city <- (addr<=6, name<=8, phone<=6) [RHS<=12]` | #171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #275 `city <- (class<=0) [RHS<=12]` | #174 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #175 `city <- (addr<=15, class<=6, name<=6, type<=7) [RHS<=12]` | #176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #178 `city <- (addr<=15, class<=7, name<=10, type<=4) [RHS<=12]` | #181, #182, #183, #278, #281, #295, #299, #300 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #293 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #186, #187 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #305 `city <- (addr<=15, class<=2, phone<=6) [RHS<=12]` | #188, #197 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #191 `city <- (addr<=11, class<=15, name<=7, phone<=7) [RHS<=12]` | #193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #198 `city <- (addr<=15, class<=2, name<=10, phone<=7) [RHS<=12]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #199 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #310 `city <- (addr<=7, class<=6, phone<=7) [RHS<=12]` | #200 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #208 `city <- (class<=3, name<=5, type<=10) [RHS<=12]` | #337 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #216 `city <- (addr<=12, class<=3, name<=7) [RHS<=12]` | #217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #222 `city <- (addr<=8, class<=2, name<=10) [RHS<=12]` | #223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #225 `city <- (addr<=5, class<=15) [RHS<=12]` | #307 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #322 `city <- (addr<=7, name<=9, type<=6) [RHS<=12]` | #233, #235, #236, #240, #257, #261, #262, #323, #332 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 12 | #321 `city <- (addr<=9, name<=7, type<=6) [RHS<=12]` | #234, #325, #336 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 12 | #316 `city <- (addr<=9, phone<=6, type<=4) [RHS<=12]` | #242, #244, #255, #266, #267, #268, #315 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=city, soglia 12 | #243 `city <- (addr<=14, name<=15, phone<=5, type<=4) [RHS<=12]` | #250, #251, #253, #269 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #256 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #258 `city <- (addr<=12, name<=8, phone<=10, type<=1) [RHS<=12]` | #260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #334 `city <- (addr<=12, name<=7, type<=1) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #279 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #289 `city <- (addr<=15, class<=13, name<=7, phone<=7, type<=9) [RHS<=12]` | #291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #294 `city <- (addr<=15, class<=15, name<=9, phone<=6, type<=11) [RHS<=12]` | #296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #311 `city <- (addr<=12, class<=15, phone<=5) [RHS<=12]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #483 `city <- (addr<=5, phone<=6, type<=4) [RHS<=11]` | #339, #340, #351, #352, #353, #355, #373, #374, #375, #390, #394, #398, #400, #404, #405, #407, #421, #429, #435, #436, #437, #438, #444, #445, #449, #452, #456, #459, #461 | condizione ridondante × 29 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #347, #423, #441 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #345, #426, #431 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #402 `city <- (name<=1, type<=9) [RHS<=11]` | #346, #382, #384, #403, #410, #413, #415, #416, #425, #439, #442, #468, #472, #477, #488, #489, #491, #492, #493, #496, #497, #503, #506, #510, #528, #531, #556 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #350, #363, #368, #370, #393, #396, #447, #475, #478 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #354 `city <- (addr<=14, class<=15, name<=9, type<=1) [RHS<=11]` | #443, #454, #542 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #358, #360, #365, #367, #369, #371 | condizione ridondante × 6 |
| RHS=city, soglia 11 | #479 `city <- (addr<=5, class<=15, type<=9) [RHS<=11]` | #361, #362 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #480 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #364, #366 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #388 `city <- (addr<=12, class<=15, phone<=5, type<=6) [RHS<=11]` | #406, #411, #420, #458 | condizione ridondante × 4 |
| RHS=city, soglia 11 | #391 `city <- (addr<=8, class<=15, phone<=6, type<=9) [RHS<=11]` | #409, #457 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #408 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=9) [RHS<=11]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #412 `city <- (addr<=15, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #417 `city <- (addr<=13, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #419, #430 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #424 `city <- (addr<=12, class<=11, name<=6, phone<=9, type<=9) [RHS<=11]` | #440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #463 `city <- (class<=15, name<=5, type<=4) [RHS<=11]` | #465, #547 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #469 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #553 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #481 `city <- (addr<=8, phone<=5, type<=4) [RHS<=11]` | #539, #541 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #484 `city <- (addr<=9, phone<=4, type<=3) [RHS<=11]` | #515, #519, #537, #538 | condizione ridondante × 4 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #487, #507, #527, #533, #540 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #499 `city <- (addr<=2, name<=7, type<=9) [RHS<=11]` | #505, #508, #520, #529, #546 | condizione ridondante × 5 |
| RHS=city, soglia 11 | #509 `city <- (addr<=13, name<=3, phone<=6, type<=9) [RHS<=11]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #511 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #543 `city <- (class<=15, name<=9, phone<=5, type<=8) [RHS<=11]` | #555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #544 `city <- (class<=15, name<=6, phone<=6, type<=5) [RHS<=11]` | #545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #615 `city <- (addr<=5, phone<=6, type<=2) [RHS<=10]` | #562, #565, #585, #595, #602 | condizione ridondante × 5 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #566, #567, #594, #597, #598, #603, #631 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570, #577, #588, #611 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #609 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #574 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #616 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #618, #640, #641 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #632 `city <- (addr<=6, name<=12, phone<=6, type<=2) [RHS<=10]` | #650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #664 `city <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=9]` | #665, #668 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 9 | #673 `city <- (addr<=5, phone<=5, type<=4) [RHS<=9]` | #671 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #674 `city <- (addr<=12, phone<=3, type<=5) [RHS<=9]` | #683, #686 | condizione ridondante × 2 |
| RHS=city, soglia 9 | #681 `city <- (addr<=6, name<=15, phone<=5, type<=4) [RHS<=9]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #719, #766, #770 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #703 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #712, #737, #738, #744, #745, #753, #756, #757 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #775 `city <- (addr<=6, class<=14, type<=3) [RHS<=5]` | #704, #713, #714, #715, #716, #755, #781, #784 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #705 `city <- (addr<=10, class<=4, name<=10, type<=4) [RHS<=5]` | #730, #732, #733, #736, #742, #747, #748, #758, #759, #760, #762, #768 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #708, #709, #717, #779 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #723 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #725 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #782 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #739 | condizione ridondante × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #842 `phone <- (name<=14, type<=1) [RHS<=11]` | #829 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #847 `phone <- (addr<=10, type<=4) [RHS<=11]` | #838 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #878 `phone <- (addr<=14, class<=12, name<=12, type<=6) [RHS<=10]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #941 `phone <- (city<=6, name<=3) [RHS<=10]` | #908 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #909 `phone <- (name<=1) [RHS<=10]` | #930, #957 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #972 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #973 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #949 `phone <- (addr<=14, class<=12, name<=9) [RHS<=10]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #986 `phone <- (addr<=10, city<=6, name<=11, type<=5) [RHS<=10]` | #987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1020 `phone <- (addr<=15, city<=10, class<=2, type<=5) [RHS<=9]` | #1022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1023, #1126 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1138 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1134 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #1028, #1135 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1029 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1148 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #1042, #1071, #1102 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1043 `phone <- (addr<=14, class<=2, name<=9, type<=9) [RHS<=9]` | #1111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1045 `phone <- (addr<=13, class<=3, name<=11, type<=6) [RHS<=9]` | #1101 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1052, #1094 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1123 `phone <- (class<=2, name<=11, type<=6) [RHS<=9]` | #1048, #1093 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1050 `phone <- (addr<=8, class<=15, name<=15, type<=4) [RHS<=9]` | #1069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1051 `phone <- (addr<=9, class<=11, name<=15, type<=4) [RHS<=9]` | #1063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1064 `phone <- (addr<=13, class<=2, name<=10, type<=8) [RHS<=9]` | #1053, #1097 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1091 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1057 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #1061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1058 `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | #1059, #1092 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1060 `phone <- (addr<=8, class<=7, name<=15, type<=8) [RHS<=9]` | #1095 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1067, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1105 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1084, #1087 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1116, #1158 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1089 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1099 `phone <- (addr<=12, city<=9, class<=3, name<=14, type<=8) [RHS<=9]` | #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1106 `phone <- (addr<=15, city<=4, class<=2, name<=15) [RHS<=9]` | #1110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1161 `phone <- (class<=15, name<=3) [RHS<=9]` | #1146 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1168 `phone <- (addr<=14, city<=9, name<=3, type<=5) [RHS<=9]` | #1170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1172 `phone <- (addr<=8, city<=9, name<=5, type<=10) [RHS<=9]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187, #1361, #1363 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1189, #1191, #1369 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1190, #1196 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1289 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1367 `phone <- (addr<=13, class<=1, type<=4) [RHS<=8]` | #1194 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1199 `phone <- (addr<=10, class<=2, name<=13, type<=5) [RHS<=8]` | #1204, #1219, #1225, #1244, #1247 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 8 | #1200 `phone <- (addr<=8, class<=2, name<=14, type<=7) [RHS<=8]` | #1233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1206, #1227, #1229, #1239, #1328 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1203 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #1230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1205 `phone <- (addr<=13, class<=1, name<=12, type<=4) [RHS<=8]` | #1226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1292, #1330 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1209 `phone <- (addr<=9, class<=13, name<=14, type<=3) [RHS<=8]` | #1245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1214 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #1319 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1234 `phone <- (addr<=9, class<=15, name<=7, type<=7) [RHS<=8]` | #1217, #1246, #1313, #1325 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1222 `phone <- (addr<=13, class<=1, name<=9, type<=7) [RHS<=8]` | #1281, #1307 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1327 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1228, #1398, #1404 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1231, #1248, #1339, #1348, #1354 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1390 `phone <- (addr<=9, class<=5, name<=6) [RHS<=8]` | #1232, #1312 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1235 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #1314, #1317 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1250 `phone <- (city<=6, name<=4, type<=2) [RHS<=8]` | #1255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1251 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #1400, #1405, #1408 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1372 `phone <- (city<=6, name<=2) [RHS<=8]` | #1252, #1253, #1254, #1265, #1266, #1269, #1272, #1374, #1410, #1415 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1259 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #1260, #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1261 `phone <- (city<=8, class<=15, name<=3) [RHS<=8]` | #1267, #1379, #1381 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1373 `phone <- (city<=4, name<=3) [RHS<=8]` | #1264, #1268 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1290 `phone <- (addr<=13, city<=4, class<=1, name<=15, type<=9) [RHS<=8]` | #1274, #1333, #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1277 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #1275, #1296, #1309, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1276 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #1280, #1297, #1324 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1301 `phone <- (addr<=9, city<=4, class<=13, name<=15, type<=5) [RHS<=8]` | #1278, #1326 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1283 `phone <- (addr<=13, city<=10, class<=1, name<=12, type<=7) [RHS<=8]` | #1284, #1306, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1302 `phone <- (addr<=13, city<=7, class<=3, name<=8, type<=10) [RHS<=8]` | #1287, #1320 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1288 `phone <- (addr<=10, city<=8, class<=3, name<=14, type<=8) [RHS<=8]` | #1323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1294 `phone <- (addr<=9, city<=11, class<=15, name<=13, type<=4) [RHS<=8]` | #1291, #1293, #1295, #1329 | sbilanciata × 4 |
| RHS=phone, soglia 8 | #1298 `phone <- (addr<=12, city<=8, class<=3, name<=13, type<=6) [RHS<=8]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1303 `phone <- (addr<=11, city<=4, class<=3, name<=12, type<=9) [RHS<=8]` | #1322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1305 `phone <- (addr<=12, city<=4, class<=2, name<=12, type<=9) [RHS<=8]` | #1304, #1336, #1337 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1342, #1351 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1380 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #1343, #1382 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1357 `phone <- (addr<=1, name<=12) [RHS<=8]` | #1370, #1378 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1395 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1387 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1386 `phone <- (addr<=5, class<=7, name<=14) [RHS<=8]` | #1388, #1389 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1417 `phone <- (city<=7, class<=1, name<=6, type<=8) [RHS<=8]` | #1419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1418 `phone <- (city<=8, class<=15, name<=4, type<=7) [RHS<=8]` | #1421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1435, #1436, #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 7 | #1428 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #1429, #1432, #1539 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1433 `phone <- (city<=6, class<=15, name<=4, type<=5) [RHS<=7]` | #1434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1546, #1552 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1567 `phone <- (addr<=2, class<=2) [RHS<=7]` | #1441, #1561, #1572 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1446, #1449, #1450, #1454, #1493, #1496, #1497, #1502, #1504, #1514, #1515, #1537 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 7 | #1447 `phone <- (addr<=11, class<=1, name<=14, type<=4) [RHS<=7]` | #1452, #1453, #1492, #1494, #1501, #1523, #1524 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1457 `phone <- (addr<=5, class<=15, name<=8, type<=4) [RHS<=7]` | #1508, #1510 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1459 `phone <- (addr<=6, class<=12, name<=13, type<=2) [RHS<=7]` | #1467, #1519, #1530, #1531 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1516 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1578 `phone <- (class<=15, name<=2) [RHS<=7]` | #1481 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1564 `phone <- (city<=6, name<=1) [RHS<=7]` | #1484, #1565, #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1485 `phone <- (city<=7, class<=15, name<=3) [RHS<=7]` | #1542, #1543, #1544, #1548 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #1486 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #1541 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1487 `phone <- (city<=8, class<=5, name<=3) [RHS<=7]` | #1549 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1489 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #1490, #1491 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1498 `phone <- (addr<=15, city<=8, class<=3, name<=7, type<=4) [RHS<=7]` | #1499, #1536 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1511 `phone <- (addr<=5, city<=4, class<=8, name<=8, type<=7) [RHS<=7]` | #1526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1571, #1573 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1556 `phone <- (addr<=0, name<=12) [RHS<=7]` | #1568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1569 `phone <- (addr<=9, class<=15, name<=3) [RHS<=7]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1584 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #1585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1631 `phone <- (city<=4, name<=1) [RHS<=6]` | #1605, #1606, #1607 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1626 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1613, #1627 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1635 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1633, #1634 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1689 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1642, #1691 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1679 `phone <- (class<=15, name<=2, type<=10) [RHS<=5]` | #1665, #1667, #1683, #1690, #1692, #1694 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1682, #1688 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1686 `phone <- (addr<=0, class<=11, type<=10) [RHS<=5]` | #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1699, #1700, #1702, #1704, #1717, #1719, #1723 | condizione ridondante × 7 |
| RHS=phone, soglia 4 | #1713 `phone <- (addr<=0, class<=10, type<=10) [RHS<=4]` | #1703 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1714 `phone <- (city<=4, name<=0) [RHS<=4]` | #1705, #1706, #1707 | condizione ridondante × 3 |
| RHS=phone, soglia 4 | #1708 `phone <- (class<=0, type<=10) [RHS<=4]` | #1710, #1711, #1712, #1720, #1721 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1718, #1722 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1724 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1726 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1754 `phone <- (addr<=0, class<=1, type<=9) [RHS<=2]` | #1730, #1731, #1733, #1734, #1737 | condizione ridondante × 5 |
| RHS=phone, soglia 2 | #1746 `phone <- (class<=0, type<=9) [RHS<=2]` | #1732, #1736, #1741, #1747, #1749, #1751, #1755, #1756, #1757, #1759 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1742 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1760, #1761, #1762 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1764, #1769, #1772, #1775, #1781, #1784, #1785 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #1765 `phone <- (addr<=0, city<=4, class<=1, type<=9) [RHS<=1]` | #1770, #1771, #1773, #1774, #1776 | condizione ridondante × 5 |
| RHS=type, soglia 14 | #1831 `type <- (city<=4, class<=15, name<=8, phone<=3) [RHS<=14]` | #1797, #1798, #1799, #1833 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1804 `type <- (city<=4, class<=1, name<=4) [RHS<=14]` | #1812, #1823 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=type, soglia 14 | #1815 `type <- (addr<=7, city<=4, class<=15, name<=5) [RHS<=14]` | #1816, #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1830 `type <- (city<=4, class<=15, name<=5, phone<=4) [RHS<=14]` | #1834, #1835, #1836 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=type, soglia 14 | #1843 `type <- (addr<=8, city<=4, name<=6, phone<=4) [RHS<=14]` | #1845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 11 | #1852 `class <- (addr<=3, name<=9, phone<=4, type<=4) [RHS<=11]` | #1851, #1853 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1865 `class <- (name<=15, phone<=1, type<=2) [RHS<=1]` | #1869, #1873, #1875, #1876, #1877, #1879 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1866 `class <- (name<=3, phone<=3, type<=10) [RHS<=1]` | #1878, #1884 | condizione ridondante × 2 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1867, #1880, #1881, #1882, #1883 | condizione ridondante × 5 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1885, #1886, #1887, #1888, #1889, #1912, #1913, #1914, #1915, #1917, #1918, #1919, #1926 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1895, #1898, #1899, #1902, #1903, #1921, #1922, #1934, #1935, #1936, #1937, #1938, #1939, #1942, #1943, #1944, #1945 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1891 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1892, #1897, #1904, #1905, #1906, #1909, #1920, #1923, #1924, #1925, #1927, #1928, #1929, #1930, #1931, #1932, #1933, #1946, #1947, #1950, #1951, #1952, #1953, #1954, #1959, #1960 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #1958 `class <- (addr<=15, city<=4, name<=2, type<=9) [RHS<=0]` | #1900, #1907 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #1940 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1901, #1910, #1941, #1948, #1949, #1955, #1956, #1957 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 16695 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 10817 |

Copertura: Cov(A→B) = 64.09%, Cov(B→A) = 99.95%; il minimo è 64.09%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1284 regole riduce il termine quadratico di circa **2.3 volte** ((1961/1284)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 408 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_52_5/soglia_15/rfd_potate_restaurant_52_5_soglia_15.csv`
