# Potatura semantica delle RFD — restaurant_2074_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_2074_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1579 |
| RFD rimosse | 382 |
| Riduzione | 19.5% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1579 |
| Cluster con più di una RFD | 203 |
| Cluster da una sola RFD | 1376 |
| RFD con donor set vuoto (non fuse) | 833 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.54x |

## Lettura del risultato

La riduzione è 19.5% (382 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 203 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=city, soglia RHS=12. Cluster di 4 regole; rappresentante scelta: #320 `city <- (addr<=15, phone<=5, type<=3) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 269 | `city <- (addr<=15, name<=15, phone<=5, type<=3) [RHS<=12]` | 4 | 10 | 0.3000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 320 | `city <- (addr<=15, phone<=5, type<=3) [RHS<=12]` | 3 | 10 | 0.3000 | 0.0000 | **rappresentante** |

La regola #269 ha 4 attributi LHS contro 3 di #320, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #1918 `class <- (addr<=9, name<=2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1917 | `class <- (addr<=13, name<=1) [RHS<=0]` | 2 | 33 | 0.3409 | 0.0303 | sbilanciata (somma distanze 0.3409 contro 0.0606) |
| 1918 | `class <- (addr<=9, name<=2) [RHS<=0]` | 2 | 33 | 0.0606 | 0.0000 | **rappresentante** |
| 1919 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 32 | 0.0909 | 0.0303 | sbilanciata (somma distanze 0.0909 contro 0.0606) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1918 ha la somma di distanze minima (0.0606). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1917 (0.3409). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #20 `city <- (class<=8, type<=5) [RHS<=15]` | #5 | condizione ridondante × 1 |
| RHS=city, soglia 15 | #19 `city <- (class<=3, type<=7) [RHS<=15]` | #6 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #43 `city <- (addr<=15, class<=15, type<=1) [RHS<=14]` | #32 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #71 `city <- (addr<=15, class<=15, name<=15, type<=1) [RHS<=13]` | #134 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #77 `city <- (addr<=15, class<=7, name<=15, phone<=7) [RHS<=13]` | #79 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #149 `city <- (addr<=14, phone<=7, type<=1) [RHS<=13]` | #81 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #89 `city <- (class<=15, name<=8, type<=3) [RHS<=13]` | #90 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #92 `city <- (class<=3, name<=9, type<=8) [RHS<=13]` | #95 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #100 `city <- (addr<=15, class<=10, type<=1) [RHS<=13]` | #102, #103, #127, #128, #132 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 13 | #101 `city <- (addr<=15, class<=2, type<=6) [RHS<=13]` | #130 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #113 `city <- (class<=14, name<=8, phone<=6) [RHS<=13]` | #114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162, #164 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #118 `city <- (class<=6, name<=9, phone<=7) [RHS<=13]` | #163 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #166 `city <- (addr<=14, name<=6, phone<=5) [RHS<=12]` | #190, #217 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #171 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #264 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #172 `city <- (addr<=15, name<=5, phone<=5) [RHS<=12]` | #216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #173 `city <- (addr<=15, class<=8, name<=7, type<=5) [RHS<=12]` | #178, #179, #183 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 12 | #180 `city <- (addr<=12, class<=15, name<=7, type<=5) [RHS<=12]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197, #238, #255, #278, #281 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=city, soglia 12 | #220 `city <- (addr<=8, class<=1, name<=15) [RHS<=12]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #191, #193, #199 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #207 `city <- (class<=2, name<=6) [RHS<=12]` | #227, #228, #229 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #209 `city <- (class<=15, name<=5, type<=5) [RHS<=12]` | #210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #218 `city <- (addr<=12, class<=15, name<=6) [RHS<=12]` | #313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #226 `city <- (addr<=6, class<=10) [RHS<=12]` | #307 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #274 `city <- (phone<=2) [RHS<=12]` | #230, #231, #275 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #243, #251 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #320 `city <- (addr<=15, phone<=5, type<=3) [RHS<=12]` | #250, #253, #269 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #256 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #257, #262 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #315 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #268 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #283 `city <- (name<=6, phone<=4) [RHS<=12]` | #303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #312 `city <- (addr<=14, class<=12, phone<=5) [RHS<=12]` | #309, #311 | sbilanciata × 2 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #355, #374 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #340 `city <- (addr<=10, class<=15, name<=10, type<=4) [RHS<=11]` | #342, #344 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #349 `city <- (addr<=15, class<=3, name<=7, type<=7) [RHS<=11]` | #358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #352, #353, #356, #357, #359, #373, #375 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #360, #367, #477 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #377 `city <- (name<=6, phone<=4, type<=9) [RHS<=11]` | #379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #380 `city <- (name<=12, phone<=3, type<=9) [RHS<=11]` | #507 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #391 `city <- (addr<=8, class<=15, phone<=6, type<=9) [RHS<=11]` | #400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #474 `city <- (addr<=12, class<=3, type<=2) [RHS<=11]` | #392, #394, #398, #405, #407, #416, #435, #436, #438, #450, #456, #459 | condizione ridondante × 12 |
| RHS=city, soglia 11 | #478 `city <- (addr<=9, class<=6, type<=3) [RHS<=11]` | #396 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #480 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #397 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #463 `city <- (class<=15, name<=5, type<=4) [RHS<=11]` | #465, #466, #467 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 11 | #484 `city <- (addr<=9, phone<=4, type<=3) [RHS<=11]` | #506, #510, #513, #517, #519, #525, #529, #533, #537, #538 | condizione ridondante × 10 |
| RHS=city, soglia 11 | #485 `city <- (addr<=12, phone<=3, type<=9) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #487, #540 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #505 `city <- (addr<=15, name<=7, phone<=4, type<=9) [RHS<=11]` | #508, #515 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #518, #524 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #539 `city <- (addr<=8, name<=12, phone<=5, type<=4) [RHS<=11]` | #541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #611 `city <- (addr<=6, class<=15, type<=3) [RHS<=10]` | #565, #566, #567, #571, #572, #577 | condizione ridondante × 6 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #609 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #574, #575, #613 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #580 `city <- (name<=6, phone<=5, type<=2) [RHS<=10]` | #581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #621 `city <- (addr<=13, name<=2, type<=6) [RHS<=10]` | #625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #624 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #642 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #630 `city <- (addr<=12, name<=7, phone<=5, type<=2) [RHS<=10]` | #633, #635, #643, #645, #646, #651 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=city, soglia 10 | #632 `city <- (addr<=6, name<=12, phone<=6, type<=2) [RHS<=10]` | #650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #658 `city <- (addr<=10, class<=15, name<=7, type<=5) [RHS<=9]` | #668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #662 `city <- (addr<=15, class<=1, name<=10, type<=1) [RHS<=9]` | #663, #667 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #697 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #780 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #698, #718, #735, #767 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #775 `city <- (addr<=6, class<=14, type<=3) [RHS<=5]` | #699, #700, #702, #712 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #784 `city <- (addr<=6, class<=13, type<=4) [RHS<=5]` | #713 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #723 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #787 `city <- (addr<=13, name<=2, type<=5) [RHS<=5]` | #790, #791 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #795 `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | #799, #800, #807, #808, #809 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #842 `phone <- (name<=14, type<=1) [RHS<=11]` | #829 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #846 `phone <- (addr<=13, type<=1) [RHS<=11]` | #839 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #868 `phone <- (addr<=12, city<=13, name<=13, type<=5) [RHS<=11]` | #870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #878 `phone <- (addr<=14, class<=12, name<=12, type<=6) [RHS<=10]` | #879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #881 `phone <- (addr<=14, class<=11, name<=13, type<=6) [RHS<=10]` | #972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #882 `phone <- (addr<=15, class<=8, name<=14, type<=7) [RHS<=10]` | #974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #889 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #983 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #897 `phone <- (addr<=13, city<=5, name<=6) [RHS<=10]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #898 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #996 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #909 `phone <- (name<=1) [RHS<=10]` | #900 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #902 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #906 `phone <- (addr<=9, city<=7, name<=7) [RHS<=10]` | #1008 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #907 `phone <- (addr<=5, city<=7, name<=12) [RHS<=10]` | #1010 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #988 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #916 `phone <- (addr<=11, city<=5, type<=4) [RHS<=10]` | #1012 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #971 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #938 `phone <- (addr<=15, class<=9, type<=6) [RHS<=10]` | #973 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #949 `phone <- (addr<=14, class<=12, name<=9) [RHS<=10]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #959 `phone <- (addr<=15, name<=3, type<=5) [RHS<=10]` | #981 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #977 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #992 `phone <- (addr<=15, city<=5, name<=10, type<=3) [RHS<=10]` | #1015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #993 `phone <- (addr<=15, city<=5, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1129 `phone <- (addr<=9, class<=15, type<=2) [RHS<=9]` | #1021 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1026 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #1028, #1044, #1092 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1036 `phone <- (addr<=7, city<=7, class<=15) [RHS<=9]` | #1027 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1042, #1064 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046, #1053 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #1043 `phone <- (addr<=14, class<=2, name<=9, type<=9) [RHS<=9]` | #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1123 `phone <- (class<=2, name<=11, type<=6) [RHS<=9]` | #1048 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1057, #1096 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1056 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #1095 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1059 `phone <- (addr<=9, class<=7, name<=13, type<=8) [RHS<=9]` | #1062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1063 `phone <- (addr<=9, class<=11, name<=12, type<=5) [RHS<=9]` | #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072, #1075 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1080, #1083 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082, #1175, #1183 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1119 `phone <- (addr<=6, name<=5) [RHS<=9]` | #1084, #1085, #1087, #1167, #1172, #1178 | condizione ridondante × 6 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1086, #1089 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1141 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1152 `phone <- (addr<=6, class<=15, name<=12) [RHS<=9]` | #1091 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1111 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1153 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #1112 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1135 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #1137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1157 `phone <- (addr<=9, name<=3, type<=7) [RHS<=9]` | #1173 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171, #1176, #1179, #1182 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=phone, soglia 9 | #1165 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1168 `phone <- (addr<=14, city<=9, name<=3, type<=5) [RHS<=9]` | #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1177 `phone <- (addr<=15, city<=7, name<=4, type<=5) [RHS<=9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1217, #1234, #1313 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1199 `phone <- (addr<=10, class<=2, name<=13, type<=5) [RHS<=8]` | #1204, #1207, #1219, #1221 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 8 | #1200 `phone <- (addr<=8, class<=2, name<=14, type<=7) [RHS<=8]` | #1211, #1213, #1214, #1215, #1240, #1243 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1201, #1206, #1220, #1225, #1227, #1229, #1239, #1242, #1247 | condizione ridondante × 9 |
| RHS=phone, soglia 8 | #1367 `phone <- (addr<=13, class<=1, type<=4) [RHS<=8]` | #1203, #1205, #1222, #1226, #1230, #1368, #1369 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1209 `phone <- (addr<=9, class<=13, name<=14, type<=3) [RHS<=8]` | #1245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1212 `phone <- (addr<=6, class<=8, name<=14, type<=6) [RHS<=8]` | #1237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1236, #1238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1233 `phone <- (addr<=7, class<=15, name<=7, type<=9) [RHS<=8]` | #1300, #1325, #1345, #1352, #1353 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1373 `phone <- (city<=4, name<=3) [RHS<=8]` | #1251 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1258 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1263 `phone <- (addr<=2, city<=11, name<=9) [RHS<=8]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1264 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #1267, #1268, #1398 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1265, #1266, #1269, #1272, #1374 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1405 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1356 `phone <- (addr<=2, name<=7) [RHS<=8]` | #1341 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1346 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1350 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1393, #1404 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1380 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #1382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1397 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #1412, #1413, #1414 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1400 `phone <- (addr<=15, city<=5, name<=3, type<=9) [RHS<=8]` | #1408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1552 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1567 `phone <- (addr<=2, class<=2) [RHS<=7]` | #1440, #1549, #1550 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1441 `phone <- (addr<=2, city<=4, class<=15) [RHS<=7]` | #1545, #1572 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1446 `phone <- (addr<=14, class<=2, name<=7, type<=5) [RHS<=7]` | #1449, #1450 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1447 `phone <- (addr<=11, class<=1, name<=14, type<=4) [RHS<=7]` | #1451, #1452, #1453, #1469, #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 7 | #1489 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #1573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1575, #1577 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1561 `phone <- (addr<=2, class<=14, type<=13) [RHS<=7]` | #1571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1564 `phone <- (city<=6, name<=1) [RHS<=7]` | #1565, #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1568 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1585 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1626, #1627 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1631 `phone <- (city<=4, name<=1) [RHS<=6]` | #1605, #1606 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1635 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1633 `phone <- (addr<=1, class<=7, name<=15) [RHS<=6]` | #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1682, #1688, #1690 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1689 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1692 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #1694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1706, #1707, #1711, #1714 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1718, #1720, #1721, #1722 | condizione ridondante × 4 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1717 `phone <- (addr<=1, class<=1, name<=15) [RHS<=4]` | #1719, #1723 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 2 | #1755 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1756, #1757, #1758, #1759 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=type, soglia 14 | #1812 `type <- (addr<=7, city<=4, name<=4) [RHS<=14]` | #1828, #1840, #1842, #1844 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1815 `type <- (addr<=7, city<=4, class<=15, name<=5) [RHS<=14]` | #1816, #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1839 `type <- (city<=4, name<=2) [RHS<=14]` | #1841, #1843, #1845 | condizione ridondante × 3 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863, #1872 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #1926 `class <- (city<=6, name<=0) [RHS<=0]` | #1885, #1911, #1912, #1915 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=class, soglia 0 | #1913 `class <- (name<=2, phone<=3) [RHS<=0]` | #1886, #1887, #1914, #1916 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1918 `class <- (addr<=9, name<=2) [RHS<=0]` | #1888, #1889, #1917, #1919 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=class, soglia 0 | #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 822 | `phone <- (addr<=15) [RHS<=12]` | 81244 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 121162 |

Copertura: Cov(A→B) = 68.03%, Cov(B→A) = 45.62%; il minimo è 45.62%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1579 regole riduce il termine quadratico di circa **1.5 volte** ((1961/1579)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 833 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_2/soglia_15/rfd_potate_restaurant_2074_2_soglia_15.csv`
