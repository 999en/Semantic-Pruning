# Potatura semantica delle RFD — restaurant_104_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_104_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 807 |
| RFD rimosse | 455 |
| Riduzione | 36.1% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 807 |
| Cluster con più di una RFD | 184 |
| Cluster da una sola RFD | 623 |
| RFD con donor set vuoto (non fuse) | 153 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.45x |

## Lettura del risultato

La riduzione è 36.1% (455 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 184 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 644 | `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | 4 | 37 | 0.0000 | 0.0000 | **rappresentante** |
| 664 | `phone <- (addr<=7, city<=9, class<=12, name<=12, type<=9) [RHS<=9]` | 5 | 37 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #664 ha 5 attributi LHS contro 4 di #644, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=8. Cluster di 4 regole; rappresentante scelta: #791 `phone <- (addr<=10, city<=8, class<=3, name<=12, type<=8) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 782 | `phone <- (addr<=9, city<=12, class<=4, name<=12, type<=8) [RHS<=8]` | 5 | 16 | 0.3125 | 0.0625 | sbilanciata (somma distanze 0.3125 contro 0.1875) |
| 791 | `phone <- (addr<=10, city<=8, class<=3, name<=12, type<=8) [RHS<=8]` | 5 | 16 | 0.1875 | 0.0000 | **rappresentante** |
| 803 | `phone <- (addr<=12, city<=8, class<=3, name<=12, type<=6) [RHS<=8]` | 5 | 15 | 0.4375 | 0.1250 | sbilanciata (somma distanze 0.4375 contro 0.1875) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #791 ha la somma di distanze minima (0.1875). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #803 (0.4375). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #25 `city <- (phone<=2) [RHS<=12]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #47 `city <- (class<=12, name<=5, phone<=7) [RHS<=12]` | #121 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #107 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #57 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #58 `city <- (addr<=12, name<=10, phone<=7, type<=1) [RHS<=12]` | #72 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #60 `city <- (addr<=9, name<=8, phone<=7, type<=7) [RHS<=12]` | #68 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #117 `city <- (addr<=12, name<=7, type<=1) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #69 `city <- (addr<=11, name<=9, phone<=10, type<=1) [RHS<=12]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #70 `city <- (addr<=12, name<=8, phone<=10, type<=1) [RHS<=12]` | #73 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #75 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #114 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #78 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #122 `city <- (addr<=12, class<=12, name<=10, type<=3) [RHS<=11]` | #139, #184 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #182, #183 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #126, #128, #129, #176, #177, #178, #202 | condizione ridondante × 7 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #141 `city <- (addr<=8, class<=4, name<=8, type<=9) [RHS<=11]` | #172, #175 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #142 `city <- (name<=3, phone<=5, type<=9) [RHS<=11]` | #148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #145 `city <- (name<=8, phone<=4, type<=3) [RHS<=11]` | #244, #258 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #164 `city <- (name<=2, type<=5) [RHS<=11]` | #150 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #171 `city <- (addr<=12, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #173 `city <- (addr<=11, class<=2, name<=12, phone<=6, type<=9) [RHS<=11]` | #174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #185 `city <- (addr<=9, class<=6, name<=11, phone<=7, type<=5) [RHS<=11]` | #190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #199 `city <- (class<=0, name<=12, type<=9) [RHS<=11]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #226, #227, #229, #248, #249 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=city, soglia 11 | #234 `city <- (addr<=12, name<=4, phone<=5, type<=9) [RHS<=11]` | #239, #251 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #237 `city <- (addr<=12, name<=8, phone<=5, type<=2) [RHS<=11]` | #238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #247 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #252 `city <- (addr<=6, name<=6, phone<=6, type<=9) [RHS<=11]` | #257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #266 `city <- (class<=12, name<=5, phone<=7, type<=9) [RHS<=11]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #279 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #312 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #283, #285, #286, #292, #311, #314, #320 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #300 `city <- (name<=12, phone<=2, type<=6) [RHS<=10]` | #290, #291, #323, #328 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #295 `city <- (addr<=8, class<=4, name<=8, type<=6) [RHS<=10]` | #316 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #301 `city <- (name<=6, phone<=4, type<=6) [RHS<=10]` | #359 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #304 `city <- (addr<=12, class<=2, phone<=5, type<=6) [RHS<=10]` | #303, #308 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #305 `city <- (addr<=7, class<=6, phone<=7, type<=5) [RHS<=10]` | #306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #325 `city <- (addr<=2, class<=12, type<=6) [RHS<=10]` | #333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #335 `city <- (addr<=4, name<=9, type<=5) [RHS<=10]` | #347, #348 | condizione ridondante × 2 |
| RHS=city, soglia 9 | #376 `city <- (addr<=3, phone<=5, type<=5) [RHS<=9]` | #368, #370, #380, #381 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #394, #395, #396, #397, #398, #400, #401, #404, #407, #437, #438, #440, #442, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=city, soglia 5 | #415 `city <- (name<=7, phone<=4, type<=3) [RHS<=5]` | #478 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #418 `city <- (addr<=9, class<=12, phone<=5, type<=5) [RHS<=5]` | #424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #422 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #427 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #459 `city <- (addr<=4, name<=8, type<=5) [RHS<=5]` | #464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #513 `phone <- (addr<=10, name<=8) [RHS<=11]` | #498 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #543 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #541, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #552 `phone <- (name<=2, type<=5) [RHS<=10]` | #553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #559 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #582 `phone <- (addr<=11, name<=5, type<=8) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #596 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #603 `phone <- (addr<=10, city<=6, name<=11, type<=5) [RHS<=10]` | #604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #689 `phone <- (addr<=9, class<=11, type<=4) [RHS<=9]` | #619 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620, #694 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #627 `phone <- (addr<=6, city<=9, class<=12) [RHS<=9]` | #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #631, #666 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635, #665, #667 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #636, #641, #668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #639, #640, #661, #662 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #647 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #679 `phone <- (addr<=6, name<=5) [RHS<=9]` | #657 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #660, #716, #720, #723 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #697, #711, #712 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #709 `phone <- (addr<=9, name<=3, type<=7) [RHS<=9]` | #722 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #714 `phone <- (addr<=12, city<=5, name<=4, type<=12) [RHS<=9]` | #719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #717, #724 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #729 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #730 `phone <- (addr<=11, city<=12, class<=1, type<=5) [RHS<=8]` | #734, #738, #756 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #735 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #737 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #817 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #747 `phone <- (addr<=7, class<=7, name<=12, type<=7) [RHS<=8]` | #745, #751, #807, #808 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #798 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #758, #790, #809 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #754 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #821 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #795, #815 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #761 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #764, #765, #769, #771, #772, #773, #847 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #766 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #877 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #767 `phone <- (city<=4, name<=4, type<=5) [RHS<=8]` | #862, #864, #867, #874 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #872 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #777, #778, #779, #851 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #791 `phone <- (addr<=10, city<=8, class<=3, name<=12, type<=8) [RHS<=8]` | #782, #803, #812 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #801 `phone <- (addr<=12, city<=8, class<=3, name<=10, type<=7) [RHS<=8]` | #783, #797 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #789 `phone <- (addr<=12, city<=8, class<=2, name<=12, type<=7) [RHS<=8]` | #784, #792, #813, #820 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #802, #811 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #818 `phone <- (addr<=9, city<=9, class<=12, name<=12, type<=5) [RHS<=8]` | #786, #816, #819 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #788 `phone <- (addr<=11, city<=12, class<=1, name<=12, type<=7) [RHS<=8]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #793 `phone <- (addr<=12, city<=10, class<=1, name<=12, type<=7) [RHS<=8]` | #800, #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #806 `phone <- (addr<=8, city<=9, class<=8, name<=12, type<=8) [RHS<=8]` | #810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #852 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #824, #853 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #855 `phone <- (addr<=6, class<=5, name<=12) [RHS<=8]` | #830 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #831 `phone <- (addr<=1, type<=7) [RHS<=8]` | #833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #839 `phone <- (addr<=12, class<=1, type<=4) [RHS<=8]` | #866, #869, #870 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #848 `phone <- (addr<=4, class<=2) [RHS<=8]` | #843 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #873, #875 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #863, #868 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #876 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #882 `phone <- (city<=6, class<=12, name<=4, type<=10) [RHS<=8]` | #883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #930 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #886, #887, #893, #894, #895, #896, #897, #898 | condizione ridondante × 8 |
| RHS=phone, soglia 7 | #888 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #891 `phone <- (city<=4, class<=3, name<=5, type<=9) [RHS<=7]` | #963, #977 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #902 `phone <- (addr<=8, class<=2, name<=10, type<=5) [RHS<=7]` | #928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #987 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #903, #915, #988, #989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #940, #971 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #905, #907, #908, #922, #929, #933, #936, #938, #972, #986, #990, #992, #1001, #1008 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #906 `phone <- (addr<=12, class<=2, name<=7, type<=5) [RHS<=7]` | #909, #910, #942, #970 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #911 `phone <- (addr<=10, class<=3, name<=8, type<=4) [RHS<=7]` | #943, #945 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #950, #967 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #914 `phone <- (addr<=5, class<=12, name<=8, type<=4) [RHS<=7]` | #927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #954, #955, #956, #964, #965 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #918 `phone <- (addr<=8, class<=12, name<=6, type<=5) [RHS<=7]` | #923, #952, #957 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #925 `phone <- (addr<=8, class<=4, name<=12, type<=3) [RHS<=7]` | #966 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1006 `phone <- (class<=0) [RHS<=7]` | #931, #932, #934, #991, #993, #1003 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #939 `phone <- (addr<=11, city<=12, class<=1, name<=11, type<=5) [RHS<=7]` | #941, #959, #960 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #951 `phone <- (addr<=9, city<=4, class<=12, name<=7, type<=4) [RHS<=7]` | #953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #975 `phone <- (addr<=3, city<=4, class<=12, name<=11) [RHS<=7]` | #958 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #979 `phone <- (addr<=4, city<=4, class<=1, name<=11) [RHS<=7]` | #969 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #984 `phone <- (addr<=0, name<=12) [RHS<=7]` | #973 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #996, #997, #999 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #985 `phone <- (addr<=2, class<=12, type<=12) [RHS<=7]` | #998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #994 `phone <- (addr<=2, class<=2) [RHS<=7]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1000 `phone <- (addr<=2, name<=7, type<=2) [RHS<=7]` | #1007 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1004 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #1005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1009, #1046 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1048 `phone <- (city<=4, name<=1) [RHS<=6]` | #1010, #1011, #1013, #1014, #1015, #1016, #1017, #1018, #1019, #1020, #1021, #1022, #1023, #1024, #1025, #1029, #1030, #1033, #1034, #1035, #1036, #1037, #1038, #1039, #1040, #1041, #1042, #1043, #1044, #1047, #1052 | condizione ridondante × 31 |
| RHS=phone, soglia 6 | #1012 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #1031 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1026 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1053 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1027 `phone <- (addr<=12, city<=7, name<=2) [RHS<=6]` | #1028, #1050, #1051 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 5 | #1091 `phone <- (addr<=1, class<=12, type<=6) [RHS<=5]` | #1054, #1077, #1098, #1100 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1055, #1056, #1058, #1059, #1060, #1061, #1062, #1063, #1064, #1065, #1066, #1067, #1068, #1069, #1070, #1071, #1072, #1073, #1074, #1075, #1076, #1078, #1079, #1080, #1081, #1082, #1083, #1084, #1085, #1092, #1099 | condizione ridondante × 31 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1057, #1089, #1095, #1096, #1097 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1093 `phone <- (addr<=0, class<=11, type<=10) [RHS<=5]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1102 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1107, #1110, #1117 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1112 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1105, #1106, #1108, #1113, #1114, #1119, #1120, #1121, #1122, #1123, #1124, #1125 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1109, #1115 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1116, #1126, #1127 | condizione ridondante × 3 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1143 `phone <- (class<=12, name<=2, type<=5) [RHS<=2]` | #1130 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1146 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1131, #1132, #1133, #1138, #1148, #1149, #1150, #1151, #1152, #1153 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 2 | #1145 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1134, #1135, #1136, #1137, #1140, #1147 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1139, #1142 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1154, #1155, #1156, #1157, #1159, #1160, #1161, #1162, #1163, #1164, #1165, #1166, #1167, #1168, #1169, #1170, #1171 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 1 | #1201 `class <- (addr<=0, name<=12, phone<=4, type<=8) [RHS<=1]` | #1190, #1202, #1203, #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1205, #1206, #1207, #1225, #1227, #1228 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1244 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1218, #1220, #1252, #1253, #1258, #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1223, #1224, #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1222 `class <- (name<=1, phone<=4) [RHS<=0]` | #1254 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1245 `class <- (addr<=7, name<=10, phone<=2, type<=6) [RHS<=0]` | #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 22527 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 10626 |

Copertura: Cov(A→B) = 42.76%, Cov(B→A) = 98.81%; il minimo è 42.76%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 807 regole riduce il termine quadratico di circa **2.4 volte** ((1262/807)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 153 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_104_3/soglia_12/rfd_potate_restaurant_104_3_soglia_12.csv`
