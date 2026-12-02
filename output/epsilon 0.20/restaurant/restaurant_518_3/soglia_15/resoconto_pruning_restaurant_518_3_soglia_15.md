# Potatura semantica delle RFD — restaurant_518_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_518_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1322 |
| RFD rimosse | 639 |
| Riduzione | 32.6% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1322 |
| Cluster con più di una RFD | 366 |
| Cluster da una sola RFD | 956 |
| RFD con donor set vuoto (non fuse) | 40 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.20x |

## Lettura del risultato

La riduzione è 32.6% (639 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 366 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1065 | `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | 4 | 69 | 0.0000 | 0.0000 | **rappresentante** |
| 1104 | `phone <- (addr<=7, city<=11, class<=15, name<=10, type<=9) [RHS<=9]` | 5 | 50 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1104 ha 5 attributi LHS contro 4 di #1065, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=5. Cluster di 7 regole; rappresentante scelta: #721 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 721 | `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | 3 | 7 | 0.3429 | 0.0000 | **rappresentante** |
| 722 | `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | 3 | 7 | 1.0857 | 0.1429 | sbilanciata (somma distanze 1.0857 contro 0.3429) |
| 728 | `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | 3 | 7 | 0.3429 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 771 | `city <- (class<=15, name<=2, type<=5) [RHS<=5]` | 3 | 4 | 0.4000 | 0.0000 | sbilanciata (somma distanze 0.4000 contro 0.3429) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #721 ha la somma di distanze minima (0.3429). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #722 (1.0857). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 14 | #43 `city <- (addr<=15, class<=15, type<=1) [RHS<=14]` | #32, #47 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 13 | #71 `city <- (addr<=15, class<=15, name<=15, type<=1) [RHS<=13]` | #134 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #91 `city <- (class<=11, name<=9, type<=3) [RHS<=13]` | #90, #160 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #100 `city <- (addr<=15, class<=10, type<=1) [RHS<=13]` | #103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #132 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #115 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #127 `city <- (addr<=14, class<=15, phone<=7, type<=3) [RHS<=13]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #163 `city <- (class<=7, name<=9, phone<=8, type<=9) [RHS<=13]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #176 `city <- (addr<=13, class<=7, name<=6, type<=7) [RHS<=12]` | #175, #287 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #194 `city <- (addr<=15, class<=4, name<=10, phone<=6) [RHS<=12]` | #201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #198 `city <- (addr<=15, class<=2, name<=10, phone<=7) [RHS<=12]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #199 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #216 `city <- (addr<=12, class<=3, name<=7) [RHS<=12]` | #217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #306 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #323 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #251 `city <- (addr<=14, name<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250 | sbilanciata × 2 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #253 `city <- (addr<=15, name<=14, phone<=5, type<=3) [RHS<=12]` | #269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #256 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #262 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #277 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #279 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #312 `city <- (addr<=14, class<=12, phone<=5) [RHS<=12]` | #280 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #374, #461 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #441 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #348 `city <- (addr<=15, class<=7, name<=6, type<=6) [RHS<=11]` | #425, #442 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #437 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #359 `city <- (addr<=15, class<=6, name<=7, type<=5) [RHS<=11]` | #451 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #360 `city <- (addr<=8, class<=1, name<=15, type<=9) [RHS<=11]` | #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #365 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #383 `city <- (name<=2, phone<=6, type<=9) [RHS<=11]` | #384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #401 `city <- (name<=2, type<=5) [RHS<=11]` | #385 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #388 `city <- (addr<=12, class<=15, phone<=5, type<=6) [RHS<=11]` | #458 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #393 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #404 `city <- (addr<=15, class<=15, name<=10, phone<=8, type<=2) [RHS<=11]` | #421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #408 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=9) [RHS<=11]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #410 `city <- (addr<=15, class<=15, name<=12, phone<=4, type<=9) [RHS<=11]` | #413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #411 `city <- (addr<=15, class<=15, name<=11, phone<=5, type<=6) [RHS<=11]` | #420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #412 `city <- (addr<=15, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #417 `city <- (addr<=13, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #440 `city <- (addr<=12, class<=11, name<=6, phone<=8, type<=9) [RHS<=11]` | #423, #424 | sbilanciata × 2 |
| RHS=city, soglia 11 | #436 `city <- (addr<=15, class<=6, name<=13, phone<=6, type<=4) [RHS<=11]` | #449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #443 `city <- (addr<=15, class<=6, name<=9, phone<=7, type<=5) [RHS<=11]` | #446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #445 `city <- (addr<=15, class<=6, name<=10, phone<=6, type<=6) [RHS<=11]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #547 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #468 `city <- (class<=0, name<=13, type<=9) [RHS<=11]` | #472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #485 `city <- (addr<=12, phone<=3, type<=9) [RHS<=11]` | #507 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #492 `city <- (addr<=15, name<=2, type<=8) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #497, #528 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #505 `city <- (addr<=15, name<=7, phone<=4, type<=9) [RHS<=11]` | #506, #508 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #509 `city <- (addr<=13, name<=3, phone<=6, type<=9) [RHS<=11]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #519 `city <- (addr<=15, name<=13, phone<=4, type<=2) [RHS<=11]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #548 `city <- (class<=11, name<=6, phone<=7, type<=6) [RHS<=11]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #549 `city <- (class<=13, name<=5, phone<=7, type<=9) [RHS<=11]` | #553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #560 `city <- (addr<=13, class<=1, name<=3, type<=6) [RHS<=10]` | #563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #594 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #597 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #569 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #574, #576 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #601 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #573 `city <- (addr<=10, class<=3, name<=7, type<=6) [RHS<=10]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #592 `city <- (name<=1, type<=6) [RHS<=10]` | #579, #604, #606 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #582 `city <- (name<=8, phone<=3, type<=6) [RHS<=10]` | #634 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #586 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #616 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #640 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #625 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #629 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #627 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #647 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #628 `city <- (addr<=5, name<=6, type<=6) [RHS<=10]` | #649 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #659 `city <- (addr<=3, class<=15, name<=12, type<=5) [RHS<=9]` | #670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #660 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=9]` | #664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #672 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #688 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #673 `city <- (addr<=5, phone<=5, type<=4) [RHS<=9]` | #681 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #684 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #682 `city <- (addr<=3, name<=13, phone<=6, type<=5) [RHS<=9]` | #685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #695 `city <- (addr<=14, class<=1, name<=6, type<=5) [RHS<=5]` | #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #751, #754 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #697 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #735, #741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #698 `city <- (addr<=14, class<=1, name<=13, type<=1) [RHS<=5]` | #764, #767 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #752 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #701 `city <- (addr<=3, class<=15, name<=9, type<=5) [RHS<=5]` | #750 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #712, #766 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #706 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #719, #720, #770 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #708 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #785 `city <- (addr<=12, phone<=2, type<=5) [RHS<=5]` | #710 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #784 `city <- (addr<=6, class<=13, type<=4) [RHS<=5]` | #713 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #781 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #715 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #721 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #722, #728, #771, #772, #773, #811 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #729 `city <- (name<=8, phone<=3, type<=5) [RHS<=5]` | #805 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #731 `city <- (addr<=12, class<=15, phone<=4, type<=5) [RHS<=5]` | #746 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #733 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #748 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #734 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #738 `city <- (addr<=7, class<=14, phone<=6, type<=5) [RHS<=5]` | #756, #757 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #739 `city <- (addr<=9, class<=4, phone<=7, type<=4) [RHS<=5]` | #755 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #749 `city <- (addr<=13, class<=13, name<=6, phone<=5, type<=5) [RHS<=5]` | #765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #758 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=1) [RHS<=5]` | #762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #759 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=1) [RHS<=5]` | #761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #808 `city <- (addr<=10, name<=5, phone<=5, type<=5) [RHS<=5]` | #763 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #776 `city <- (addr<=12, class<=0, type<=5) [RHS<=5]` | #794 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #787 `city <- (addr<=13, name<=2, type<=5) [RHS<=5]` | #790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #789 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #798, #803 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #795 `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #807 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #812 `city <- (class<=1, name<=6, phone<=8, type<=5) [RHS<=5]` | #814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #849 `phone <- (addr<=10, name<=8) [RHS<=11]` | #835 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #873 `phone <- (city<=7, class<=15, name<=14, type<=3) [RHS<=10]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #878 `phone <- (addr<=14, class<=12, name<=12, type<=6) [RHS<=10]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #889 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #983 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #898 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #896, #905 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #900 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #901 `phone <- (addr<=13, city<=7, name<=5) [RHS<=10]` | #1004 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #902 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #988 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #1011, #1012 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #925 `phone <- (class<=9, name<=13, type<=4) [RHS<=10]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #971 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #949 `phone <- (addr<=14, class<=12, name<=9) [RHS<=10]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #958 `phone <- (addr<=14, name<=3, type<=6) [RHS<=10]` | #981 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #960 `phone <- (addr<=13, name<=4, type<=5) [RHS<=10]` | #991 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #972 `phone <- (addr<=13, city<=8, class<=12, type<=6) [RHS<=10]` | #973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #976 `phone <- (addr<=9, city<=9, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #978 `phone <- (addr<=13, city<=11, name<=5, type<=5) [RHS<=10]` | #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1007 `phone <- (addr<=13, city<=6, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1022 `phone <- (addr<=15, city<=9, class<=3, type<=4) [RHS<=9]` | #1029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1138 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1135 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #1028 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1035 `phone <- (addr<=6, city<=9, class<=15) [RHS<=9]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1090 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046, #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1064, #1097, #1102 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1043 `phone <- (addr<=14, class<=2, name<=9, type<=9) [RHS<=9]` | #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1093 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1057 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #1055, #1058, #1091, #1092 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1056 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #1095 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1059 `phone <- (addr<=9, class<=7, name<=13, type<=8) [RHS<=9]` | #1061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1137 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #1062 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1067, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1069, #1105 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1083, #1182 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082, #1157 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1084, #1087, #1167, #1172, #1178 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1141 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1089 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1094 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1099 `phone <- (addr<=12, city<=9, class<=3, name<=14, type<=8) [RHS<=9]` | #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1111 `phone <- (addr<=14, city<=9, class<=2, name<=9) [RHS<=9]` | #1112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1116 `phone <- (name<=1, type<=9) [RHS<=9]` | #1158 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1162 `phone <- (class<=5, name<=4) [RHS<=9]` | #1120 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1126 `phone <- (addr<=12, class<=3, type<=4) [RHS<=9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1161 `phone <- (class<=15, name<=3) [RHS<=9]` | #1146 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1183 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1165 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1169 `phone <- (addr<=9, city<=11, name<=4, type<=5) [RHS<=9]` | #1170, #1177, #1180 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1173 `phone <- (addr<=12, city<=9, name<=3, type<=6) [RHS<=9]` | #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1175, #1179 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1371 `phone <- (addr<=7, class<=3, type<=5) [RHS<=8]` | #1188, #1195, #1364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1189, #1194, #1202, #1241 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1190 `phone <- (addr<=11, city<=10, class<=2, type<=5) [RHS<=8]` | #1328 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1191 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1290 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1200 `phone <- (addr<=8, class<=2, name<=14, type<=7) [RHS<=8]` | #1280, #1297 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1229, #1239 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1203 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #1205, #1226 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1204 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #1219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1207 `phone <- (addr<=9, class<=15, name<=10, type<=4) [RHS<=8]` | #1294, #1329, #1330 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1292, #1332 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1209 `phone <- (addr<=9, class<=13, name<=14, type<=3) [RHS<=8]` | #1278 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1317 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1212 `phone <- (addr<=6, class<=8, name<=14, type<=6) [RHS<=8]` | #1279, #1318 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1238 `phone <- (addr<=7, class<=6, name<=13, type<=9) [RHS<=8]` | #1213, #1218, #1319 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1215 `phone <- (addr<=8, class<=1, name<=14, type<=8) [RHS<=8]` | #1281, #1283, #1284, #1307, #1308 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1216 `phone <- (addr<=14, class<=1, name<=9, type<=6) [RHS<=8]` | #1222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1233, #1234, #1313, #1325 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1287 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1221 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #1335 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1223 `phone <- (addr<=8, class<=15, name<=14, type<=3) [RHS<=8]` | #1245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1299, #1327 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1369 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #1230 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1339 `phone <- (addr<=15, city<=7, class<=2, name<=6) [RHS<=8]` | #1231, #1286, #1348 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1235 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #1314 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1302, #1320 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1243 `phone <- (addr<=8, class<=2, name<=11, type<=10) [RHS<=8]` | #1276, #1324 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1247 `phone <- (addr<=14, class<=3, name<=8, type<=4) [RHS<=8]` | #1334 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1248, #1354 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1249 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #1402 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1372 `phone <- (city<=6, name<=2) [RHS<=8]` | #1252, #1374 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1253, #1265, #1266, #1269, #1272 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1254 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #1395, #1410, #1415 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1421, #1424 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1258 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #1416 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1262 `phone <- (city<=4, class<=3, name<=5) [RHS<=8]` | #1419 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1264 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #1267, #1268, #1393, #1398, #1400, #1404, #1405, #1408 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1273 `phone <- (addr<=9, city<=4, class<=4, name<=15, type<=9) [RHS<=8]` | #1303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1288 `phone <- (addr<=10, city<=8, class<=3, name<=14, type<=8) [RHS<=8]` | #1277, #1310, #1322, #1323 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1291 `phone <- (addr<=9, city<=9, class<=15, name<=12, type<=5) [RHS<=8]` | #1293, #1295, #1331 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1298 `phone <- (addr<=12, city<=8, class<=3, name<=13, type<=6) [RHS<=8]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1301 `phone <- (addr<=9, city<=4, class<=13, name<=15, type<=5) [RHS<=8]` | #1326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1304 `phone <- (addr<=12, city<=7, class<=3, name<=10, type<=8) [RHS<=8]` | #1309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1305 `phone <- (addr<=12, city<=4, class<=2, name<=12, type<=9) [RHS<=8]` | #1337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1382 `phone <- (addr<=14, class<=11, name<=4) [RHS<=8]` | #1343, #1381 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1350 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1351 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1379, #1380 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1392 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #1401 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1397 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #1399, #1403, #1413 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1406 `phone <- (addr<=11, city<=11, name<=3, type<=2) [RHS<=8]` | #1407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1412 `phone <- (addr<=9, city<=11, name<=5, type<=1) [RHS<=8]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1486 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #1425 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1488 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #1430, #1544, #1548 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1433 `phone <- (city<=6, class<=15, name<=4, type<=5) [RHS<=7]` | #1461, #1529 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1436 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #1438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1546, #1552 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1479, #1480, #1534, #1537 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1455, #1493 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1558 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #1445 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1446 `phone <- (addr<=14, class<=2, name<=7, type<=5) [RHS<=7]` | #1536 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1447 `phone <- (addr<=11, class<=1, name<=14, type<=4) [RHS<=7]` | #1524 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1448 `phone <- (addr<=12, class<=3, name<=6, type<=5) [RHS<=7]` | #1495, #1502 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1449 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #1450, #1454, #1496, #1497 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1451 `phone <- (addr<=13, class<=1, name<=9, type<=4) [RHS<=7]` | #1452, #1492, #1494, #1500, #1501 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1457 `phone <- (addr<=5, class<=15, name<=8, type<=4) [RHS<=7]` | #1478, #1504, #1515 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1562 `phone <- (addr<=4, class<=2, type<=5) [RHS<=7]` | #1458, #1477 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1512, #1533 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1462 `phone <- (addr<=6, class<=15, name<=6, type<=5) [RHS<=7]` | #1464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1465 `phone <- (addr<=8, class<=15, name<=9, type<=1) [RHS<=7]` | #1509 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1516 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1467 `phone <- (addr<=7, class<=12, name<=13, type<=1) [RHS<=7]` | #1506, #1517, #1518, #1519, #1530, #1531 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #1469 `phone <- (addr<=14, class<=1, name<=8, type<=4) [RHS<=7]` | #1475, #1539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1470 `phone <- (addr<=14, class<=1, name<=9, type<=2) [RHS<=7]` | #1538 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1570 `phone <- (addr<=14, class<=3, name<=3) [RHS<=7]` | #1471, #1542, #1543, #1569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1474 `phone <- (addr<=8, class<=4, name<=13, type<=3) [RHS<=7]` | #1532 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1564 `phone <- (city<=6, name<=1) [RHS<=7]` | #1484, #1566, #1578 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1485 `phone <- (city<=7, class<=15, name<=3) [RHS<=7]` | #1487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1498 `phone <- (addr<=15, city<=8, class<=3, name<=7, type<=4) [RHS<=7]` | #1499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1503 `phone <- (addr<=7, city<=4, class<=3, name<=14, type<=6) [RHS<=7]` | #1513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1508 `phone <- (addr<=6, city<=4, class<=15, name<=8, type<=3) [RHS<=7]` | #1510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1514 `phone <- (addr<=9, city<=4, class<=14, name<=7, type<=4) [RHS<=7]` | #1520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1547 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #1528 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1573 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1557 `phone <- (addr<=2, class<=15, type<=10) [RHS<=7]` | #1561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1559 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #1560, #1580 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1633 `phone <- (addr<=1, class<=7, name<=15) [RHS<=6]` | #1584, #1634 | sbilanciata × 2 |
| RHS=phone, soglia 6 | #1585 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1607 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1587 `phone <- (addr<=14, class<=3, name<=5, type<=3) [RHS<=6]` | #1608, #1612 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1588 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #1610 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1589 `phone <- (addr<=3, class<=4, name<=12, type<=2) [RHS<=6]` | #1598, #1619 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1590 `phone <- (addr<=14, class<=3, name<=4, type<=4) [RHS<=6]` | #1594, #1611, #1614 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1591 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #1596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1595 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1615 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1597 `phone <- (addr<=6, class<=1, name<=12, type<=1) [RHS<=6]` | #1603, #1623 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1599 `phone <- (addr<=4, class<=3, name<=12, type<=2) [RHS<=6]` | #1625 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1600 `phone <- (addr<=3, class<=15, name<=6, type<=4) [RHS<=6]` | #1620 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1605, #1606, #1635 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1609 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #1616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1618 `phone <- (addr<=4, city<=4, class<=9, name<=9, type<=4) [RHS<=6]` | #1624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1621 `phone <- (addr<=6, city<=4, class<=4, name<=7, type<=4) [RHS<=6]` | #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1626 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1629 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1641 `phone <- (addr<=5, class<=2, name<=9, type<=1) [RHS<=5]` | #1643, #1644, #1656, #1668 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1642, #1665, #1667, #1688 | condizione ridondante × 4 |
| RHS=phone, soglia 5 | #1647 `phone <- (addr<=10, class<=11, name<=3, type<=4) [RHS<=5]` | #1658, #1672 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1648 `phone <- (addr<=4, class<=5, name<=6, type<=4) [RHS<=5]` | #1649, #1650, #1666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 5 | #1653 `phone <- (addr<=14, class<=1, name<=4, type<=4) [RHS<=5]` | #1659, #1660, #1674, #1676 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1673 `phone <- (addr<=15, city<=8, class<=11, name<=3, type<=3) [RHS<=5]` | #1675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1679 `phone <- (class<=15, name<=2, type<=10) [RHS<=5]` | #1690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1682 `phone <- (addr<=0, name<=6) [RHS<=5]` | #1694 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1684 `phone <- (addr<=1, class<=15, type<=6) [RHS<=5]` | #1683, #1686, #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1689 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1717 `phone <- (addr<=1, class<=1, name<=15) [RHS<=4]` | #1699, #1700, #1702, #1703, #1704, #1722 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1705 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1706, #1709, #1711, #1720, #1721 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 4 | #1714 `phone <- (city<=4, name<=0) [RHS<=4]` | #1707 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1708 `phone <- (class<=0, type<=10) [RHS<=4]` | #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1724, #1726 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1723 `phone <- (addr<=1, class<=5, name<=11) [RHS<=4]` | #1718, #1719 | sbilanciata × 2 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1758 `phone <- (addr<=13, name<=2, type<=6) [RHS<=2]` | #1730, #1731, #1732, #1733, #1734, #1736, #1737 | condizione ridondante × 7 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1735, #1738, #1739, #1744 | condizione ridondante × 4 |
| RHS=phone, soglia 2 | #1756 `phone <- (addr<=13, name<=1, type<=9) [RHS<=2]` | #1741, #1742, #1747, #1755, #1757, #1759, #1760, #1761, #1762 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=phone, soglia 2 | #1751 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1752 `phone <- (addr<=0, class<=15, type<=2) [RHS<=2]` | #1753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1763 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1777, #1779, #1780, #1783 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1764 `phone <- (addr<=1, city<=4, class<=1, type<=8) [RHS<=1]` | #1770, #1774, #1775, #1784 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1769 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #1765, #1771, #1772, #1773, #1776 | condizione ridondante × 5 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1781, #1785 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1792, #1793, #1806, #1807, #1808, #1809, #1810, #1811, #1825, #1826, #1827 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1842 `type <- (addr<=10, city<=4, name<=5, phone<=4) [RHS<=14]` | #1794 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1841 `type <- (addr<=12, city<=4, name<=7, phone<=3) [RHS<=14]` | #1797, #1798, #1799 | condizione ridondante × 3 |
| RHS=type, soglia 14 | #1844 `type <- (addr<=7, city<=4, name<=5, phone<=5) [RHS<=14]` | #1801 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1829 `type <- (city<=4, name<=7, phone<=2) [RHS<=14]` | #1803, #1805, #1837, #1838 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=type, soglia 14 | #1804 `type <- (city<=4, class<=1, name<=4) [RHS<=14]` | #1823 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1816 `type <- (addr<=5, city<=4, class<=15, name<=6) [RHS<=14]` | #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1830 `type <- (city<=4, class<=15, name<=5, phone<=4) [RHS<=14]` | #1835, #1836 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1831 `type <- (city<=4, class<=15, name<=8, phone<=3) [RHS<=14]` | #1833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 11 | #1853 `class <- (addr<=13, name<=12, phone<=2, type<=2) [RHS<=11]` | #1851 | condizione ridondante × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 4 | #1856 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1857 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1858 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1862 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1870 `class <- (phone<=0, type<=6) [RHS<=1]` | #1864 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1866 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1881 `class <- (addr<=1, name<=12, phone<=3, type<=8) [RHS<=1]` | #1867, #1880, #1883 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1875 `class <- (addr<=15, phone<=1, type<=2) [RHS<=1]` | #1868, #1869, #1876, #1877, #1879 | condizione ridondante × 5 |
| RHS=class, soglia 1 | #1878 `class <- (addr<=15, name<=4, phone<=3, type<=8) [RHS<=1]` | #1882, #1884 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1885 `class <- (addr<=15, name<=1, phone<=7) [RHS<=0]` | #1887, #1915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1917 `class <- (addr<=13, name<=1) [RHS<=0]` | #1886, #1888, #1889, #1918, #1919 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1895, #1921, #1922 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1891, #1897, #1912, #1913, #1914, #1920, #1923, #1924, #1925, #1926 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=class, soglia 0 | #1928 `class <- (addr<=13, name<=2, type<=6) [RHS<=0]` | #1898, #1899, #1900, #1902, #1903, #1907, #1908, #1932, #1933, #1934, #1935, #1950 | condizione ridondante × 12 |
| RHS=class, soglia 0 | #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1901, #1904, #1905, #1906, #1909, #1910, #1929, #1930, #1931, #1940, #1946, #1947, #1948, #1949, #1951, #1952, #1953, #1954, #1955, #1956, #1957, #1959, #1960 | condizione ridondante × 23 |
| RHS=class, soglia 0 | #1936 `class <- (addr<=15, name<=10, phone<=2, type<=5) [RHS<=0]` | #1937, #1938, #1939, #1941, #1942, #1943, #1944, #1945, #1958 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 64089 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 56876 |

Copertura: Cov(A→B) = 66.50%, Cov(B→A) = 99.91%; il minimo è 66.50%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1322 regole riduce il termine quadratico di circa **2.2 volte** ((1961/1322)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 40 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_3/soglia_15/rfd_potate_restaurant_518_3_soglia_15.csv`
