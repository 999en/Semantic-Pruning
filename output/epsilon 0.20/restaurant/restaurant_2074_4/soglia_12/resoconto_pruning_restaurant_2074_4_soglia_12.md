# Potatura semantica delle RFD — restaurant_2074_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_2074_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 875 |
| RFD rimosse | 387 |
| Riduzione | 30.7% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 875 |
| Cluster con più di una RFD | 133 |
| Cluster da una sola RFD | 742 |
| RFD con donor set vuoto (non fuse) | 459 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.08x |

## Lettura del risultato

La riduzione è 30.7% (387 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 133 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=4. Cluster di 4 regole; rappresentante scelta: #1113 `phone <- (addr<=12, name<=1) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1113 | `phone <- (addr<=12, name<=1) [RHS<=4]` | 2 | 29 | 0.1250 | 0.0000 | **rappresentante** |
| 1119 | `phone <- (addr<=12, class<=0) [RHS<=4]` | 2 | 8 | 0.2500 | 0.1250 | sbilanciata (somma distanze 0.2500 contro 0.1250) |
| 1125 | `phone <- (addr<=12, class<=12, name<=2) [RHS<=4]` | 3 | 7 | 0.1250 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1125 ha 3 attributi LHS contro 2 di #1113, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=4. Cluster di 13 regole; rappresentante scelta: #1111 `phone <- (class<=0, type<=10) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1111 | `phone <- (class<=0, type<=10) [RHS<=4]` | 2 | 1 | 0.0000 | 0.0000 | **rappresentante** |
| 1112 | `phone <- (addr<=3, name<=3) [RHS<=4]` | 2 | 27 | 0.6085 | 0.0000 | sbilanciata (somma distanze 0.6085 contro 0.0000) |
| 1114 | `phone <- (addr<=9, name<=2) [RHS<=4]` | 2 | 27 | 0.6085 | 0.0000 | sbilanciata (somma distanze 0.6085 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1111 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #1112 (0.6085). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #6 `city <- (addr<=12, name<=12, phone<=4) [RHS<=12]` | #101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #8 `city <- (addr<=6, name<=8, phone<=6) [RHS<=12]` | #78 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #26 `city <- (class<=3, name<=5, type<=10) [RHS<=12]` | #10, #27, #34 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 12 | #33 `city <- (addr<=12, class<=3, name<=7) [RHS<=12]` | #12, #22, #23 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #13 `city <- (addr<=9, class<=2, name<=12, phone<=7) [RHS<=12]` | #82 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #15 `city <- (addr<=9, class<=12, name<=12, phone<=6) [RHS<=12]` | #17 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #36 `city <- (addr<=8, class<=1, name<=12) [RHS<=12]` | #16, #20 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #35 `city <- (addr<=9, class<=12, name<=7) [RHS<=12]` | #19, #24 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #43 `city <- (class<=11, name<=6, phone<=7) [RHS<=12]` | #48 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #57 `city <- (addr<=10, name<=9, phone<=8, type<=4) [RHS<=12]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #58 `city <- (addr<=12, name<=10, phone<=7, type<=1) [RHS<=12]` | #72 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #69, #75 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #109 `city <- (addr<=10, name<=8, type<=4) [RHS<=12]` | #73 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #97 `city <- (addr<=12, class<=12, phone<=5) [RHS<=12]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #100 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #122, #123, #124, #125, #126, #127, #128, #129, #130, #135, #139, #140, #141, #196, #197, #198, #200, #201, #202, #222 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=city, soglia 11 | #205 `city <- (addr<=12, class<=3, type<=2) [RHS<=11]` | #131 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #132, #151, #167, #174 | condizione ridondante × 4 |
| RHS=city, soglia 11 | #154 `city <- (addr<=12, class<=4, phone<=5, type<=9) [RHS<=11]` | #133, #134, #136, #138, #159, #168, #173, #179 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #156, #171, #186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #142, #148, #149, #150 | condizione ridondante × 4 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158, #160 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #210 `city <- (addr<=5, class<=12, type<=9) [RHS<=11]` | #161, #162, #211 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #164 `city <- (name<=2, type<=5) [RHS<=11]` | #199, #208 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #166 `city <- (addr<=1, type<=9) [RHS<=11]` | #203 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #206 `city <- (addr<=6, class<=12, type<=6) [RHS<=11]` | #209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #212 `city <- (addr<=8, phone<=5, type<=4) [RHS<=11]` | #260 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #221 `city <- (addr<=3, phone<=6, type<=6) [RHS<=11]` | #230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #235, #241, #245, #246, #252 | condizione ridondante × 5 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #226, #227 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #228 `city <- (addr<=5, name<=6, type<=9) [RHS<=11]` | #242 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #232 `city <- (addr<=3, name<=8, type<=7) [RHS<=11]` | #240, #253 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #278, #291, #293, #322, #324, #328 | condizione ridondante × 6 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #279, #280, #281, #282, #283, #284, #285, #286, #287, #288, #289, #290, #292, #294, #295, #341, #343 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #296 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #299, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #326 `city <- (addr<=6, class<=12, type<=5) [RHS<=10]` | #305 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #310 `city <- (addr<=1, type<=6) [RHS<=10]` | #323, #325, #329 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #340 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #354 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #372 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #368 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #369 `city <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=9]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #378 `city <- (addr<=3, name<=12, type<=4) [RHS<=9]` | #381 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #429 `city <- (addr<=1, type<=5) [RHS<=5]` | #390, #392, #393, #395, #399, #401, #403, #405, #408, #445, #446, #448, #449, #451, #452, #453, #462 | condizione ridondante × 17 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #391, #394, #396, #397, #398, #400, #402, #404, #406, #407, #455, #460, #463 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #444 `city <- (class<=12, name<=2, type<=5) [RHS<=5]` | #458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #447 `city <- (addr<=6, class<=12, type<=4) [RHS<=5]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #457 `city <- (addr<=12, name<=2, type<=5) [RHS<=5]` | #461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #513 `phone <- (addr<=10, name<=8) [RHS<=11]` | #498 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #511 `phone <- (addr<=10, type<=4) [RHS<=11]` | #502 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #541 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #543, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #545 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #566 `phone <- (class<=9, name<=12, type<=4) [RHS<=10]` | #599, #611 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #630 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #621, #622, #623, #695 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #625 `phone <- (addr<=12, city<=7, class<=3, type<=8) [RHS<=9]` | #631, #633, #665, #666, #667, #671 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=phone, soglia 9 | #698 `phone <- (addr<=7, class<=2) [RHS<=9]` | #626, #629 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #627 `phone <- (addr<=6, city<=9, class<=12) [RHS<=9]` | #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #634 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #636, #641, #642, #643, #664, #689 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #638 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #637, #639, #661, #662 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #668 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #647 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #651 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #652, #654, #655 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #714, #719, #721 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #656 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #707, #725 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #657 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #658, #660, #716, #720, #723 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #676 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #672 `phone <- (addr<=11, city<=7, class<=3, name<=11) [RHS<=9]` | #673, #674 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #680 `phone <- (class<=12, name<=4, type<=10) [RHS<=9]` | #705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #681 `phone <- (class<=3, name<=5, type<=6) [RHS<=9]` | #702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #703 `phone <- (addr<=9, class<=12, name<=6) [RHS<=9]` | #709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #718, #724 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #737, #739, #840 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #838 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #738, #839 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #836 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #740, #752, #841, #860 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #826 `phone <- (addr<=8, city<=4, class<=12, name<=11) [RHS<=8]` | #742, #744, #786, #817, #818 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 8 | #743 `phone <- (addr<=9, class<=12, name<=12, type<=3) [RHS<=8]` | #816, #819 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #849 `phone <- (addr<=5, class<=12, name<=12) [RHS<=8]` | #746 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #831 `phone <- (addr<=1, type<=7) [RHS<=8]` | #748, #848 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #750, #751, #753, #754, #755, #757, #759 | condizione ridondante × 7 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #758, #760, #795, #797, #801, #809, #815 | condizione ridondante × 7 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #770, #771, #772, #773, #774, #775, #824 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #778, #779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #847 `phone <- (city<=7, name<=1) [RHS<=8]` | #777, #828 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #823 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #855 `phone <- (addr<=6, class<=5, name<=12) [RHS<=8]` | #830 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #851 `phone <- (addr<=12, class<=12, name<=3) [RHS<=8]` | #863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #852, #853, #856 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #864 `phone <- (addr<=12, city<=7, name<=4, type<=2) [RHS<=8]` | #867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #899 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #900, #901, #932, #933, #934, #935, #936, #938, #972, #973, #975, #976, #977, #978, #979, #980 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 2 |
| RHS=phone, soglia 7 | #988 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #902, #903, #906, #908, #909, #910, #911, #912, #918, #925, #927, #928, #929 | condizione ridondante × 13 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #947, #955, #956, #964, #965 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #919 `phone <- (addr<=3, class<=12, name<=12, type<=5) [RHS<=7]` | #920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #921, #997, #999 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #992 `phone <- (city<=4, name<=2) [RHS<=7]` | #974 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #981 `phone <- (addr<=0, type<=7) [RHS<=7]` | #994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #984 `phone <- (addr<=0, name<=12) [RHS<=7]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #985 `phone <- (addr<=2, class<=12, type<=12) [RHS<=7]` | #998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #991 `phone <- (city<=6, name<=1) [RHS<=7]` | #993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1001 `phone <- (addr<=4, name<=4, type<=5) [RHS<=7]` | #1002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1006 `phone <- (class<=0) [RHS<=7]` | #1003 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1009 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #1010, #1027, #1028, #1043, #1044 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1011 `phone <- (addr<=12, class<=3, name<=5, type<=3) [RHS<=6]` | #1014, #1015, #1016, #1018, #1020, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1046, #1049, #1050, #1051 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1057, #1077, #1086, #1089, #1090, #1091, #1093, #1094, #1095 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1060 `phone <- (addr<=10, class<=11, name<=3, type<=4) [RHS<=5]` | #1078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1081 `phone <- (city<=4, class<=12, name<=2) [RHS<=5]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1099 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1096 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1097, #1098, #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1110, #1117, #1127 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1105, #1106, #1108, #1112, #1114, #1115, #1118, #1120, #1121, #1122, #1123, #1124 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=phone, soglia 4 | #1113 `phone <- (addr<=12, name<=1) [RHS<=4]` | #1116, #1119, #1125 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1131, #1132, #1133, #1138, #1142, #1144, #1146, #1148, #1149, #1150, #1151, #1152 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1227 `class <- (addr<=9, name<=2) [RHS<=0]` | #1205, #1206, #1207, #1223, #1224, #1228 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1222, #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1236 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 488 | `phone <- (addr<=12) [RHS<=12]` | 39295 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 83788 |

Copertura: Cov(A→B) = 48.67%, Cov(B→A) = 22.83%; il minimo è 22.83%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 875 regole riduce il termine quadratico di circa **2.1 volte** ((1262/875)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 459 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_4/soglia_12/rfd_potate_restaurant_2074_4_soglia_12.csv`
