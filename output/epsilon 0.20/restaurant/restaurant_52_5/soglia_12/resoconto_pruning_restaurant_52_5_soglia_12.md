# Potatura semantica delle RFD — restaurant_52_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_52_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 835 |
| RFD rimosse | 427 |
| Riduzione | 33.8% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 835 |
| Cluster con più di una RFD | 174 |
| Cluster da una sola RFD | 661 |
| RFD con donor set vuoto (non fuse) | 295 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.28x |

## Lettura del risultato

La riduzione è 33.8% (427 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 174 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 637 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 14 | 0.0000 | 0.0000 | **rappresentante** |
| 661 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 14 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #661 ha 5 attributi LHS contro 4 di #637, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=12. Cluster di 5 regole; rappresentante scelta: #104 `city <- (addr<=9, phone<=6, type<=4) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 100 | `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | 3 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.2000) |
| 104 | `city <- (addr<=9, phone<=6, type<=4) [RHS<=12]` | 3 | 4 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #104 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #100 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #8 `city <- (addr<=6, name<=8, phone<=6) [RHS<=12]` | #9 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #13 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #99 `city <- (addr<=8, class<=12, phone<=6) [RHS<=12]` | #15 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #97 `city <- (addr<=12, class<=12, phone<=5) [RHS<=12]` | #16 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #93 `city <- (addr<=12, class<=2, phone<=6) [RHS<=12]` | #17 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #19 `city <- (addr<=8, class<=12, name<=8, phone<=8) [RHS<=12]` | #24 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #98 `city <- (addr<=7, class<=6, phone<=7) [RHS<=12]` | #20 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #26 `city <- (class<=3, name<=5, type<=10) [RHS<=12]` | #121 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #38 `city <- (addr<=8, class<=2, name<=10) [RHS<=12]` | #39 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #41 `city <- (addr<=5, class<=12) [RHS<=12]` | #42, #95 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #106 `city <- (addr<=7, name<=9, type<=6) [RHS<=12]` | #54, #56, #57, #61, #69, #74, #75, #107, #116 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 12 | #105 `city <- (addr<=9, name<=7, type<=6) [RHS<=12]` | #55, #109, #120 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 12 | #58 `city <- (addr<=12, name<=10, phone<=7, type<=1) [RHS<=12]` | #59 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #108 `city <- (addr<=12, name<=5, type<=5) [RHS<=12]` | #66, #67, #117, #119 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 12 | #115 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #68 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #70 `city <- (addr<=12, name<=8, phone<=10, type<=1) [RHS<=12]` | #73 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #104 `city <- (addr<=9, phone<=6, type<=4) [RHS<=12]` | #71, #72, #79, #100 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 11 | #214 `city <- (addr<=5, phone<=6, type<=4) [RHS<=11]` | #122, #123, #139, #155, #163, #180, #184, #187, #190 | condizione ridondante × 9 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #124, #176, #177, #183 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128, #178 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #131, #135, #158, #160, #185, #206, #209 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #132, #137, #140, #141 | condizione ridondante × 4 |
| RHS=city, soglia 11 | #134 `city <- (addr<=5, class<=12, name<=12, type<=9) [RHS<=11]` | #133, #136, #138 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #149, #166, #169, #173, #174, #199, #203, #208, #219, #220, #222, #225, #226, #227, #234, #248, #251 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #153 `city <- (addr<=12, class<=12, phone<=5, type<=6) [RHS<=11]` | #170 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #156 `city <- (addr<=8, class<=12, phone<=6, type<=9) [RHS<=11]` | #168 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #210 `city <- (addr<=5, class<=12, type<=9) [RHS<=11]` | #161, #211 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #171 `city <- (addr<=12, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #175 `city <- (addr<=10, class<=12, name<=8, phone<=7, type<=9) [RHS<=11]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #263 `city <- (addr<=6, name<=9, phone<=6, type<=6) [RHS<=11]` | #192, #193 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #267 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #200 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #272 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #212 `city <- (addr<=8, phone<=5, type<=4) [RHS<=11]` | #260, #262 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #215 `city <- (addr<=9, phone<=4, type<=3) [RHS<=11]` | #244, #258, #259 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218, #247, #254, #261 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #229 `city <- (addr<=2, name<=7, type<=9) [RHS<=11]` | #239, #250, #277 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #235 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #264 `city <- (class<=12, name<=9, phone<=5, type<=8) [RHS<=11]` | #276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #331 `city <- (addr<=5, phone<=6, type<=2) [RHS<=10]` | #279, #282, #302, #312, #320 | condizione ridondante × 5 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #283, #284, #311, #314, #317, #321, #347 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #290 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #326 `city <- (addr<=6, class<=12, type<=5) [RHS<=10]` | #294, #305 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #332 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #334, #355, #356 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #369 `city <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=9]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #374 `city <- (addr<=12, phone<=3, type<=5) [RHS<=9]` | #382 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #406, #442, #443 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #395 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #403, #424, #428, #430, #431, #437, #441 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #447 `city <- (addr<=6, class<=12, type<=4) [RHS<=5]` | #396, #404, #440, #454 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #397 `city <- (addr<=10, class<=4, name<=10, type<=4) [RHS<=5]` | #418, #420, #421, #433, #434 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #400, #401, #452 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #411 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #413 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #455 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #425 | condizione ridondante × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #511 `phone <- (addr<=10, type<=4) [RHS<=11]` | #502 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #541 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #551 `phone <- (name<=1) [RHS<=10]` | #569 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #559 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #603 `phone <- (addr<=10, city<=6, name<=11, type<=5) [RHS<=10]` | #604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620, #694 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #621 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #690 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #623, #691 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635, #665, #667 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #705 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #633, #666 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #636 `phone <- (addr<=9, class<=12, name<=12, type<=4) [RHS<=9]` | #641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #640 `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | #639, #662 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #668 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #714 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #676 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #701 `phone <- (addr<=12, class<=1, name<=11) [RHS<=9]` | #674, #706 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #712 `phone <- (class<=5, name<=4) [RHS<=9]` | #702 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #719 `phone <- (addr<=12, city<=7, name<=4, type<=9) [RHS<=9]` | #721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #720 `phone <- (addr<=8, city<=9, name<=5, type<=10) [RHS<=9]` | #723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #839 `phone <- (addr<=12, class<=1, type<=4) [RHS<=8]` | #730, #734, #840, #844 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #731, #735 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #732 `phone <- (addr<=12, city<=4, class<=1, type<=8) [RHS<=8]` | #822 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #737 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #738 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #739 `phone <- (addr<=12, class<=3, name<=12, type<=4) [RHS<=8]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #817 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #788, #793, #798, #799, #800 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #760, #814 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #751 `phone <- (addr<=7, class<=6, name<=12, type<=9) [RHS<=8]` | #807 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #755, #863, #868 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804, #808 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #762 `phone <- (city<=6, name<=4, type<=2) [RHS<=8]` | #767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #763 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #872 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #764, #765, #766, #777, #847 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #771 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #772, #774 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #773 `phone <- (city<=8, class<=12, name<=3) [RHS<=8]` | #778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #846 `phone <- (city<=4, name<=3) [RHS<=8]` | #776, #779 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #783, #789, #801, #802 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #784 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #818 `phone <- (addr<=9, city<=9, class<=12, name<=12, type<=5) [RHS<=8]` | #786, #819 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #795 `phone <- (addr<=12, city<=7, class<=3, name<=8, type<=10) [RHS<=8]` | #790, #809 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #791 `phone <- (addr<=10, city<=8, class<=3, name<=12, type<=8) [RHS<=8]` | #812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #794 `phone <- (addr<=12, city<=4, class<=2, name<=12, type<=9) [RHS<=8]` | #792, #797, #820 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #796 `phone <- (addr<=11, city<=4, class<=3, name<=12, type<=9) [RHS<=8]` | #811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #806 `phone <- (addr<=8, city<=9, class<=8, name<=12, type<=8) [RHS<=8]` | #810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #852 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #824, #851, #853 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #855 `phone <- (addr<=6, class<=5, name<=12) [RHS<=8]` | #830 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #842 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #848 `phone <- (addr<=4, class<=2) [RHS<=8]` | #854 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #877 `phone <- (city<=7, class<=1, name<=6, type<=8) [RHS<=8]` | #879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #878 `phone <- (city<=8, class<=12, name<=4, type<=7) [RHS<=8]` | #882, #883 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #886 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #887, #893, #894, #895, #896, #897 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=phone, soglia 7 | #888 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #889, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #933 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #891 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #899 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #976 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #994 `phone <- (addr<=2, class<=2) [RHS<=7]` | #901, #985, #998 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #906, #909, #910, #911, #940, #942, #943, #945, #951, #953, #970, #971 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 7 | #907 `phone <- (addr<=11, class<=1, name<=12, type<=4) [RHS<=7]` | #922, #939, #941, #959, #960 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #915 `phone <- (addr<=4, class<=8, name<=12, type<=5) [RHS<=7]` | #920, #924 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #916 `phone <- (addr<=6, class<=12, name<=12, type<=2) [RHS<=7]` | #917, #955, #964, #965 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #991 `phone <- (city<=6, name<=1) [RHS<=7]` | #931, #992, #993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #932 `phone <- (city<=7, class<=12, name<=3) [RHS<=7]` | #973, #974 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #934 `phone <- (city<=8, class<=5, name<=3) [RHS<=7]` | #978 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #936 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #937, #938 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #984 `phone <- (addr<=0, name<=12) [RHS<=7]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #996 `phone <- (addr<=9, class<=12, name<=3) [RHS<=7]` | #997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1009 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1048 `phone <- (city<=4, name<=1) [RHS<=6]` | #1027, #1028, #1029 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1043 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1032, #1044 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1051 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1050 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1096 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1057, #1097 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1086 `phone <- (class<=12, name<=2, type<=10) [RHS<=5]` | #1077, #1090, #1098, #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1089, #1095 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1093 `phone <- (addr<=0, class<=11, type<=10) [RHS<=5]` | #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1105, #1106, #1108, #1120, #1122, #1124 | condizione ridondante × 6 |
| RHS=phone, soglia 4 | #1117 `phone <- (city<=4, name<=0) [RHS<=4]` | #1109, #1110 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1113, #1114, #1115, #1125 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1112 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1121, #1123 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1127 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1126 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1148 `phone <- (addr<=0, class<=1, type<=9) [RHS<=2]` | #1131, #1132, #1133 | condizione ridondante × 3 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1138, #1142, #1144, #1146, #1149, #1150, #1151, #1152 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1139 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1153 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1155, #1159, #1167, #1170, #1171 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #1156 `phone <- (addr<=0, city<=4, class<=1, type<=9) [RHS<=1]` | #1160, #1161, #1162 | condizione ridondante × 3 |
| RHS=class, soglia 11 | #1177 `class <- (addr<=12, name<=12, phone<=2, type<=2) [RHS<=11]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1191, #1192, #1195, #1197, #1198, #1199, #1200 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1196 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1190, #1201, #1202, #1203, #1204 | condizione ridondante × 5 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1205, #1206, #1207, #1222, #1223, #1224, #1226, #1227, #1228, #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1216, #1217, #1219, #1230, #1231, #1238, #1239, #1240, #1241, #1242, #1243, #1246, #1247, #1248, #1249 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1209 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1210, #1215, #1229, #1232, #1233, #1234, #1236, #1237, #1250, #1251, #1254, #1255, #1256, #1257, #1261 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1244 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1218, #1220, #1245, #1252, #1253, #1258, #1259, #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 16504 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 7471 |

Copertura: Cov(A→B) = 44.07%, Cov(B→A) = 98.56%; il minimo è 44.07%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 835 regole riduce il termine quadratico di circa **2.3 volte** ((1262/835)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 295 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_52_5/soglia_12/rfd_potate_restaurant_52_5_soglia_12.csv`
