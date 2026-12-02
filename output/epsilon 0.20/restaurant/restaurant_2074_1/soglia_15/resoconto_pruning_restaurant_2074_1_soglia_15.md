# Potatura semantica delle RFD — restaurant_2074_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_2074_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1392 |
| RFD rimosse | 569 |
| Riduzione | 29.0% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1392 |
| Cluster con più di una RFD | 235 |
| Cluster da una sola RFD | 1157 |
| RFD con donor set vuoto (non fuse) | 619 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.98x |

## Lettura del risultato

La riduzione è 29.0% (569 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 235 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=city, soglia RHS=12. Cluster di 3 regole; rappresentante scelta: #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 257 | `city <- (addr<=11, name<=9, phone<=10, type<=1) [RHS<=12]` | 4 | 14 | 0.1333 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 332 | `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | 3 | 102 | 0.1333 | 0.0000 | **rappresentante** |

La regola #257 ha 4 attributi LHS contro 3 di #332, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=8. Cluster di 7 regole; rappresentante scelta: #1398 `phone <- (addr<=7, name<=3, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1264 | `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | 3 | 7 | 0.1429 | 0.0000 | sbilanciata (somma distanze 0.1429 contro 0.0000) |
| 1267 | `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | 3 | 6 | 0.2857 | 0.0000 | sbilanciata (somma distanze 0.2857 contro 0.0000) |
| 1398 | `phone <- (addr<=7, name<=3, type<=9) [RHS<=8]` | 3 | 11 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1398 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1267 (0.2857). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 13 | #141 `city <- (addr<=14, class<=2, phone<=8) [RHS<=13]` | #70 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #101 `city <- (addr<=15, class<=2, type<=6) [RHS<=13]` | #76 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #77 `city <- (addr<=15, class<=7, name<=15, phone<=7) [RHS<=13]` | #79 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #89 `city <- (class<=15, name<=8, type<=3) [RHS<=13]` | #90 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #130 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #115 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #119 `city <- (class<=15, name<=5, phone<=8) [RHS<=13]` | #157 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #120 `city <- (addr<=8, phone<=8) [RHS<=13]` | #136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #121 `city <- (addr<=9, phone<=6) [RHS<=13]` | #147 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #139 `city <- (addr<=15, class<=14, phone<=6) [RHS<=13]` | #126 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #137 `city <- (addr<=10, class<=14, phone<=7) [RHS<=13]` | #131 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #162 `city <- (class<=7, name<=8, phone<=8, type<=10) [RHS<=13]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #319 `city <- (addr<=15, phone<=4, type<=6) [RHS<=12]` | #168, #252 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #171 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #264 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #173 `city <- (addr<=15, class<=8, name<=7, type<=5) [RHS<=12]` | #177, #180 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #184 `city <- (phone<=3, type<=10) [RHS<=12]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #185 `city <- (addr<=15, class<=4, name<=8, phone<=7) [RHS<=12]` | #202, #205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 12 | #222 `city <- (addr<=8, class<=2, name<=10) [RHS<=12]` | #186, #187 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #189, #220, #306 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #190 `city <- (addr<=15, class<=15, name<=6, phone<=7) [RHS<=12]` | #289 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #191, #193 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203, #279 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 12 | #199 `city <- (addr<=8, class<=15, name<=8, phone<=8) [RHS<=12]` | #204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #275 `city <- (class<=0) [RHS<=12]` | #208 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #214 `city <- (addr<=6, name<=7) [RHS<=12]` | #335 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #225 `city <- (addr<=5, class<=15) [RHS<=12]` | #307 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #230 `city <- (class<=13, name<=5, phone<=7) [RHS<=12]` | #292, #294, #295, #338 | condizione ridondante × 4 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #236 `city <- (addr<=10, name<=9, phone<=8, type<=4) [RHS<=12]` | #261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #241 `city <- (addr<=14, name<=9, phone<=5, type<=12) [RHS<=12]` | #246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #251 `city <- (addr<=14, name<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250, #253, #269 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #257, #262 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #334 `city <- (addr<=12, name<=7, type<=1) [RHS<=12]` | #258 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #325 `city <- (addr<=10, name<=8, type<=4) [RHS<=12]` | #270, #336 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #309 `city <- (addr<=15, class<=8, phone<=5) [RHS<=12]` | #280, #312 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #315 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #330 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #474 `city <- (addr<=12, class<=3, type<=2) [RHS<=11]` | #339, #350, #355, #374, #375 | condizione ridondante × 5 |
| RHS=city, soglia 11 | #340 `city <- (addr<=10, class<=15, name<=10, type<=4) [RHS<=11]` | #349, #356, #359 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #368, #370 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #358 `city <- (addr<=15, class<=2, name<=7, type<=9) [RHS<=11]` | #371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #365 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #376 `city <- (name<=3, phone<=5, type<=9) [RHS<=11]` | #493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #377 `city <- (name<=6, phone<=4, type<=9) [RHS<=11]` | #505, #513 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #380 `city <- (name<=12, phone<=3, type<=9) [RHS<=11]` | #507 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #480 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #386, #388, #389, #391, #399, #400, #406, #420, #457, #458, #488 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #475 `city <- (addr<=6, class<=15, type<=6) [RHS<=11]` | #397 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #402 `city <- (name<=1, type<=9) [RHS<=11]` | #468, #469 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #545 `city <- (class<=14, name<=6, phone<=6, type<=6) [RHS<=11]` | #431, #462, #549, #558 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #470 `city <- (class<=3, name<=6, type<=7) [RHS<=11]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #485 `city <- (addr<=12, phone<=3, type<=9) [RHS<=11]` | #486, #487, #533, #540 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #491 `city <- (addr<=13, name<=2, type<=9) [RHS<=11]` | #492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #494 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #528 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #497 `city <- (addr<=7, name<=3, type<=9) [RHS<=11]` | #509, #510, #516 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #506 `city <- (addr<=12, name<=8, phone<=4, type<=9) [RHS<=11]` | #527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #508 `city <- (addr<=15, name<=8, phone<=4, type<=7) [RHS<=11]` | #515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #511 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #521, #522, #523 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #517 `city <- (addr<=12, name<=8, phone<=5, type<=2) [RHS<=11]` | #518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #519 `city <- (addr<=15, name<=13, phone<=4, type<=2) [RHS<=11]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #562 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #564, #566, #572, #573 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=city, soglia 10 | #580 `city <- (name<=6, phone<=5, type<=2) [RHS<=10]` | #645 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #584 `city <- (name<=6, phone<=4, type<=6) [RHS<=10]` | #636 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #616 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #634, #640 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #617 `city <- (addr<=2, phone<=5, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #625 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #629 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #627 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #647 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #632 `city <- (addr<=6, name<=12, phone<=6, type<=2) [RHS<=10]` | #650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #658 `city <- (addr<=10, class<=15, name<=7, type<=5) [RHS<=9]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #669 `city <- (name<=12, phone<=3, type<=1) [RHS<=9]` | #683 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #673 `city <- (addr<=5, phone<=5, type<=4) [RHS<=9]` | #681 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #679 `city <- (addr<=3, name<=12, type<=4) [RHS<=9]` | #682, #684, #685 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #696, #699, #705, #708, #714, #717 | condizione ridondante × 6 |
| RHS=city, soglia 5 | #780 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #697, #698, #718 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #723 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #727, #810 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #786 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #804 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #805 `city <- (addr<=13, name<=8, phone<=3, type<=5) [RHS<=5]` | #806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #847 `phone <- (addr<=10, type<=4) [RHS<=11]` | #838 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #846 `phone <- (addr<=13, type<=1) [RHS<=11]` | #839 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #860 `phone <- (addr<=10, name<=13, type<=10) [RHS<=11]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #924 `phone <- (class<=5, name<=14, type<=4) [RHS<=10]` | #873, #874, #926 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #878 `phone <- (addr<=14, class<=12, name<=12, type<=6) [RHS<=10]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #889 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #983 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #891 `phone <- (addr<=8, city<=9, name<=8) [RHS<=10]` | #890, #979 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #897 `phone <- (addr<=13, city<=5, name<=6) [RHS<=10]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #901 `phone <- (addr<=13, city<=7, name<=5) [RHS<=10]` | #1004 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #902 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #914, #916 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #981 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #939, #971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #972 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #973 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #986 `phone <- (addr<=10, city<=6, name<=11, type<=5) [RHS<=10]` | #1009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1007 `phone <- (addr<=13, city<=6, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1011 `phone <- (addr<=9, city<=7, name<=15, type<=4) [RHS<=10]` | #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1033 `phone <- (addr<=12, city<=4, class<=2) [RHS<=9]` | #1017, #1020, #1023, #1127 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1034 `phone <- (addr<=15, city<=4, class<=1) [RHS<=9]` | #1018, #1024, #1124 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1019, #1025, #1030, #1031, #1125, #1137 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=phone, soglia 9 | #1126 `phone <- (addr<=12, class<=3, type<=4) [RHS<=9]` | #1022, #1029, #1139 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1026, #1032, #1039 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1035 `phone <- (addr<=6, city<=9, class<=15) [RHS<=9]` | #1027, #1133 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1134 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #1028 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1090, #1107 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1108 `phone <- (addr<=11, city<=7, class<=3, name<=11) [RHS<=9]` | #1041, #1045, #1091, #1102 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1055, #1097, #1103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1148 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #1043 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1046 `phone <- (addr<=11, class<=3, name<=12, type<=8) [RHS<=9]` | #1062, #1092 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1052, #1106 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1093 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1049 `phone <- (addr<=9, class<=15, name<=14, type<=4) [RHS<=9]` | #1051, #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1050 `phone <- (addr<=8, class<=15, name<=15, type<=4) [RHS<=9]` | #1094 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1053 `phone <- (addr<=12, class<=2, name<=14, type<=8) [RHS<=9]` | #1163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1056 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #1058, #1099, #1101 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1061 `phone <- (addr<=9, class<=7, name<=14, type<=7) [RHS<=9]` | #1057, #1070, #1100 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1109 `phone <- (addr<=13, city<=4, class<=3, name<=15) [RHS<=9]` | #1059, #1060 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1153 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #1064 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1096 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1105 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076, #1159, #1160, #1165, #1166, #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1116 `phone <- (name<=1, type<=9) [RHS<=9]` | #1075, #1158, #1168, #1170, #1173, #1177 | condizione ridondante × 6 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082, #1175, #1183 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1084 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #1172, #1178 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1141 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1089 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1110 `phone <- (addr<=15, city<=6, class<=2, name<=11) [RHS<=9]` | #1113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1111, #1112 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1135 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #1136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1156 `phone <- (addr<=8, name<=5, type<=5) [RHS<=9]` | #1169, #1174 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1179, #1182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1184 `phone <- (addr<=8, city<=4, class<=5, type<=9) [RHS<=8]` | #1186, #1193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1185, #1187, #1188, #1190, #1195, #1196, #1363 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1189, #1192, #1194 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1191 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1197 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1370 `phone <- (addr<=2, class<=15, type<=13) [RHS<=8]` | #1199, #1200, #1209, #1212, #1213, #1223, #1245, #1396 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1229, #1280, #1294, #1297, #1315, #1328, #1330, #1350 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1203 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #1205, #1226 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1204 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #1210, #1219, #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1207 `phone <- (addr<=9, class<=15, name<=10, type<=4) [RHS<=8]` | #1225, #1247 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1292, #1301, #1326 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1214 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #1273, #1288, #1298, #1303, #1310, #1311, #1316, #1318, #1319, #1323 | condizione ridondante × 10 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1234, #1313, #1325, #1344 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1387 `phone <- (addr<=7, class<=2, name<=14) [RHS<=8]` | #1218, #1236, #1238, #1240 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1221 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #1243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1227 `phone <- (addr<=12, class<=2, name<=15, type<=4) [RHS<=8]` | #1230, #1279 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1233 `phone <- (addr<=7, class<=15, name<=7, type<=9) [RHS<=8]` | #1331 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1237 `phone <- (addr<=5, class<=14, name<=14, type<=6) [RHS<=8]` | #1349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1239 `phone <- (addr<=12, class<=3, name<=13, type<=4) [RHS<=8]` | #1278, #1282, #1296, #1305, #1321, #1329, #1337 | condizione ridondante × 7 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1275, #1302, #1309, #1317, #1322, #1346 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1246 `phone <- (addr<=13, class<=3, name<=8, type<=7) [RHS<=8]` | #1277, #1304, #1314, #1320, #1340 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1249 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #1250, #1392, #1399, #1403, #1412 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1251 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #1254, #1256, #1266, #1272, #1395, #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1374 `phone <- (city<=7, name<=1) [RHS<=8]` | #1252, #1253, #1265, #1269 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1418, #1421, #1424 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1259 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #1339, #1342, #1348, #1354, #1377 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1398 `phone <- (addr<=7, name<=3, type<=9) [RHS<=8]` | #1264, #1267, #1268, #1400, #1405, #1408 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1291 `phone <- (addr<=9, city<=9, class<=15, name<=12, type<=5) [RHS<=8]` | #1293, #1295, #1332 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1410 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1411 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1361 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1404 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1394 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #1401, #1406, #1413 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1397 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #1402, #1407, #1414 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1488 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #1430 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1567 `phone <- (addr<=2, class<=2) [RHS<=7]` | #1439, #1443, #1455, #1458, #1460, #1467, #1474, #1479, #1493, #1506, #1512, #1557, #1562 | condizione ridondante × 13 |
| RHS=phone, soglia 7 | #1568 `phone <- (addr<=1, class<=15) [RHS<=7]` | #1440 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1441 `phone <- (addr<=2, city<=4, class<=15) [RHS<=7]` | #1444, #1456, #1459, #1466, #1473, #1477, #1480, #1503, #1507, #1559, #1563 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1447 `phone <- (addr<=11, class<=1, name<=14, type<=4) [RHS<=7]` | #1452, #1453 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1449 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #1450, #1454 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1468 `phone <- (addr<=3, class<=13, name<=14, type<=5) [RHS<=7]` | #1521 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1475 `phone <- (addr<=3, class<=15, name<=8, type<=5) [RHS<=7]` | #1545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1553 `phone <- (addr<=0, type<=7) [RHS<=7]` | #1483, #1555 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1564 `phone <- (city<=6, name<=1) [RHS<=7]` | #1484, #1566 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1489 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #1490, #1582 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1561 `phone <- (addr<=2, class<=14, type<=13) [RHS<=7]` | #1505, #1516, #1517, #1519, #1526, #1530, #1531, #1532, #1533, #1534, #1537, #1546, #1552, #1580 | condizione ridondante × 14 |
| RHS=phone, soglia 7 | #1572 `phone <- (addr<=2, class<=14, name<=15) [RHS<=7]` | #1513 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1575 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1585 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1589, #1598, #1599, #1619, #1625 | condizione ridondante × 5 |
| RHS=phone, soglia 6 | #1604 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1605, #1606, #1637 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1635 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1633 `phone <- (addr<=1, class<=7, name<=15) [RHS<=6]` | #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1680 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1693 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1682, #1692, #1694 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1695 `phone <- (addr<=0, city<=5, class<=11) [RHS<=5]` | #1689, #1691 | sbilanciata × 2 |
| RHS=phone, soglia 4 | #1705 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1714 `phone <- (city<=4, name<=0) [RHS<=4]` | #1707 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1711, #1718, #1722 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1720, #1721 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1717, #1719, #1724 | condizione ridondante × 3 |
| RHS=phone, soglia 2 | #1749 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1742, #1755, #1756, #1757, #1759, #1760, #1762 | condizione ridondante × 7 |
| RHS=phone, soglia 2 | #1758 `phone <- (addr<=13, name<=2, type<=6) [RHS<=2]` | #1761 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1769, #1784, #1785 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1793, #1806, #1809, #1811, #1824, #1827 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1792 `type <- (addr<=2, city<=4, class<=0) [RHS<=14]` | #1802, #1805, #1808, #1810, #1832 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1807 `type <- (addr<=2, city<=4, class<=15, phone<=1) [RHS<=14]` | #1820, #1838 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1818 `type <- (addr<=9, city<=4, class<=2, name<=9) [RHS<=14]` | #1819, #1822 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 11 | #1852 `class <- (addr<=3, name<=9, phone<=4, type<=4) [RHS<=11]` | #1853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 4 | #1856 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1857 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1858 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1861, #1862 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863, #1865, #1866, #1874, #1875, #1876, #1877, #1878, #1879, #1880, #1881, #1882, #1883, #1884 | condizione ridondante × 14 |
| RHS=class, soglia 0 | #1918 `class <- (addr<=9, name<=2) [RHS<=0]` | #1885, #1886, #1887, #1888, #1889, #1890, #1891, #1892, #1893, #1894, #1895, #1897, #1917, #1919, #1929, #1930, #1931, #1934, #1935, #1936, #1939, #1940, #1941, #1944, #1945, #1946, #1949, #1950, #1951, #1954, #1955, #1956 | condizione ridondante × 30; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1912, #1913, #1914, #1915, #1926 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=class, soglia 0 | #1916 `class <- (addr<=14, city<=4, name<=2) [RHS<=0]` | #1958 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1928, #1932, #1933, #1937, #1938, #1942, #1943, #1947, #1948, #1952, #1953, #1957 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 822 | `phone <- (addr<=15) [RHS<=12]` | 80965 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 120073 |

Copertura: Cov(A→B) = 68.10%, Cov(B→A) = 45.92%; il minimo è 45.92%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1392 regole riduce il termine quadratico di circa **2.0 volte** ((1961/1392)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 619 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_2074_1/soglia_15/rfd_potate_restaurant_2074_1_soglia_15.csv`
