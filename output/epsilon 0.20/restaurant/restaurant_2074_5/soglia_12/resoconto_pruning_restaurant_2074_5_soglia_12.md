# Potatura semantica delle RFD — restaurant_2074_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_2074_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 724 |
| RFD rimosse | 538 |
| Riduzione | 42.6% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 724 |
| Cluster con più di una RFD | 150 |
| Cluster da una sola RFD | 574 |
| RFD con donor set vuoto (non fuse) | 288 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.04x |

## Lettura del risultato

La riduzione è 42.6% (538 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 150 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=city, soglia RHS=12. Cluster di 4 regole; rappresentante scelta: #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 69 | `city <- (addr<=11, name<=9, phone<=10, type<=1) [RHS<=12]` | 4 | 10 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 116 | `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | 3 | 71 | 0.2000 | 0.0000 | **rappresentante** |

La regola #69 ha 4 attributi LHS contro 3 di #116, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=10. Cluster di 3 regole; rappresentante scelta: #603 `phone <- (addr<=10, city<=6, name<=11, type<=5) [RHS<=10]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 602 | `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | 4 | 25 | 0.3600 | 0.1600 | sbilanciata (somma distanze 0.3600 contro 0.3267) |
| 603 | `phone <- (addr<=10, city<=6, name<=11, type<=5) [RHS<=10]` | 4 | 24 | 0.3267 | 0.0000 | **rappresentante** |
| 614 | `phone <- (addr<=6, city<=9, name<=11, type<=5) [RHS<=10]` | 4 | 20 | 0.3667 | 0.1667 | sbilanciata (somma distanze 0.3667 contro 0.3267) |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #603 ha la somma di distanze minima (0.3267). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #614 (0.3667). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #9 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #77 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #38 `city <- (addr<=8, class<=2, name<=10) [RHS<=12]` | #13 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #35 `city <- (addr<=9, class<=12, name<=7) [RHS<=12]` | #19 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #31 `city <- (addr<=6, name<=7) [RHS<=12]` | #63 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #47 `city <- (class<=12, name<=5, phone<=7) [RHS<=12]` | #121 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #51 `city <- (addr<=9, phone<=4) [RHS<=12]` | #101 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #58 `city <- (addr<=12, name<=10, phone<=7, type<=1) [RHS<=12]` | #72 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #59 `city <- (addr<=12, name<=12, phone<=6, type<=1) [RHS<=12]` | #71 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #114 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #60, #78 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #115 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #68 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #69, #74, #75 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #127, #132, #134, #135, #136, #137, #138, #140, #141, #199, #203, #207, #208 | condizione ridondante × 13 |
| RHS=city, soglia 11 | #201 `city <- (class<=3, name<=6, type<=7) [RHS<=11]` | #202, #269, #273 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #222 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #239, #249 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #227, #233, #248, #251 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #228 `city <- (addr<=5, name<=6, type<=9) [RHS<=11]` | #241, #242 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #244 `city <- (addr<=12, name<=10, phone<=4, type<=5) [RHS<=11]` | #250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #254 `city <- (addr<=9, name<=10, phone<=4, type<=9) [RHS<=11]` | #261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #280, #284, #286, #287, #288, #289, #290, #291, #292, #295, #322, #323, #324, #325, #327, #328, #329 | condizione ridondante × 17 |
| RHS=city, soglia 10 | #339 `city <- (addr<=2, name<=12, type<=6) [RHS<=10]` | #354 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #345, #360 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #342 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #357, #361 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #358, #363 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #344 `city <- (addr<=5, name<=6, type<=6) [RHS<=10]` | #362 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #352 `city <- (addr<=6, name<=7, phone<=6, type<=6) [RHS<=10]` | #364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #392 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #405, #408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #446 `city <- (class<=12, name<=1, type<=6) [RHS<=5]` | #461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #468, #472 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #463 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #470 | condizione ridondante × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #491 `phone <- (city<=7, class<=12) [RHS<=11]` | #501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #511 `phone <- (addr<=10, type<=4) [RHS<=11]` | #502 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #541 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #543 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #610 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #549 `phone <- (addr<=9, city<=7, name<=7) [RHS<=10]` | #613 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #554 `phone <- (class<=3, type<=4) [RHS<=10]` | #574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #580 `phone <- (addr<=7, name<=8, type<=5) [RHS<=10]` | #595 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #581 `phone <- (addr<=9, name<=8, type<=2) [RHS<=10]` | #596, #617 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #582 `phone <- (addr<=11, name<=5, type<=8) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #603 `phone <- (addr<=10, city<=6, name<=11, type<=5) [RHS<=10]` | #602, #614 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #645 `phone <- (city<=6, name<=3, type<=11) [RHS<=9]` | #618, #631, #651 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #619, #689 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #690 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #620 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #691 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #621, #623 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #622, #637, #664 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #626 `phone <- (addr<=12, city<=4, class<=2) [RHS<=9]` | #624, #625, #635 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #665, #673, #684, #685 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #632, #633, #655 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #634 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #697 `phone <- (city<=8, name<=1) [RHS<=9]` | #636 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #656 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #638, #721 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #639 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #640, #662 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #647 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #641, #642, #643, #649, #666, #667, #668, #671 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #661, #663, #714 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #648 `phone <- (city<=7, name<=3, type<=5) [RHS<=9]` | #652, #682, #718 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #657 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #658, #720 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #659 `phone <- (addr<=2, city<=8, name<=12) [RHS<=9]` | #670, #686 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #660 `phone <- (addr<=9, city<=5, name<=5) [RHS<=9]` | #716, #723 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #676 `phone <- (name<=1, type<=9) [RHS<=9]` | #672, #713 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #680 `phone <- (class<=12, name<=4, type<=10) [RHS<=9]` | #702, #719 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #681 `phone <- (class<=3, name<=5, type<=6) [RHS<=9]` | #715 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #683 `phone <- (class<=2, name<=11, type<=6) [RHS<=9]` | #722 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #694 `phone <- (addr<=7, class<=7, type<=9) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #698 `phone <- (addr<=7, class<=2) [RHS<=9]` | #724 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #705 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #710 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #717 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #726, #745, #746, #747, #751, #755, #757, #804, #806, #808, #814, #878 | condizione ridondante × 12 |
| RHS=phone, soglia 8 | #763 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #727, #728, #729, #730, #731, #734, #735, #737, #738, #739, #740, #743, #744, #748, #749, #752, #756, #758, #760, #764, #765, #766, #771, #816, #863 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 8 | #732 `phone <- (addr<=12, city<=4, class<=1, type<=8) [RHS<=8]` | #733, #782, #788, #789, #791, #792, #793, #794, #796, #802, #812 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #761 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #741, #742, #768, #772, #773, #817, #869 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #750, #787, #805, #807, #810, #871 | condizione ridondante × 6 |
| RHS=phone, soglia 8 | #762 `phone <- (city<=6, name<=4, type<=2) [RHS<=8]` | #753, #754, #759, #770, #783, #785, #790, #797, #799, #801, #809, #813, #876 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #831 `phone <- (addr<=1, type<=7) [RHS<=8]` | #774, #784, #786, #795, #798, #800, #803, #811, #815, #872 | condizione ridondante × 10 |
| RHS=phone, soglia 8 | #775 `phone <- (addr<=2, city<=11, name<=9) [RHS<=8]` | #818, #842 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #819, #843 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #848 `phone <- (addr<=4, class<=2) [RHS<=8]` | #777, #820 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #778 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #821, #854 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #779 `phone <- (addr<=11, city<=8, name<=3) [RHS<=8]` | #822, #851 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #836 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #823, #841, #858, #860, #862, #870 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #852 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #824, #882 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #825 `phone <- (addr<=9, city<=4, class<=12, name<=7) [RHS<=8]` | #883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #827, #840, #865, #874 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #838 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #828, #844, #866, #875 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #839 `phone <- (addr<=12, class<=1, type<=4) [RHS<=8]` | #829, #864, #873 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #845, #847 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #867 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #857 `phone <- (addr<=2, name<=9, type<=7) [RHS<=8]` | #877, #881 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #868, #880 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #861 `phone <- (addr<=2, name<=12, type<=5) [RHS<=8]` | #879, #884 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #885, #886, #887, #888, #889, #891, #892, #893, #894, #895, #896, #897, #898, #899, #902, #905, #908, #911, #914, #917, #920, #923, #926, #929, #939, #945, #953, #960, #967, #990, #1007 | condizione ridondante × 31 |
| RHS=phone, soglia 7 | #937 `phone <- (addr<=3, city<=4, name<=5) [RHS<=7]` | #890, #946, #949, #958, #963 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #900 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #903, #906, #909, #912, #915, #918, #921, #924, #927, #930, #932, #933, #934, #941, #948, #955, #962, #969, #978, #988, #1000 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=phone, soglia 7 | #901 `phone <- (addr<=2, city<=4, class<=12) [RHS<=7]` | #904, #907, #910, #913, #916, #919, #922, #925, #928, #931, #940, #947, #954, #961, #968, #986 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #981 `phone <- (addr<=0, type<=7) [RHS<=7]` | #935, #942, #950, #956, #964, #970, #1004 | condizione ridondante × 7 |
| RHS=phone, soglia 7 | #992 `phone <- (city<=4, name<=2) [RHS<=7]` | #936, #938, #943, #944, #951, #952, #957, #959, #965, #966, #971, #973, #979, #987, #989 | condizione ridondante × 15 |
| RHS=phone, soglia 7 | #985 `phone <- (addr<=2, class<=12, type<=12) [RHS<=7]` | #972 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #974 `phone <- (addr<=12, city<=4, class<=12, name<=4) [RHS<=7]` | #977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #975 `phone <- (addr<=3, city<=4, class<=12, name<=11) [RHS<=7]` | #976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #996, #997, #999 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #984 `phone <- (addr<=0, name<=12) [RHS<=7]` | #1005 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #991 `phone <- (city<=6, name<=1) [RHS<=7]` | #993, #994 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #995 `phone <- (addr<=1, class<=12) [RHS<=7]` | #1008 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1009 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #1011, #1013, #1015, #1017, #1019, #1021, #1023, #1025, #1029, #1032, #1035, #1038, #1041, #1047, #1053 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1010 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1012, #1014, #1016, #1018, #1020, #1022, #1024, #1026, #1030, #1033, #1036, #1039, #1042, #1044, #1052 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1027, #1028, #1031, #1034, #1037, #1040, #1043, #1051 | condizione ridondante × 8 |
| RHS=phone, soglia 6 | #1048 `phone <- (city<=4, name<=1) [RHS<=6]` | #1046 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1054, #1055, #1056, #1058, #1059, #1060, #1061, #1062, #1063, #1064, #1065, #1066, #1067, #1068, #1069, #1070, #1071, #1072, #1073, #1074, #1075, #1076, #1077, #1078, #1079, #1080, #1082, #1084, #1091, #1092, #1099 | condizione ridondante × 31 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1057, #1081, #1083, #1085, #1089, #1095, #1102 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1086 `phone <- (class<=12, name<=2, type<=10) [RHS<=5]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1093 `phone <- (addr<=0, class<=11, type<=10) [RHS<=5]` | #1103 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1096 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1098 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1105, #1106, #1108, #1110, #1119 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1117 `phone <- (city<=4, name<=0) [RHS<=4]` | #1107, #1109 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1113, #1115, #1125 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1112 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1120, #1121, #1122, #1123, #1124 | condizione ridondante × 5 |
| RHS=phone, soglia 4 | #1114 `phone <- (addr<=9, name<=2) [RHS<=4]` | #1126 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1116 `phone <- (addr<=0, class<=10, type<=10) [RHS<=4]` | #1127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1130, #1131, #1132, #1133, #1134, #1135, #1136, #1137, #1138, #1139, #1140, #1142, #1143, #1145, #1146, #1147, #1148, #1149, #1150, #1151, #1152 | condizione ridondante × 21 |
| RHS=phone, soglia 2 | #1144 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1153 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1154, #1155, #1156, #1157, #1159, #1160, #1161, #1162, #1163, #1164, #1165, #1166, #1167, #1168, #1169, #1170, #1171 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1205 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1228 `class <- (addr<=3, name<=3) [RHS<=0]` | #1206 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1227 `class <- (addr<=9, name<=2) [RHS<=0]` | #1207 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1222, #1223, #1224 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 488 | `phone <- (addr<=12) [RHS<=12]` | 41000 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 85808 |

Copertura: Cov(A→B) = 48.19%, Cov(B→A) = 23.03%; il minimo è 23.03%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 724 regole riduce il termine quadratico di circa **3.0 volte** ((1262/724)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 288 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_5/soglia_12/rfd_potate_restaurant_2074_5_soglia_12.csv`
