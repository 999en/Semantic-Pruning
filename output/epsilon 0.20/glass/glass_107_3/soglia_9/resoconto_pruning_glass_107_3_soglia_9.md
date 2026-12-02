# Potatura semantica delle RFD — glass_107_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_107_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 7359 |
| RFD rimosse | 4289 |
| Riduzione | 36.8% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 7359 |
| Cluster con più di una RFD | 1623 |
| Cluster da una sola RFD | 5736 |
| RFD con donor set vuoto (non fuse) | 4637 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.51x |

## Lettura del risultato

La riduzione è 36.8% (4289 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1623 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 6 regole; rappresentante scelta: #10297 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10297 | `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | 4 | 300 | 0.2633 | 0.0000 | **rappresentante** |
| 10472 | `Ba <- (Ca<=2, K<=0.9, Na<=0.5, Si<=0.4, Type<=5) [RHS<=1]` | 5 | 297 | 0.2641 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 10509 | `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | 4 | 298 | 0.2723 | 0.0729 | sbilanciata (somma distanze 0.2723 contro 0.2633) |

La regola #10472 ha 5 attributi LHS contro 4 di #10297, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 34 regole; rappresentante scelta: #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10335 | `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | 3 | 5 | 5.0667 | 0.1667 | sbilanciata (somma distanze 5.0667 contro 1.0000) |
| 10483 | `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | 3 | 6 | 1.0000 | 0.0000 | **rappresentante** |
| 10648 | `Ba <- (Ca<=0, K<=0.1, Mg<=0.9) [RHS<=1]` | 3 | 5 | 5.0667 | 0.1667 | sbilanciata (somma distanze 5.0667 contro 1.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #10483 ha la somma di distanze minima (1.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #10335 (5.0667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #30 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #11, #12, #13, #14, #16, #18, #23, #24, #31, #35, #36, #40, #46, #47, #48, #52, #53, #55, #57, #60 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #15 `Na <- (ID<=7, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #17, #21, #37, #38 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #42, #44, #45 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #51 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #33 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #61 `Na <- (Al<=0.3, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #65 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=0.9, Si<=0.1) [RHS<=0.8]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #69 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #79, #91 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #73 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #101, #104 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #86 `Na <- (ID<=2, K<=0.2, Mg<=0, Si<=0.1) [RHS<=0.8]` | #80, #88, #100 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #105 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #126 `Na <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #107, #108, #112, #114, #116, #120, #122, #131, #134 | condizione ridondante × 9 |
| RHS=Na, soglia 0.7 | #110 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #166 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #135, #138, #139, #145, #150, #152, #153, #155, #159, #160, #164, #168, #170, #171, #173, #174, #175, #176 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #141 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=0.9, Si<=0.1) [RHS<=0.6]` | #142, #144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #143 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #146, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.5 | #198 `Na <- (Al<=0, ID<=7, K<=0, Si<=0.1) [RHS<=0.5]` | #178, #179, #180, #181, #182, #184, #185, #186, #187, #189, #190, #191, #192, #193, #195, #199, #202, #204, #205, #206, #207 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.4 | #213 `Na <- (Al<=0.1, ID<=1, Mg<=0.1, Si<=0.1) [RHS<=0.4]` | #209 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #231 `Na <- (Al<=0, ID<=1, Si<=0.1) [RHS<=0.3]` | #217, #218, #219, #221, #222, #224, #227 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #408 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #238, #367, #431, #433 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #436 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #239 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #241 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #315 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #265 `Mg <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=0.9]` | #242, #357, #387, #442, #448, #449 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.9 | #247 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #250 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #356 `Mg <- (Al<=0.1, Ca<=0, Na<=0.9, Si<=0.2) [RHS<=0.9]` | #254, #256, #257, #258, #261, #281, #287, #339, #340, #342, #343, #345, #348, #410, #412, #414, #419, #421, #425, #429, #462, #464, #467, #468, #483, #484 | condizione ridondante × 26 |
| RHS=Mg, soglia 0.9 | #344 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0.9]` | #259 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #266 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #292, #309, #318, #327 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #270 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #317, #328 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #274 `Mg <- (Al<=0.2, Ca<=1, ID<=9, K<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #293 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #290, #314 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #291 `Mg <- (Al<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.9) [RHS<=0.9]` | #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #371 `Mg <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #382, #383, #384 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #451 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #380, #480 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #388 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #453 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #594 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #493, #615, #672 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #512, #528, #545, #546, #614, #650, #652 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #513 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #529, #547 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #516 `Mg <- (Ca<=5, Fe<=0, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #552 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #525, #566, #587, #653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #592 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #549, #588, #609, #651, #674 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #572 `Mg <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #629 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #654 `Mg <- (Ca<=0, Na<=0, Si<=0.1) [RHS<=0.8]` | #577, #578, #589, #591, #618, #644 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #683 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1) [RHS<=0.7]` | #708 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #727, #788 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #770 `Mg <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.7]` | #689, #690 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #786 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #721, #789, #799 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #722 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #723, #731, #745, #776 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #733 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.2) [RHS<=0.7]` | #735, #769 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #746 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #758, #780 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #750 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #761 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #754 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.7 | #774 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #837 `Mg <- (Al<=0.2, Ca<=0, Na<=0, Si<=0.3) [RHS<=0.6]` | #862 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #946 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #883, #929, #932, #984 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #884, #971, #986, #1012 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #888 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #891, #893 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #890 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #922, #930 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #916 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1002 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #917, #925, #926, #992, #995 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1051 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1071 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1063, #1072, #1085 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1110 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1159, #1160, #1178 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1150, #1153, #1154 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1164 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #1119 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1188 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1128, #1146 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #1151 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1166 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1182 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #1175 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1179 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1189 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1257 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #1219 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1243 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #1229, #1230, #1241, #1242, #1246, #1267 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1620, #1640 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1479, #1527, #1637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1481, #1529, #1638 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1353 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #1373, #1385, #1438, #1462, #1513, #1517, #1555, #1556, #1582, #1618, #1619, #1642, #1668 | condizione ridondante × 13 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1478, #1524, #1587 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1356, #1473, #1477 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1390, #1634 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1364 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #1656 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1365 `Al <- (Ca<=2, ID<=9, Mg<=0.3, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1367, #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1470 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426, #1487, #1528, #1536, #1541, #1542 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1424 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1434 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #1369, #1386, #1420, #1604 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1422, #1451, #1546, #1605 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1379 `Al <- (ID<=3, K<=0.4, Mg<=0.9, Si<=0.4) [RHS<=0.9]` | #1378, #1465, #1467, #1468 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382, #1432, #1621 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1381, #1433 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1383 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1464, #1526, #1538, #1562, #1564 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1511 `Al <- (ID<=7, Mg<=0.3, Na<=0.9, Si<=0.2) [RHS<=0.9]` | #1384, #1540, #1566 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1387 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1411, #1417, #1627 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1393 `Al <- (Ca<=1, Mg<=0.9, Na<=0, Si<=0.5) [RHS<=0.9]` | #1400, #1493, #1547 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1430, #1455, #1491, #1589, #1609 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #1399 `Al <- (Ca<=2, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #1496, #1607 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1401 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1608 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514, #1665 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1407, #1408, #1409, #1412, #1442, #1443, #1444, #1501, #1552, #1572, #1577, #1578, #1624, #1625, #1628, #1651 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1414, #1509 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1418 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1497 `Al <- (Na<=0, Si<=0.9, Type<=0) [RHS<=0.9]` | #1428, #1548, #1575, #1598 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1436, #1439, #1476, #1554, #1610, #1657 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #1461 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #1590 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1469, #1474 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1471, #1544, #1569, #1571 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1482 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1484 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #1485, #1584 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1553 `Al <- (ID<=9, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #1489, #1557 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1498 `Al <- (Na<=0.9, Si<=0, Type<=0) [RHS<=0.9]` | #1559, #1568, #1648, #1654 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1503 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #1674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1521 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1512, #1677, #1678 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1518 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #1588 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1585 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1531 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1539, #1565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1581 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1646 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1659 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1611, #1613, #1671 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1615 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1929 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1679 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1737 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #1680, #1681, #1682, #1738, #1760, #1773, #1777, #1787, #1788, #1789 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1793 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #1683, #1719, #1727, #1768, #1784, #1794, #1818, #1884 | condizione ridondante × 8 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1699 `Al <- (ID<=7, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #1690 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1700 `Al <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0) [RHS<=0.8]` | #1801 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1702, #1763, #1870, #1915, #1927 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1704 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #1732, #1887, #1888, #1905, #1907 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #1897 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1705, #1715, #1736, #1762, #1891, #1894, #1912 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1724, #1734, #1792, #1896 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1713 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #1882 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1895 `Al <- (ID<=7, K<=0.9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1714, #1723, #1733, #1791 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1718 `Al <- (K<=0.9, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1742, #1776, #1778, #1816, #1826, #1837, #1838, #1839, #1842, #1865, #1866, #1867, #1900 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #1721 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #1775, #1843, #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1722 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.8]` | #1735, #1790 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1766 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #1725, #1925 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1728 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1811, #1848 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1812, #1849 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1853, #1916, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1770, #1810, #1926 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799, #1800 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1804, #1827, #1830, #1840 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1814 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #1820, #1847, #1852 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1917 `Al <- (Ba<=1, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1822, #1845, #1854 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #1841 `Al <- (K<=0.4, Mg<=0.9, Na<=0.2, Si<=0, Type<=1) [RHS<=0.8]` | #1868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1908 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1858 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1886, #1898, #1906 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1909 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #1911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #1934, #1935, #1937, #2006, #2028, #2034 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1978 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #1938, #1939, #1940, #1991, #2082, #2091 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2023 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #1945, #2012, #2016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2100 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #1954, #2014, #2122 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #1957, #2061, #2221 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1965 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1962, #1971, #1981, #2037, #2144, #2165, #2167, #2187, #2188, #2193, #2202 | sbilanciata × 7; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1972 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1963, #1973, #1982, #2038, #2159, #2164, #2189, #2203 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2135 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #1964, #2147, #2168, #2191, #2192 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #1969 `Al <- (Ca<=2, ID<=4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #2032, #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1989 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #2149, #2223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2108 `Al <- (ID<=9, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1992, #1994, #2022, #2153 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2161 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2052, #2058, #2079, #2097, #2101, #2156, #2227 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111, #2150, #2201 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1997 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Si<=0) [RHS<=0.7]` | #2152 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2112 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #2013 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2099 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2015 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2211 `Al <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2024, #2073, #2092, #2109 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2053 `Al <- (ID<=1, K<=0.9, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=0.7]` | #2194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #2054, #2148, #2169 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2055 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #2114, #2210 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2064 `Al <- (Ba<=0, Ca<=3, ID<=9, Mg<=0.9, Na<=0, Type<=0) [RHS<=0.7]` | #2218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2110, #2121, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2107 `Al <- (ID<=9, K<=0.9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2074, #2103, #2213 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2083, #2085, #2105, #2157, #2158, #2224, #2229 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2086 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2133 `Al <- (Ba<=0, ID<=9, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #2134, #2145, #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2231, #2232, #2237, #2239, #2240, #2292 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2254 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #2259, #2286 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2256, #2258, #2288, #2370 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2260 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #2405 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2262, #2310, #2314, #2399, #2409, #2420, #2512, #2542 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #2263 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #2305, #2392, #2393, #2421, #2433, #2466 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2402 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2267, #2268, #2284, #2315, #2316, #2328, #2354, #2391, #2404, #2456, #2481, #2482, #2504 | condizione ridondante × 11; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2280, #2460, #2467, #2484, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2472, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2297 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #2475, #2502, #2538 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2496 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2307, #2346, #2388, #2440 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2312, #2381, #2474, #2519, #2520, #2541 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2497 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #2347, #2442 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2348 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #2443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446, #2513 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2389 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2355 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #2528 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2356 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #2529 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2407, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2494 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2390 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2486 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2609 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2705, #2737, #2781 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2587, #2732, #2744 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2670 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2580, #2624, #2674, #2681, #2690, #2702, #2730, #2743, #2761, #2765, #2767, #2768, #2783 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #2590 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #2722, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2692 `Al <- (ID<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=0.5]` | #2625, #2706, #2731, #2782 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #2742 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2649, #2709, #2749 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2651 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #2717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2682 `Al <- (ID<=9, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #2685, #2691, #2724 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2698, #2748, #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2763 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.9, Si<=0.1) [RHS<=0.5]` | #2784 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2789 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #2856, #2863, #2865 | condizione ridondante × 3 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2882, #2906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2794 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2883, #2907 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2867 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #2872, #2874, #2935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3099 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #3169, #3171, #3207, #3223, #3228, #3306 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3100 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #3112, #3123, #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3116, #3184, #3190, #3241, #3251, #3252 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3106, #3107 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3108 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3109, #3111, #3113, #3117, #3119, #3120, #3122 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.9 | #3121 `Si <- (ID<=9, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #3178, #3217 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3124 `Si <- (ID<=2, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3170, #3267 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3125, #3222, #3257 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3136 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #3137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3141, #3149 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208, #3209 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3204 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3239 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #3274, #3330 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3240 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #3250, #3307 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3264, #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3352 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #3372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3354, #3366, #3496, #3632, #3634 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3355 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #3431 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3536 `Si <- (ID<=9, K<=0.1, Na<=0) [RHS<=0.8]` | #3364, #3374 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3371, #3375, #3607, #3610 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3462 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3388 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3392 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #3483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3393 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3394 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3430, #3469, #3530 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #3399 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #3465, #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3453, #3485, #3491 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3428 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #3463, #3543, #3587 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3502 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3434, #3439, #3458, #3459, #3460, #3471, #3602 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3480, #3489, #3548, #3563, #3592 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3468 `Si <- (Al<=0.1, ID<=8, K<=0.4, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #3553 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3487 `Si <- (Ba<=0, ID<=3, K<=0, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3490 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #3549 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3618 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3621 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3625 `Si <- (Al<=0.1, Ca<=1, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3539 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3555 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #3556, #3597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3629 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #3559 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #3672 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #3655, #3673, #3684, #3685 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #3716 `Si <- (Al<=0, ID<=9, Na<=0) [RHS<=0.6]` | #3734, #3739, #3761, #3763 | condizione ridondante × 4 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730, #3755, #3756, #3758 | condizione ridondante × 5 |
| RHS=Si, soglia 0.6 | #3736 `Si <- (Al<=0.2, ID<=9, K<=0.9, Na<=0) [RHS<=0.6]` | #3737, #3745, #3747, #3757 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #3829 `Si <- (Al<=0.2, ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #3793, #3804, #3816 | condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #3801 `Si <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.4, Na<=0) [RHS<=0.5]` | #3805, #3819, #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.4 | #3855 `Si <- (Al<=0.1, ID<=9, K<=0.9, Mg<=0.3, Na<=0) [RHS<=0.4]` | #3856, #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.4 | #3877 `Si <- (Al<=0, ID<=9, Mg<=0.4, Na<=0) [RHS<=0.4]` | #3873 | condizione ridondante × 1 |
| RHS=Si, soglia 0.3 | #3921 `Si <- (Al<=0, ID<=8, Mg<=0.4, Na<=0) [RHS<=0.3]` | #3897 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3969 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=0.9]` | #3930, #3946, #3952, #3978, #3986, #3987, #3994 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3985 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3932, #4001 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3937, #3938, #3939, #3940, #3942, #3950, #3958, #3979, #3998, #3999, #4018, #4020, #4029 | condizione ridondante × 14 |
| RHS=K, soglia 0.9 | #4000 `K <- (Ca<=1, Na<=0.9, Si<=0.5, Type<=4) [RHS<=0.9]` | #3941, #3960, #4003, #4004, #4007, #4017 | sbilanciata × 6 |
| RHS=K, soglia 0.9 | #3984 `K <- (Al<=0.5, Ca<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3944, #3945 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #3982, #4025, #4028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3949 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #4019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3975 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.8, Na<=0.9) [RHS<=0.9]` | #3951, #3955, #3976, #3990, #3991 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3956 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #3953, #3989, #3992, #3993 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3964 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #3954, #3974, #3977 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3957 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #4006 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4014 `K <- (Al<=0.3, Ba<=1, Ca<=1, Si<=0.9) [RHS<=0.9]` | #3959, #4002, #4009 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #3962 `K <- (Ca<=0, Si<=0.9) [RHS<=0.9]` | #3968, #3981, #3988, #3996, #4015, #4016 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #3963 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #3997 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3965, #3967 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4024 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3971, #4026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3983, #4023 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #4005 `K <- (Al<=0.9, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4008 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #4013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4010 `K <- (Al<=0.9, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #4011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4161 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4037, #4047, #4057, #4114, #4120, #4148, #4160, #4162, #4189 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4038, #4232 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4039, #4112, #4113, #4121, #4147, #4155, #4190, #4224, #4226 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4233 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #4040 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4041 `K <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4086, #4088, #4218, #4220, #4245, #4246 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4129, #4144, #4284 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4045, #4084, #4135, #4207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4236, #4239 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4169 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #4048, #4053 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4119 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.8]` | #4049, #4154, #4158, #4188 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #4124 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #4050, #4125 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4059, #4235, #4255 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4052 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #4227 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4170 `K <- (Al<=0, Ca<=1, Na<=0.9, Type<=4) [RHS<=0.8]` | #4054 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4055, #4107, #4116, #4186, #4199, #4200, #4243 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4115, #4173, #4178, #4192, #4225, #4228 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4102 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4064, #4244, #4278 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4065, #4101, #4130, #4202 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4138, #4163, #4174 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4068, #4069, #4095, #4157, #4193, #4206, #4251, #4274 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #4070 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4266 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4204 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4076 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #4237 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4248 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4098 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4229 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #4079, #4080, #4083, #4172 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4272 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #4081, #4271 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4082, #4175, #4176 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4087 `K <- (Ba<=1, Ca<=1, ID<=9, Si<=0.9) [RHS<=0.8]` | #4103, #4259 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4090 `K <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4151, #4219, #4267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4092 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #4093, #4136, #4153, #4211, #4212 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4096 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #4127, #4133 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4142 `K <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4109 `K <- (Ca<=0, ID<=9, Si<=0.9) [RHS<=0.8]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4111, #4257 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4260 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4117, #4167, #4179, #4181 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4187 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #4118, #4159, #4182 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4131 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4126, #4132, #4234 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4128 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #4216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4139 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4268 `K <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4140, #4210 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4141 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4262 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #4150, #4261 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4156, #4275 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4238 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.8]` | #4164, #4168, #4231, #4249 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4165 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4270 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4171 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4180 `K <- (Al<=0.9, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4209, #4230, #4252, #4253 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4265 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4215 `K <- (Al<=0.5, Ca<=0, ID<=9) [RHS<=0.8]` | #4222, #4258, #4264 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4273 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #4254 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4285 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #4333, #4391, #4443 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4286, #4334, #4442, #4572 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4435 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4291, #4413, #4500, #4513, #4520, #4653 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4292, #4414, #4516, #4553, #4654 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4416 `K <- (Al<=0.5, Ca<=3, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4293, #4501, #4519 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4504 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4430, #4506, #4507, #4616, #4652 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4297 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4658, #4659, #4711, #4712 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4298, #4598 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4433 `K <- (Al<=0.5, Ba<=2, Ca<=1, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4299, #4474 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4300, #4395, #4434, #4630, #4673 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4301, #4350, #4407, #4647, #4663, #4693 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4302, #4317, #4319, #4577 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4303 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=0.7]` | #4622, #4623 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4655 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4304, #4336, #4514 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4374, #4376, #4602 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4589, #4633, #4637 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4308, #4455, #4581, #4699 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4310 `K <- (Ca<=0, Fe<=0, ID<=9, Si<=0.9) [RHS<=0.7]` | #4322, #4392, #4447 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4620 `K <- (Al<=0.4, Ca<=0, ID<=6) [RHS<=0.7]` | #4311, #4312, #4313, #4315, #4353, #4422, #4423, #4467, #4468, #4486, #4530, #4542, #4551, #4552, #4683, #4696, #4708, #4709, #4710, #4723, #4730 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4586 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4383 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #4316, #4549, #4578 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4381 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #4318 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4321, #4370, #4421, #4526, #4559, #4606, #4631, #4656, #4714 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4632, #4634, #4642, #4680 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4538 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #4326, #4502, #4534 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4335 `K <- (Ba<=0, Ca<=0, Na<=0.5, Type<=0) [RHS<=0.7]` | #4373, #4375, #4555, #4583, #4584, #4588, #4732 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4337, #4355, #4473, #4487, #4612 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4684 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=0.9) [RHS<=0.7]` | #4338, #4688 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4339 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #4685, #4690 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4686 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=0.9) [RHS<=0.7]` | #4340, #4625 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4626, #4691 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4342 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #4393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4343 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #4362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4344 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4349, #4562, #4646, #4660, #4692 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4351, #4573 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4346 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4499, #4557, #4570 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4352, #4664, #4716 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4547 `K <- (Ca<=0, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4348, #4498, #4719 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4354 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4385, #4462, #4488 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4706 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4399, #4436 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4678 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4400, #4403, #4554 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4360 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #4705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4463 `K <- (Al<=0.9, Ba<=0, ID<=1) [RHS<=0.7]` | #4363, #4624 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4523 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #4365, #4390, #4565, #4574, #4576, #4607 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4366, #4529, #4567, #4575 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4378 `K <- (Ba<=0, Ca<=2, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4601, #4629 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4377 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4368, #4369, #4604 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4371, #4465, #4475, #4484, #4528, #4665, #4666 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4617 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #4372, #4627 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4384 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.9) [RHS<=0.7]` | #4541, #4621 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4550 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4729 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #4387 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4389, #4444, #4452, #4517 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4720 `K <- (Ca<=0, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4396 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4397 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4571 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4398 `K <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=0.7]` | #4635, #4677 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4608 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #4401, #4461, #4481, #4649, #4667, #4668, #4694, #4695, #4718, #4722, #4734 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4609 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #4402, #4700, #4701 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4561 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4404, #4439, #4495, #4564 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4406, #4437, #4460, #4594 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4454 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=2) [RHS<=0.7]` | #4410, #4450 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4412 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4707 `K <- (Al<=0.2, Ca<=1, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4415, #4615 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4483 `K <- (Ba<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4458, #4459 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4429, #4469, #4657 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4540 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=0.9) [RHS<=0.7]` | #4431 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4494 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=0.7]` | #4432, #4479, #4563, #4568, #4603 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4438 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4446 `K <- (Ca<=1, ID<=1, Si<=0.9) [RHS<=0.7]` | #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4453 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #4448, #4449 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4476 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #4464 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4480 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4466, #4478, #4662 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4471 `K <- (Al<=0, Ba<=0, Mg<=0.9) [RHS<=0.7]` | #4611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4477 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4661 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4731 `K <- (Ca<=0, Fe<=0, ID<=6, Na<=0.9) [RHS<=0.7]` | #4490, #4492, #4580 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4491 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4496 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.7]` | #4569, #4600, #4638, #4674 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4497 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4639, #4675 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4724 `K <- (Ba<=0, ID<=2, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4505, #4533, #4539 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4508 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4509 `K <- (Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4590 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4510 `K <- (Ba<=0, ID<=5, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4525 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.2) [RHS<=0.7]` | #4591, #4593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4531 `K <- (Al<=0.2, Ca<=0, ID<=9, Na<=0.5) [RHS<=0.7]` | #4614 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4537 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #4532 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4535 `K <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4704 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4548, #4702 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4558 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4592, #4595, #4670 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4640 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4735 `K <- (Al<=0.2, Na<=0.8, Si<=0) [RHS<=0.7]` | #4644 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4703 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #4681 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4682 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #4698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4687 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5280 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #4736, #4896, #4898, #5242, #5248, #5249, #5392 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #5497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815, #5309 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #5490 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5006 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4742 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5452 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5159, #5190, #5191, #5349 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4775 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4744, #4869, #5285, #5369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5221 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #4745, #4747, #4748, #5086, #5220, #5229, #5238, #5370 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4749 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4922 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4750 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #5225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4914 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #4751, #5087, #5335 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4752 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5089, #5228 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4776 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4753, #5090, #5091 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4999 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4754, #4974, #5101, #5338 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4755 `K <- (Al<=0.8, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4969 `K <- (Al<=0.2, Ca<=2, ID<=9, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4757, #4760, #4841 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4993 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4759, #4968, #5127, #5214 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4975 `K <- (Al<=0.5, Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4761, #4765, #4768, #4842, #4930 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4762 `K <- (Al<=0.7, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5098, #5215, #5216 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4778 `K <- (Ba<=0, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #4764, #5102, #5218 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4766 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5055 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4770 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.9) [RHS<=0.6]` | #4791, #5247, #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4820, #4824, #4951, #5393 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5239 `K <- (Ca<=1, Mg<=0.9, Na<=0) [RHS<=0.6]` | #4773, #4827, #5332 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #5148, #5397 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4777 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #5339, #5340, #5417 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5131 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #4779, #5486 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4881 `K <- (Ba<=1, ID<=7, Si<=0) [RHS<=0.6]` | #4780, #5275, #5402, #5480 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5016, #5276, #5390 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4852, #4868, #4891, #4894, #4902, #4904, #4960, #5033, #5065, #5070, #5072, #5143, #5156, #5158, #5160, #5196, #5245, #5256, #5257, #5258, #5277, #5323, #5377, #5378, #5379, #5380, #5420, #5421, #5449, #5467, #5468, #5469 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #4783 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5079 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #5170, #5207 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4785 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #4961, #5025 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4786 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4945, #5350 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #5473 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4953, #5009, #5262, #5458 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4885, #5019, #5267, #5304, #5305, #5306, #5342 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5396 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4794, #5022, #5237, #5251 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4795 `K <- (Ca<=0, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.6]` | #4813, #4937, #4938, #5017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4825, #5499 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5299 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #4797, #4798, #4802, #4805, #4872, #4873, #4923, #5047, #5112, #5166, #5243, #5290, #5355, #5373, #5374, #5383, #5389, #5406, #5407, #5414, #5493 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4800 `K <- (Ca<=1, ID<=4, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4799, #5375 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4801 `K <- (Ca<=1, ID<=3, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #5233 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4908 `K <- (Al<=0.5, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4806, #4995, #5123 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4917 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #4807, #4919, #5168, #5219, #5226, #5230, #5292, #5341, #5403 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4808 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #5194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4847 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #4809, #4810, #5310, #5311, #5312, #5313, #5314, #5319, #5320, #5321, #5400, #5424 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5268 `K <- (Al<=0.9, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4886 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5235 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #4814 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4816 `K <- (Al<=0, Ba<=1, Ca<=2, Na<=0.5, Type<=4) [RHS<=0.6]` | #4817, #5003, #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4818 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=0.9, Type<=0) [RHS<=0.6]` | #4821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4823, #4950, #5005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4826 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #5073, #5145, #5169 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4828 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #4830, #4924 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4831 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #4925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4832 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #4833, #5282, #5283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #5231, #5482 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4836 `K <- (Al<=0.2, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4936 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #4837, #4909, #4970, #5116, #5126 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4928 `K <- (Ba<=0, Ca<=4, ID<=1, Na<=0.8) [RHS<=0.6]` | #4840, #5284 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4843 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #5202, #5333 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4845 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #4884, #5376, #5418 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4846 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #5024, #5076, #5259, #5317, #5423, #5425 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4848 `K <- (Ca<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #4849, #4867, #5252 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4854, #5358, #5443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4853 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #5146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5149 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4855, #5178, #5444, #5457, #5459 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #4954, #5030, #5062, #5326, #5353 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5367 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4859 `K <- (Ca<=2, Mg<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #5075, #5188, #5470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4860 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #5209, #5210, #5308 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5431 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #4861, #5171, #5273 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4863 `K <- (Al<=0.9, Ca<=1, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #4864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4865 `K <- (Al<=0.9, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #5360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5083 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #4866, #4933 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #4871, #4913, #5408 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5303 `K <- (Al<=0.5, Ca<=0, ID<=3) [RHS<=0.6]` | #4874, #4986, #5078, #5167, #5288, #5382, #5409 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4878 `K <- (Ba<=0, ID<=9, Si<=0) [RHS<=0.6]` | #4907, #5013, #5109, #5274 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #5014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5015, #5266 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #4887, #5174, #5204, #5206 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4890, #4903, #4981, #5366 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5441 `K <- (Al<=0.5, Ca<=3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #4892, #5181, #5440 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5365 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #4893, #5039, #5040, #5046, #5061, #5064 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #4895, #5044, #5060, #5068, #5141, #5347, #5362, #5363 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5018 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #4897, #5271, #5307 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4899 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #4900, #4949, #4962, #5151, #5155, #5246, #5324, #5368, #5381, #5422, #5450, #5471, #5474, #5475 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254, #5264 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5071 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5029 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #4920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4921 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #5372 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4941 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #4929 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4931 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #5012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4964 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #4932 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4935 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5270, #5432 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5316 `K <- (Al<=0, Ca<=1, Si<=0.9, Type<=3) [RHS<=0.6]` | #4948, #5357, #5461 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5451 `K <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=0.6]` | #4952, #5351 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4956 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #5200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5192, #5352, #5446 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4965, #5052, #5386, #5426 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5088, #5212, #5227, #5294, #5336, #5427 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4967 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5211, #5213 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4971 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4972, #5120 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5419 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #4977 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5460 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #4978, #5433 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5385 `K <- (Ca<=1, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #4985, #5356 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4989 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4990 `K <- (Ca<=1, ID<=9, Na<=0, Si<=0.9) [RHS<=0.6]` | #4996, #5113, #5133 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5492 `K <- (Ba<=1, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4994, #5134 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5129, #5476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5000 `K <- (Ca<=2, ID<=1, Na<=0.8, Si<=0.2) [RHS<=0.6]` | #5488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5223 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #5001, #5092, #5295 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5007 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5331 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #5008, #5255 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5010, #5037, #5185, #5348 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5084, #5172, #5236 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5066, #5343, #5361, #5364 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5038, #5042, #5043, #5344, #5345, #5346 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5067 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #5045 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5217 `K <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5048, #5050, #5051, #5430 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5053, #5054, #5371, #5411, #5428, #5429 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #5279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5453 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #5077 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #5197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5093 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5095 `K <- (Ba<=1, ID<=3, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=0.6]` | #5287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5478 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5097, #5104 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5105 `K <- (Ba<=1, ID<=5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.6]` | #5118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5302 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #5106, #5114, #5115, #5117, #5165, #5289 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5495 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #5111 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5132 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5286, #5491 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5140 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5462 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5154, #5466 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5173 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5177 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5179 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5182, #5439, #5442 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5183 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5195 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #5269 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5203 `K <- (Ba<=0, Ca<=6, Mg<=0, Na<=0.9, Si<=0.5) [RHS<=0.6]` | #5205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5222 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #5224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5240 `K <- (Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #5448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5261, #5263 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5291 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #5293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5296 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=9, Na<=0.3) [RHS<=0.6]` | #5297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5404, #5410 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5318 `K <- (Al<=0.2, Ca<=5, Si<=0, Type<=3) [RHS<=0.6]` | #5456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5329 `K <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=0.6]` | #5325 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5412 `K <- (Al<=0.2, Ca<=1, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5436 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5500 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #5525, #5546, #5557, #5590, #5597 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #5509 `K <- (Al<=0.1, ID<=8, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #5537, #5603, #5624, #5628, #5689 | sbilanciata × 5 |
| RHS=K, soglia 0.5 | #5738 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5511 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5528 `K <- (Ca<=1, ID<=8, Mg<=0.9, Na<=0) [RHS<=0.5]` | #5512, #5620, #5639, #5643, #5728, #5739 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5513 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5536, #5543, #5680, #5685 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #5707 `K <- (Ba<=0, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5630, #5634 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5516 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #5571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5517 `K <- (Al<=0.3, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #5532, #5533, #5566, #5569, #5661, #5700, #5718 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5520 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #5695 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5522 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #5579, #5580, #5583, #5615, #5676, #5701, #5703, #5722 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5523 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #5614, #5669, #5675 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5535, #5596, #5679 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5640 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5544, #5621, #5692 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5558 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #5740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5724 `K <- (Al<=0.1, Ca<=4, ID<=4, Na<=0.3) [RHS<=0.5]` | #5559, #5592, #5608, #5741 | sbilanciata × 4 |
| RHS=K, soglia 0.5 | #5710 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5561, #5682 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5562 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.5]` | #5574, #5576, #5577, #5604, #5605, #5612, #5613, #5623, #5625, #5729, #5730, #5731, #5752, #5753 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5575 `K <- (Al<=0.1, Ba<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=0.5]` | #5648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5581 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #5652, #5677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5747 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #5600, #5633, #5706, #5732 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #5606 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #5660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5607 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #5645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5616 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #5650, #5668 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5742 `K <- (Al<=0.1, ID<=8, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #5626, #5693 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5642 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #5629, #5704, #5711, #5715, #5737 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5635 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0) [RHS<=0.5]` | #5644, #5683, #5684, #5708, #5713, #5735, #5745, #5746 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5696 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #5674 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5705 `K <- (Al<=0.7, ID<=9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5755 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #5817 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5821 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #5759, #5764, #5767, #5847 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #5762 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5862, #5872, #5894 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5794 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #5852, #5914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5915 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #5804 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5827 `K <- (Al<=0.1, Ca<=1, ID<=9, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #5876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5831 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #5918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5834 `K <- (Ca<=0, Na<=0, Si<=0.3, Type<=0) [RHS<=0.4]` | #5835, #5838, #5866, #5883 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.4 | #5837 `K <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=0.4]` | #5867, #5902 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5901 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5842, #5843 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5851 `K <- (Al<=0.4, Ca<=1, ID<=5, Na<=0, Si<=0.9) [RHS<=0.4]` | #5878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5917 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #5858 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5929 `K <- (Al<=0, ID<=3, Na<=0.5) [RHS<=0.3]` | #5964, #5976, #5986, #6044, #6060 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #5933 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5938, #5956, #6035 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #6020 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #5949, #6005, #6006, #6007, #6015 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #5950 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #5951, #5969, #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #5982 `K <- (Al<=0, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=0.3]` | #5991, #6056 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5989 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #6047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #6048 `K <- (Al<=0.8, ID<=9, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6062 `K <- (Al<=0.1, ID<=4, Na<=0) [RHS<=0.2]` | #6065, #6081, #6093, #6094, #6130, #6140, #6185, #6186, #6253, #6270, #6271, #6280, #6285 | condizione ridondante × 13 |
| RHS=K, soglia 0.2 | #6156 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #6079, #6157, #6275 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #6169 `K <- (Al<=0.4, Ca<=0, Na<=0, Si<=0.1) [RHS<=0.2]` | #6172, #6188, #6212 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6469 | condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #6479 `Ca <- (Al<=0.9, Na<=0.9) [RHS<=8]` | #6474, #6477 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #6482 `Ca <- (Al<=0.6, Mg<=0.9) [RHS<=8]` | #6483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6487 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6485 `Ca <- (ID<=9, K<=0.4, Na<=0.8) [RHS<=7]` | #6486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6515 `Ca <- (K<=0.9, Na<=0.9, Si<=0.9) [RHS<=7]` | #6488, #6490, #6516, #6530, #6540 | sbilanciata × 5 |
| RHS=Ca, soglia 7 | #6489 `Ca <- (ID<=9, Si<=0.9) [RHS<=7]` | #6519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6492, #6523, #6524, #6528, #6541 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6494 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6500 `Ca <- (ID<=5) [RHS<=7]` | #6506 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6514 `Ca <- (Al<=0.8, Na<=0.3, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6517 `Ca <- (Al<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6525 `Ca <- (Al<=0.2, ID<=6) [RHS<=7]` | #6520 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6529 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #6531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6587, #6601, #6631 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6572, #6593 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6550 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6551 `Ca <- (Al<=0.9, K<=0.3, Si<=0.1) [RHS<=6]` | #6552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6634 `Ca <- (Na<=0.9, Si<=0.2, Type<=4) [RHS<=6]` | #6554, #6567, #6586 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6558 `Ca <- (ID<=9, K<=0.5, Si<=0.6) [RHS<=6]` | #6582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6559 `Ca <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=6]` | #6630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6613 `Ca <- (K<=0.9, Na<=0.9, Si<=0.8) [RHS<=6]` | #6560, #6600, #6608, #6614, #6632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6561 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #6569, #6605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #6566 `Ca <- (ID<=4, Na<=0.9) [RHS<=6]` | #6574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6598 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6596 `Ca <- (Al<=0.9, Ba<=0, Na<=0.9, Si<=0.8) [RHS<=6]` | #6595, #6617, #6618 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6604 `Ca <- (Al<=0.5, K<=0.1, Na<=0.9) [RHS<=6]` | #6599 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6607 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=6]` | #6615, #6633 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6609 `Ca <- (Al<=0.2, Ba<=2, K<=0.8, Si<=0.9) [RHS<=6]` | #6623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6610 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=0.9) [RHS<=6]` | #6624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6611 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.9) [RHS<=6]` | #6612, #6627, #6628 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6622 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #6626 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6636 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #6695, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6637 `Ca <- (Al<=0.9, ID<=4, Na<=0.4) [RHS<=5]` | #6737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638, #6807 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6796 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #6639, #6740 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6830 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #6644, #6673, #6763, #6789 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6647, #6686, #6694, #6769 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6659, #6672, #6701, #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6650, #6717 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6826, #6827, #6828 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6710, #6712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6658 `Ca <- (Al<=0.2, K<=0.9, Si<=0) [RHS<=5]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6661 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #6662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6742, #6750, #6783, #6785, #6794, #6802 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6677, #6781 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6777 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6666, #6674, #6764 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6668 `Ca <- (ID<=9, K<=0.5, Si<=0.2) [RHS<=5]` | #6723, #6821 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6669 `Ca <- (ID<=9, K<=0.4, Si<=0.3) [RHS<=5]` | #6724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6705 `Ca <- (ID<=9, K<=0.1) [RHS<=5]` | #6670 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6676, #6833 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6679, #6681 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6682 `Ca <- (Al<=0.5, K<=0.9, Na<=0.9, Si<=0.3) [RHS<=5]` | #6767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6683, #6685, #6706, #6759, #6778, #6792, #6825 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6786 `Ca <- (K<=0.9, Na<=0.6, Si<=0.2) [RHS<=5]` | #6684, #6768, #6831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6696 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #6691 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6699 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6806 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6760, #6801 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6711 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #6714, #6779, #6787, #6832 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6747 `Ca <- (ID<=9, K<=0.4, Na<=0.7, Si<=0.9) [RHS<=5]` | #6715 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6754, #6758 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6720 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #6753 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6727 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #6725, #6726 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6738 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #6823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6744 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #6745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6755 `Ca <- (Al<=0.3, Ba<=0, Na<=0.9, Si<=0.9) [RHS<=5]` | #6756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6765 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6808 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6803 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #6810 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6813, #6816 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6811 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6904 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #6835, #6856, #6872, #6936, #6966, #6967, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6837, #6902, #6960, #6971, #7014 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #6838 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #6845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6905 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #6840, #6968, #7017 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6844 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=4]` | #6934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6939 `Ca <- (K<=0.8, Mg<=0.7, Si<=0.9, Type<=4) [RHS<=4]` | #6846, #6858, #6899, #6962 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6976 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6985 `Ca <- (Ba<=2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=4]` | #6848, #6857, #6860, #6885, #6886, #6919, #6933, #6938, #6961, #6963, #6987, #7009 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6852 `Ca <- (Mg<=0.9, Si<=0.1, Type<=4) [RHS<=4]` | #6861, #6906, #6965, #6970 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6853 `Ca <- (Ba<=2, Mg<=0.9, Na<=0.3, Type<=2) [RHS<=4]` | #7002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6956 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6949 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.4, Type<=1) [RHS<=4]` | #6862, #6907 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6943 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #6865 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911, #6975 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6912, #6992 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6988 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #6876 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6878 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.1) [RHS<=4]` | #6903, #6941 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6880 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #6993, #6994 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6890 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=4]` | #7008 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6891 `Ca <- (K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6979 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #6895, #7006 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6896, #6898, #6977, #6980 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6908 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6946 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.5, Type<=0) [RHS<=4]` | #6914 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923, #7012 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6964 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #6922 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6924 `Ca <- (ID<=9, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6937 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6930 `Ca <- (Al<=0.1, ID<=7, Si<=0.9, Type<=0) [RHS<=4]` | #6981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7021 `Ca <- (Al<=0, ID<=9, Na<=0.9) [RHS<=3]` | #7192, #7200 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7075 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7023 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7025 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7027 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #7030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7028, #7213, #7277, #7331, #7347, #7422, #7487 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7468 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=3]` | #7031, #7064, #7071, #7228, #7231, #7322, #7439 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7033 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #7295 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7035 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #7054, #7461 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7037 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7220, #7340, #7418 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7038 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7344 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7081, #7083, #7127, #7169, #7360, #7365, #7476 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7324, #7417, #7424 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7271, #7336, #7423 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7253 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=3]` | #7045, #7094, #7095, #7194, #7227, #7255, #7264, #7297, #7298, #7299, #7474 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7046, #7167, #7170, #7174, #7175, #7177, #7278, #7280, #7408 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047, #7282 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7252 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7176, #7284, #7368, #7412 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7049 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7383 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #7050, #7055, #7059, #7125, #7292, #7407 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7051 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #7052, #7118, #7405 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7058, #7294, #7404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7395 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7287 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7139 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #7061, #7140, #7149 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7375 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7099, #7197, #7354, #7358, #7377, #7381, #7391 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7142, #7235, #7273 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7066 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=3]` | #7311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7165 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #7067, #7164 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7409 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7068, #7171 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7069 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #7072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7376 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.9, Type<=3) [RHS<=3]` | #7070, #7274, #7425 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7076 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #7082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7079 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7367, #7470 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7080, #7181 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7084 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #7085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7087 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #7343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7089 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7145 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7093, #7168, #7325, #7420, #7479 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7199 `Ca <- (Al<=0.5, Mg<=0.3, Si<=0) [RHS<=3]` | #7096, #7337, #7390, #7426, #7483 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7097, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7212 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7100, #7184 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7216, #7217 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7104, #7224, #7225, #7379 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7107 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #7108, #7210, #7211, #7218 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7356 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #7110 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7112 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #7222 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7288 `Ca <- (ID<=9, K<=0.2, Na<=0.8, Si<=0.9) [RHS<=3]` | #7119, #7289 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7122 `Ca <- (ID<=9, Na<=0.9, Si<=0.2, Type<=0) [RHS<=3]` | #7269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7124 `Ca <- (ID<=9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #7293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7256 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=3]` | #7126, #7229 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7129 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #7429 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7135 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #7137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7138 `Ca <- (Al<=0.1, K<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7204, #7450 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7146 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7161 `Ca <- (K<=0.9, Mg<=0.9, Na<=0) [RHS<=3]` | #7335, #7378, #7486 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7380, #7471 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7309 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #7166, #7305, #7308, #7310 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7254 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=3]` | #7173 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7465 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=3]` | #7178 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7179, #7186, #7245 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7180, #7281 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7182, #7185, #7364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7300 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.2, Type<=4) [RHS<=3]` | #7183, #7369 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7397 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7193 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #7396 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7196 `Ca <- (Al<=0.4, Mg<=0.9, Si<=0) [RHS<=3]` | #7341, #7357, #7419 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7203 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7205 `Ca <- (Al<=0.2, K<=0.2, Na<=0.8, Si<=0.9, Type<=0) [RHS<=3]` | #7206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7351 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7207 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7250, #7318 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7302, #7415, #7477 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7233 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=3]` | #7416, #7440, #7444 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7234 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7237 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7238 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7241, #7243, #7473, #7475 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7436 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7242, #7247, #7432 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7244 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.9, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7307 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=3]` | #7246, #7306 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7248 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #7251, #7317 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7319 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=3]` | #7249, #7323 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7263 `Ca <- (ID<=9, K<=0.3, Na<=0) [RHS<=3]` | #7460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7266 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #7402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7267 `Ca <- (Al<=0.6, ID<=9, Si<=0.3, Type<=0) [RHS<=3]` | #7401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7403 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Si<=0.5) [RHS<=3]` | #7268, #7400 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7279 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #7285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7290 `Ca <- (ID<=9, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=3]` | #7291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7478 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7442 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.6) [RHS<=3]` | #7304, #7320 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7312 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.9, Type<=4) [RHS<=3]` | #7313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7315 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7321 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=0.9, Type<=3) [RHS<=3]` | #7413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7326 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Type<=0) [RHS<=3]` | #7362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7333 `Ca <- (Al<=0.8, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7485 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #7338 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7366 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7385 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7398 `Ca <- (Al<=0.1, ID<=9, K<=0.3, Si<=0.7) [RHS<=3]` | #7399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7414 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7433 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=3]` | #7435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7539, #7696, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7490 `Ca <- (Al<=0, ID<=4, Na<=0.9) [RHS<=2]` | #7642, #8098, #8285 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7492 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #7887, #8037 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7496 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #7495, #7906, #7956 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7497 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7499 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7785, #7862, #7960 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7911 `Ca <- (Al<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7500, #7982, #8193 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7501 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0) [RHS<=2]` | #7579, #7623, #7678, #7831, #7903, #7971, #8046, #8059 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7915 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #7505, #7526, #7636, #7731, #7853, #7905, #7919, #8198, #8288, #8290 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7506, #7575, #7733, #7784, #7791, #7946, #8201, #8202 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7508 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7645 `Ca <- (Al<=0.5, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7509 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8036 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=0.9) [RHS<=2]` | #7510, #8038, #8233 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8060 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #8241 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8247 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Si<=0.7) [RHS<=2]` | #7513 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8248 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #7514, #8061 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7520 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.9) [RHS<=2]` | #8088 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7523 `Ca <- (Al<=0.8, Ba<=1, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7524 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7792 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #7527, #7528, #7620, #7709, #7713, #7732, #7795, #7799, #7821, #8016, #8081, #8144, #8286, #8292 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #7743 `Ca <- (Ba<=0, Fe<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7531, #7532, #7674, #8311 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7658 `Ca <- (Al<=0.1, Ba<=1, K<=0, Na<=0.7, Si<=0.5) [RHS<=2]` | #7533 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8298 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7534, #7535 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7538 `Ca <- (Ba<=1, ID<=2, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7888, #8300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #7618, #7626, #7635, #7657, #7808, #8001, #8003, #8004, #8009, #8010, #8041, #8042 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #7543 `Ca <- (Al<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #7869, #8007 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7815 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #7545, #8020, #8316, #8317 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7547 `Ca <- (Al<=0.5, K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7619, #7622, #7793, #7794, #8019, #8045, #8199, #8283 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7554 `Ca <- (ID<=9, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #7665, #8186, #8320 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7555 `Ca <- (ID<=9, K<=0.9, Mg<=0, Si<=0.2) [RHS<=2]` | #7813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7557 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #8073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7812 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #7559, #7561, #7578, #7584, #7712, #7714, #7715, #7823, #7896, #7920, #7925, #7979, #8015, #8072, #8079, #8080, #8085, #8138, #8219, #8236, #8259, #8289, #8312 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7564 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7700 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7566, #7716 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7963 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7567, #7787, #8161 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7568 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #8149, #8162 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7570 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8258 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7770, #8215 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7572 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=2]` | #7583, #7724 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7904, #7953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7576, #7789 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7580 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7582, #7782 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7958 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7614 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7586, #7587, #7606, #7610, #7612, #7615, #7740, #7948, #7967, #7968, #7970, #8165 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7685 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7588, #7766 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7684 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7589, #7765 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7881 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #7591 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8175 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #7592, #7593, #8177 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7594, #8181, #8183 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7597 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #7595, #7596, #7754, #7820 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7601 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #7755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7602 `Ca <- (Ba<=1, K<=0.5, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=2]` | #7605, #7694 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7604 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7607 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7608, #7609, #7959, #7961, #8056 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7826 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7613, #7966, #7969 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8008 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #7624, #7629, #8011 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8013 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #7633 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8014 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #7634 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7780, #8115 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7640 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.9) [RHS<=2]` | #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8106 `Ca <- (Al<=0.5, ID<=1, Si<=0.9) [RHS<=2]` | #7643, #7748, #7891, #8235 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7654, #7840, #7987, #8148 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #8096, #8146 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #8147 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7652 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7999 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8224 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7659, #7661, #7663, #8171, #8225, #8230 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8252 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.4) [RHS<=2]` | #7660, #8256, #8321 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7662, #8250 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8101 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #7666, #8062 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7668 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #7669, #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7672 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7736, #7764 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7692 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7673, #7675, #7687, #7693, #7741, #7768 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #7689, #7735, #7759, #8074, #8308, #8313 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7681 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=2]` | #7679, #7682, #7690, #7763 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7680 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #8167 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7683 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7706, #7719, #8150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7686 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7734 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7691, #7854, #8267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7695 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #7769 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7701 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8216 `Ca <- (Al<=0, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #7703, #8076 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7860 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.1) [RHS<=2]` | #7707 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #8282 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7718, #7720, #8279 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7723 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7722 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8139 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7739 `Ca <- (Al<=0.4, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7744 `Ca <- (Ba<=1, Fe<=0, ID<=2, Na<=0.9, Si<=0.2) [RHS<=2]` | #7817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7746, #7985 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7750 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7749, #7762, #8119 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7751 `Ca <- (K<=0.9, Mg<=0.7, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7760, #7761 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7767 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8176 `Ca <- (ID<=4, K<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #7753 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7829 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7756, #8067, #8172 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8222 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7771, #7923, #7924, #8220, #8260, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7837 `Ca <- (Ba<=1, ID<=9, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7772, #7988 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773, #8114 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7775 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #8053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7776 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.6, Type<=2) [RHS<=2]` | #8052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7777 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #8264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8265 `Ca <- (Al<=0.5, Ba<=1, K<=0.7, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7778, #8205 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7783, #7857, #8195 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786, #7864 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7788 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #7965, #8151 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7790, #8263 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7798 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #7811, #8077, #8223 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7809, #8160 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #8078 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7865 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7825, #8058, #8135 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7830 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7832, #8092, #8093 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7836 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7986, #8116, #8254 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7839 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7842 `Ca <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=2]` | #7844, #7845 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7843 `Ca <- (Ba<=1, ID<=9, Mg<=0.9, Na<=0, Si<=0.9) [RHS<=2]` | #8000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7846 `Ca <- (Ba<=1, ID<=9, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #7873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7850 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #8269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7852 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8164 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8118, #8121, #8122 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8123, #8206, #8266 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #8050, #8054, #8120, #8270 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8185, #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7880 `Ca <- (Al<=0.7, ID<=2, Na<=0.9, Si<=0.2) [RHS<=2]` | #8174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #8301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7981 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #7894, #7974 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7897 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #8280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8068 `Ca <- (Ba<=0, ID<=7, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7908, #8069, #8070, #8071 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8104 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #7927 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7929 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7932, #8090 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7933 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8089, #8091, #8094 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8187 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #7937 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7951 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #7945, #7973, #8156 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7950 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.9, Si<=0.2) [RHS<=2]` | #7972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7964 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=2]` | #8075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7990 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7995 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #7997, #7998 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8024 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.9, Si<=0.7, Type<=3) [RHS<=2]` | #8026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8040 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8203 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8055 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #8057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8066 `Ca <- (Al<=0.1, Ba<=0, ID<=4, Si<=0.5) [RHS<=2]` | #8253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8082 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8083, #8084 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #8239 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8134 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #8133 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #8129, #8136 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #8113, #8130 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8117 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #8127, #8128, #8137 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8126 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #8131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8152 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8154 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=4) [RHS<=2]` | #8166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8157 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.1, Type<=4) [RHS<=2]` | #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #8278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8204 `Ca <- (Al<=0.9, Ba<=1, K<=0.4, Mg<=0.1, Na<=0.9, Type<=2) [RHS<=2]` | #8207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8271 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8208 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8232 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Si<=0.4) [RHS<=2]` | #8234, #8249 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8255 `Ca <- (Ba<=1, ID<=7, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #8257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #8276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8284 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.3) [RHS<=2]` | #8291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8305 `Ca <- (Al<=0.8, ID<=8, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #8306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9151 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #8402, #9033, #9129 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8452 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8331 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #8453 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8351, #8356, #8362 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #8619, #9266, #9295 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8334 `Ca <- (Al<=0.1, ID<=4, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8499, #8512, #8519, #9420 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8336 `Ca <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8595, #9018, #9175 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8337, #8415 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8338 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #8494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8339 `Ca <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #8350, #8651, #8978, #8985 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8608 `Ca <- (Al<=0, ID<=9, Mg<=0.6, Na<=0.5) [RHS<=1]` | #8340, #8786, #9066, #9340 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8346 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=1]` | #8344, #8361 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8616 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #8345, #9015, #9259, #9296 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8459 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9043 `Ca <- (Ba<=1, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #8348, #8604 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8983 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #8352, #8360 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8358 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #9042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9292 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #8359, #8982, #8987, #9016, #9017, #9099 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9374 `Ca <- (Al<=0.1, ID<=3, K<=0.9, Si<=0.9) [RHS<=1]` | #8363 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9384 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #8364, #9388 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8366 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #8522, #8523, #8524, #8525 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8380 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8433, #9029, #9373 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8381 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8386, #9234 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9240 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #8382, #8869, #8870, #8892, #9167, #9172, #9243 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8383 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8384, #9039 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #8413, #8667, #8685, #9026 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8389 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=0.9, Type<=0) [RHS<=1]` | #9260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8391 `Ca <- (ID<=5, K<=0.9, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #9262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8392, #9271, #9272, #9275, #9276, #9277 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8970 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.9) [RHS<=1]` | #8393, #8971, #8972, #9084, #9085, #9343, #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8394 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8417, #9361, #9364 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8398 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8395, #8400 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9014 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8409, #8421 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8399 `Ca <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.4) [RHS<=1]` | #8404, #8405 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9032 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8401, #8410 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8403, #8431, #9063, #9178 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9036 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8406 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8412 `Ca <- (Al<=0.5, Ba<=0, ID<=3, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=1]` | #8414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8418, #8420 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8419 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8424, #8479, #8556, #8572, #8573, #8579, #8580, #8586, #8719, #8721, #8723, #8727, #8729, #8807, #9083, #9183, #9185, #9186, #9206, #9463 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #9062 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #8429 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #9327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8435 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8611, #9098, #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8442 `Ca <- (ID<=6, K<=0.7, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8439, #8441, #9088 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8443, #8653, #8977, #8984, #8986 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8444 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8446, #8635 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8449 `Ca <- (ID<=9, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8445, #8636, #9091 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8993 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8447 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9021 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #8455, #8597 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8456 `Ca <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #8596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8458 `Ca <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #8598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8464 `Ca <- (ID<=8, K<=0.9, Mg<=0, Si<=0.1) [RHS<=1]` | #8460, #8465, #8675, #8686 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8469 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #8471, #8699, #8974, #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #8470, #8707, #8757, #8781, #9108, #9365, #9369 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #9287 `Ca <- (K<=0.3, Mg<=0.9, Na<=0.3, Si<=0) [RHS<=1]` | #8476, #8744 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8958 `Ca <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #8480, #8742, #8743, #8752, #8780, #9461 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8484 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=0.9) [RHS<=1]` | #9210, #9212 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8485 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8749 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8486, #8544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8487 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8935 `Ca <- (K<=0.9, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #8489, #8552, #8790, #8791, #8792, #8793, #8794, #8795, #8873, #8874, #8875, #8936, #8937, #8966, #9119, #9121, #9250, #9251, #9353, #9354, #9356, #9399, #9444, #9450, #9472, #9478 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #9467 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=1]` | #8490, #9219, #9470 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9390 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #8500, #8502, #8520 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8501 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9396 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #8510 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9389 `Ca <- (Al<=0.3, ID<=9, K<=0.1, Si<=0.1) [RHS<=1]` | #8511, #8706 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527, #8814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8821 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #8528, #9302 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8826 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8830 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8530 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8831 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #8531 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8865 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #8534, #8852 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8854 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #8535, #8816 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8537 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8841 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8538 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8858 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.5) [RHS<=1]` | #8539 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #9309 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8797 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8553, #8887 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9273 `Ca <- (K<=0.1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #8554, #8880, #8881, #8885 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8946 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #8568, #8571, #8712, #8800, #8801, #8907, #8912, #8917, #8919, #8951, #9160, #9199, #9225, #9412, #9439, #9446 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8576 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #8585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8934 `Ca <- (K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8577, #8631, #9189, #9194, #9288, #9479, #9480, #9482 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8944 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #8583, #9187 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8584, #8717 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8601 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8603, #9368 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8607 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8617 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9073, #9180 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9095 `Ca <- (ID<=1, K<=0.8, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8621, #8680, #9007, #9107, #9231, #9265, #9278, #9321 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8623 `Ca <- (ID<=9, K<=0.9, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8627 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8626, #8711 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9105 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8629, #8990 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8637 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=1]` | #8633, #8640 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8691 `Ca <- (Al<=0.8, ID<=9, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #8638 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8641, #8655, #8656 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8976 `Ca <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8644, #8648, #9004 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8645 `Ca <- (Al<=0.6, ID<=8, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9106 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8649, #8658, #8988 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8650 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8994 `Ca <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8652 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8654 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8660 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #8665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8688 `Ca <- (Al<=0.5, ID<=9, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8661, #8690, #8698 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8662, #8673 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8663 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8997 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #8668, #8999 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8669 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9254 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8670, #8672 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8671 `Ca <- (Al<=0.3, ID<=7, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=1]` | #9090 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8692 `Ca <- (Al<=0.7, ID<=4, K<=0.9, Mg<=0.2, Si<=0.3) [RHS<=1]` | #9001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8693 `Ca <- (Al<=0.8, ID<=4, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8740, #8893, #9462 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9050 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #8718, #8726, #8775, #8842, #9350, #9411 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8782, #8804 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8731 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8732 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #8733, #8895 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8735, #8736, #8894, #8896 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8741 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #8737, #8753 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8746, #8897, #9471 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8771, #8772 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8756, #9147 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8957 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #8758, #8762, #9127 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8760 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8768 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8764, #9150 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #9146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9120 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #8766 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9314 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9441 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.1, Si<=0.3) [RHS<=1]` | #8785 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8787 `Ca <- (Al<=0.8, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8798 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #8911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8805 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=1]` | #9204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8855, #9349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8811 `Ca <- (Al<=0.9, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=1]` | #8829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8818 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8833, #8843, #8849 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8820 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.4) [RHS<=1]` | #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8823 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9139 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #8837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8839, #8864, #9123 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #8844, #8848 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #9216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9431 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8860 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8862 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #9218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9382 `Ca <- (Al<=0.8, ID<=1, K<=0.3, Si<=0.9) [RHS<=1]` | #8868, #8975, #9023, #9166, #9394, #9397, #9398 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8890 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #8871, #8923, #8927 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8908 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8910 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8878, #8922, #8926 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8879 `Ca <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8925 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8924 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9232 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #8891, #9322, #9323, #9391 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8898 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #8903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8916 `Ca <- (Al<=0.3, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8899, #9089 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8900 `Ca <- (Al<=0.2, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8901 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8902 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8921, #8929 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8906 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9460 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #8909 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9011 `Ca <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=1]` | #8918 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9475 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8931, #9476, #9477 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8940 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #8941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8979 `Ca <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8980, #9261 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9008 `Ca <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #8996, #9000 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9005 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #9006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9264 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9010 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9445 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #9013 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9030 `Ca <- (Ba<=1, ID<=3, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #9297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9038 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #9333, #9357 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9040 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=1]` | #9334 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9044 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #9177, #9228 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9096 `Ca <- (ID<=2, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=1]` | #9097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9101 `Ca <- (ID<=3, K<=0.9, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #9247 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9116 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.9) [RHS<=1]` | #9130 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #9118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9133 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #9125, #9134, #9143, #9164, #9306, #9315 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9126 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #9141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9131 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=1]` | #9132, #9155, #9307, #9351 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9152 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9159 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9205 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Si<=0.6, Type<=3) [RHS<=1]` | #9211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9213 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #9214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9230 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #9242, #9383 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #9233 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9237 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9244 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #9310 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9281 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #9285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9283 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9286 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #9419, #9421 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9316 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #9317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9328 `Ca <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.9) [RHS<=1]` | #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9332 `Ca <- (Ba<=0, ID<=9, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #9339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9335 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9336, #9358, #9359, #9360 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9403 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9378 `Ca <- (Al<=0.3, ID<=9, K<=0, Si<=0.3) [RHS<=1]` | #9386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9408 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #9409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9447 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #9424 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9683 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #9489, #9610, #9620 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9493, #9523, #9542, #9543, #9913, #9988 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #9509 `Ca <- (Al<=0.8, ID<=9, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #9918, #9924 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9952 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #9705, #9750, #9751, #9753, #9756, #9764, #9765, #9767, #9773, #9956 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9708 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=0]` | #9709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9711 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #9712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9760 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #9766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9855 `Ca <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9934 `Ca <- (ID<=1, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9960 `Ca <- (Ba<=1, ID<=9, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #9967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10006 `Ba <- (RI<=0.9) [RHS<=3]` | #10001, #10003, #10005, #10007, #10009 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030, #10040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10080 `Ba <- (K<=0.9, Na<=0.9, Si<=0) [RHS<=2]` | #10012, #10111, #10218 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10013 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #10026, #10129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10032, #10069, #10181 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10231 `Ba <- (Ca<=4, Na<=0, Si<=0.9) [RHS<=2]` | #10016, #10109 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10203 `Ba <- (Al<=0.1, K<=0.7, Na<=0.9) [RHS<=2]` | #10022, #10205 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10023 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #10045, #10046 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10110 `Ba <- (Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #10028, #10208 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10031 `Ba <- (Al<=0, Si<=0.9, Type<=1) [RHS<=2]` | #10041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10033 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #10212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10034 `Ba <- (Ca<=3, Mg<=0.7, Na<=0.9, Si<=0.9) [RHS<=2]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10091, #10140 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10036, #10049, #10084, #10094, #10190, #10211, #10214 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10037 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #10112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10165 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.9) [RHS<=2]` | #10038, #10061, #10062, #10095, #10104, #10119, #10146, #10147, #10168, #10213, #10248 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10039 `Ba <- (Ca<=1, K<=0.8, Na<=0.9, Si<=0.3) [RHS<=2]` | #10087, #10107 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10171 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=0.9) [RHS<=2]` | #10042, #10088, #10100, #10125 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043, #10044 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10048, #10059, #10158, #10173, #10201, #10244 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10217 `Ba <- (Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10050, #10073, #10081, #10097, #10114, #10167, #10185, #10189, #10192, #10193, #10249 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10219 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10051, #10150, #10239 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10220 `Ba <- (K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10067, #10068, #10113, #10132, #10141, #10149 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10143 `Ba <- (Ca<=4, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10116 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086, #10126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10056 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #10071 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10133 `Ba <- (Al<=0.4, K<=0.9, Na<=0.7, Si<=0.5) [RHS<=2]` | #10057, #10085 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10186 `Ba <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10058, #10082, #10172, #10209, #10227 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10060 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #10179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10063 `Ba <- (Al<=0, Mg<=0.9, Type<=1) [RHS<=2]` | #10222, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10064 `Ba <- (Ca<=2, ID<=9, Si<=0.7) [RHS<=2]` | #10066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10072 `Ba <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.6) [RHS<=2]` | #10083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10079 `Ba <- (K<=0.2, Na<=0.9, Si<=0.9) [RHS<=2]` | #10074, #10221, #10236 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10142, #10237, #10238 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10228 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #10092, #10210 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10216 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #10099 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10102 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10103 `Ba <- (Al<=0, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #10182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10105 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #10106, #10180, #10184 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10118, #10123, #10170, #10204 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10121 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10223 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #10124, #10175, #10177, #10195, #10196, #10197, #10226 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10131 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #10128, #10130 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10137 `Ba <- (K<=0.9, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #10136, #10138, #10139 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10144, #10157 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10151 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10156 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #10187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10160 `Ba <- (Al<=0.9, ID<=9, Si<=0.9) [RHS<=2]` | #10247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10206 `Ba <- (Al<=0.4, K<=0.1, Na<=0.9) [RHS<=2]` | #10199, #10200 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10250 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #10251, #10679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10607 `Ba <- (Ca<=1, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10256, #10355, #10518, #10623 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10288 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #10258, #10319, #10393, #10444, #10553 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10671 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10415 `Ba <- (K<=0.9, Na<=0.1, Si<=0.1) [RHS<=1]` | #10261, #10675 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10413 `Ba <- (K<=0.9, Na<=0.6, Si<=0) [RHS<=1]` | #10264, #10383, #10390, #10414, #10548, #10573, #10639 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10266 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #10505 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10367 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.9) [RHS<=1]` | #10268, #10315, #10316, #10465, #10500, #10658 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10270, #10280, #10289, #10290, #10310, #10372, #10375, #10382, #10450, #10519, #10562, #10567, #10685, #10687 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10271, #10286, #10299, #10320, #10335, #10346, #10350, #10352, #10353, #10396, #10399, #10402, #10403, #10416, #10418, #10420, #10429, #10431, #10433, #10497, #10526, #10539, #10540, #10541, #10570, #10584, #10585, #10599, #10600, #10608, #10613, #10627, #10648 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10274 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #10598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10276, #10277, #10625 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10528 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10597, #10630, #10632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10612 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #10282, #10294, #10473, #10659 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10391 `Ba <- (Ca<=1, K<=0.4, Mg<=0.9, Si<=0.4) [RHS<=1]` | #10284, #10440 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10291, #10321, #10330, #10447, #10507, #10605, #10688 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10293, #10354, #10503 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10506 `Ba <- (Al<=0.9, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10296, #10305, #10329, #10334, #10511, #10618, #10660, #10661 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10297 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10304, #10306, #10472, #10509, #10611 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10322, #10361, #10365, #10412, #10621, #10652, #10653, #10655 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #10303 `Ba <- (Ca<=2, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10373, #10686, #10689 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10311, #10362, #10462, #10555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10363 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10312, #10463, #10466, #10470, #10502 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10468 `Ba <- (Al<=0.4, ID<=9, Na<=0.7, Si<=0.9) [RHS<=1]` | #10313, #10475 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10366 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #10314, #10457, #10458, #10459, #10464 | sbilanciata × 5 |
| RHS=Ba, soglia 1 | #10317 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #10529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10620, #10646 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10323 `Ba <- (Al<=0.9, ID<=9, K<=0.9, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10428, #10546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10579 `Ba <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=1]` | #10324, #10453, #10456, #10603, #10656 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10325 `Ba <- (Al<=0.1, ID<=4, Na<=0.9, Type<=0) [RHS<=1]` | #10460, #10520 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10326, #10461, #10683 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10377 `Ba <- (Ca<=0, ID<=9, Si<=0.5) [RHS<=1]` | #10327, #10368, #10378, #10477, #10478, #10479, #10684 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10524 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #10331, #10454, #10484, #10568 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10332 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #10333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10445, #10631 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10340 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #10425 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10409 `Ba <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10343, #10426, #10449 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10344, #10400, #10401, #10404, #10427, #10543 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10345 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #10581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10668 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #10347, #10395, #10421 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10669 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #10348, #10610 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10517 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #10351, #10499, #10572, #10586, #10588, #10601, #10666 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10359 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10360 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10501 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10513 `Ba <- (Al<=0.1, Ca<=0, Na<=0.9) [RHS<=1]` | #10370, #10436, #10437, #10534, #10566, #10592, #10615, #10628, #10645 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10387, #10633 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493, #10554 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10384 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #10392, #10405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10549 `Ba <- (K<=0, Si<=0, Type<=4) [RHS<=1]` | #10385, #10676 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10643 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #10397, #10398, #10417, #10419, #10422, #10423, #10424, #10430, #10535, #10536, #10537, #10538, #10542 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10410 `Ba <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #10441, #10637 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10521 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10504 `Ba <- (Al<=0.4, K<=0.9, Na<=0.6, Si<=0.2) [RHS<=1]` | #10432 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10515 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #10434 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10667 `Ba <- (Ca<=0, Na<=0.9, Si<=0.1) [RHS<=1]` | #10435 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10442 `Ba <- (Al<=0, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10492 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #10448, #10596 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10545 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #10452, #10604, #10657 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10467 `Ba <- (Al<=0.4, ID<=6, Na<=0.8, Si<=0.9) [RHS<=1]` | #10650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10474 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10480 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #10476, #10642 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496, #10681, #10682 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10487 `Ba <- (Ca<=1, ID<=9, K<=0.7, Na<=0.4) [RHS<=1]` | #10522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10514 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #10498, #10583, #10587 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10523, #10550 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10552 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10532, #10644 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10654 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10563 `Ba <- (ID<=8, K<=0.1, Mg<=0.9) [RHS<=1]` | #10602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10640 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10641 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #10651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10690 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #10751, #10853 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10694 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #10695, #10708, #10859 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10696 `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10755, #10801, #10903 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10698 `Ba <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0]` | #10889 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10699 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #10783, #10828, #10884 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10701 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #10797, #10867, #10887 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10705 `Ba <- (ID<=2, K<=0.9, Si<=0) [RHS<=0]` | #10814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10706 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #10728, #10729, #10738, #10747, #10823, #10845, #10902, #10905, #10906, #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10712 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #10781, #10840 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10714 `Ba <- (Al<=0.2, K<=0.3, Na<=0.8, Si<=0) [RHS<=0]` | #10717, #10791, #10841, #10885 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #10715 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #10888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10716 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #10774, #10777, #10796, #10824, #10871, #10872, #10879, #10883 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10720 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #10761, #10762, #10782, #10819, #10836, #10929 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10739 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Type<=0) [RHS<=0]` | #10924, #10931 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10798 `Ba <- (Al<=0.2, Ca<=1, ID<=8, Na<=0.8, Si<=0.1) [RHS<=0]` | #10752, #10753, #10768, #10799, #10846 | sbilanciata × 5 |
| RHS=Ba, soglia 0 | #10754 `Ba <- (Al<=0.3, ID<=6, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10769, #10800, #10847 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10860 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #10756, #10771 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10763 `Ba <- (Al<=0.3, ID<=3, Mg<=0.9, Na<=0) [RHS<=0]` | #10910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10764 `Ba <- (Al<=0.3, Ca<=1, ID<=6, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=0]` | #10766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10770 `Ba <- (Al<=0.5, ID<=2, K<=0.9, Mg<=0.2, Si<=0.1) [RHS<=0]` | #10765, #10767, #10848 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10914 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #10802, #10915 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10822 `Ba <- (Al<=0.1, Na<=0, Si<=0.6, Type<=0) [RHS<=0]` | #10803, #10880, #10904 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10812, #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10817 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.9, Si<=0.8) [RHS<=0]` | #10821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10843 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #10881, #10901 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10863 `Ba <- (Al<=0.3, ID<=2, K<=0.9, Si<=0.1) [RHS<=0]` | #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10941 `Fe <- (Ba<=9) [RHS<=1]` | #10935, #10937, #10939, #10940, #10943 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #10946 `Fe <- (Al<=0.5, ID<=4, Na<=0.9) [RHS<=0]` | #10947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #11109, #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10952 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #10951, #11055 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10953 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #10956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10999, #11011, #11114 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #10955 `Fe <- (Al<=0.5, Na<=0.8, Si<=0.2) [RHS<=0]` | #10969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10957 `Fe <- (Al<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10968, #10975, #10983, #11061 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #10958 `Fe <- (Mg<=0.1, Na<=0.9) [RHS<=0]` | #11118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #11136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10966 `Fe <- (Al<=0.2, Na<=0.9, Type<=2) [RHS<=0]` | #10962, #11030, #11042, #11043 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11117 `Fe <- (Al<=0.5, ID<=9, Mg<=0.9, Type<=0) [RHS<=0]` | #10963, #11037, #11071 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #10972, #10980, #10992, #11010, #11121, #11146, #11150 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10973 `Fe <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0]` | #11050, #11107, #11143 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10976 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #10984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #10979, #11015, #11049 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11059 `Fe <- (Al<=0.2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #10981, #11068, #11111 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11057 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #10986, #11073, #11079, #11138 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11102 `Fe <- (ID<=9, Mg<=0.9, Na<=0.8) [RHS<=0]` | #10987, #11063, #11100 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10988 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #11021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11076 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #10989, #11034, #11039 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11033 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #10990, #11040, #11089 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10991, #11120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #10993, #11064, #11127, #11129, #11142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11132 `Fe <- (Ca<=2, ID<=9, Si<=0.6, Type<=0) [RHS<=0]` | #10994, #11004, #11062, #11110, #11128, #11130, #11165 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11003 `Fe <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=0]` | #10995, #11002, #11131 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10996 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #11045, #11141 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11054 `Fe <- (Na<=0, Si<=0.9, Type<=1) [RHS<=0]` | #11000, #11001, #11013, #11029 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #11005 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11092 `Fe <- (ID<=9, Mg<=0.9, Si<=0.1) [RHS<=0]` | #11008, #11086 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11134 `Fe <- (Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=0]` | #11009, #11016, #11137, #11139, #11144 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #11012, #11122 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11019 `Fe <- (Al<=0.4, ID<=6, Mg<=0.9) [RHS<=0]` | #11020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11025, #11067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11069 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #11035, #11090 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11083 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #11046 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11077 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #11047, #11123, #11125, #11155 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11157 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #11048 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11108 `Fe <- (Al<=0.4, Ca<=1, ID<=5) [RHS<=0]` | #11051 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11058 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11060 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #11149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11075 `Fe <- (ID<=9, K<=0.1) [RHS<=0]` | #11066 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11093 `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | #11164 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11096 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #11106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11098 `Fe <- (Al<=0, Mg<=0.9) [RHS<=0]` | #11153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11099 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11104, #11115, #11116 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11124 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #11126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11160 `Fe <- (ID<=9, Na<=0.3, Si<=0.9) [RHS<=0]` | #11163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11168 `Type <- (Mg<=0.9) [RHS<=6]` | #11170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11171 `Type <- (Ca<=9) [RHS<=6]` | #11169, #11173, #11174, #11175, #11176 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #11189 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #11178, #11180, #11187, #11192 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11179 `Type <- (Al<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11185, #11188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11294, #11326 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11295 `Type <- (ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1]` | #11302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11327 `Type <- (Ba<=1, ID<=3, Na<=0.8) [RHS<=1]` | #11296, #11297, #11315 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11300, #11354, #11375, #11377, #11395 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11301 `Type <- (Al<=0.9, ID<=7, Na<=0.5) [RHS<=1]` | #11312, #11325 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11303 `Type <- (Al<=0.1, ID<=6, Na<=0.9) [RHS<=1]` | #11306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11365 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #11307, #11310, #11335 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11390 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11330, #11372, #11376, #11396, #11397 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11311, #11324, #11385 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11348 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11317 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #11334, #11351 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11370 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #11318, #11338, #11344, #11346, #11362, #11373, #11383, #11392, #11394, #11404, #11405 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11342, #11358, #11366, #11378 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11379 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #11320, #11356 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11388 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #11321 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11331 `Type <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=1]` | #11369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371, #11374 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11384, #11400 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11339 `Type <- (Ca<=1, ID<=9, Na<=0.5, Si<=0.9) [RHS<=1]` | #11399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11382 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11402 `Type <- (ID<=9, Na<=0.1, Si<=0.8) [RHS<=1]` | #11345 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11360 `Type <- (Al<=0.1, Ca<=2, ID<=9, K<=0) [RHS<=1]` | #11361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11381 `Type <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=1]` | #11410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11408 `Type <- (ID<=7, Na<=0.5, Si<=0.9) [RHS<=1]` | #11386, #11398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11387 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #11401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11389 `Type <- (Ca<=2, ID<=3, Na<=0.8) [RHS<=1]` | #11407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11451, #11479, #11535, #11562, #11627, #11633, #11639 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11553 `Type <- (ID<=1, K<=0.9, Na<=0.7) [RHS<=0]` | #11414, #11452, #11510, #11536, #11628 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11457, #11554, #11635 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11467 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #11417, #11555, #11644 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11419 `Type <- (Al<=0.9, ID<=2, Na<=0.2) [RHS<=0]` | #11453, #11512, #11538, #11563, #11638 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11441 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #11420, #11422, #11462, #11489, #11491, #11492, #11497, #11499, #11500, #11502, #11543, #11575, #11600 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11537 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #11423, #11427, #11428, #11435, #11436, #11442, #11443, #11454, #11522, #11523, #11530, #11624 | condizione ridondante × 12 |
| RHS=Type, soglia 0 | #11426 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11434, #11450, #11525, #11526, #11527 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #11429 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11437, #11476, #11549, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11566 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #11480, #11482, #11508, #11509, #11545, #11559, #11597, #11613, #11621, #11622, #11623, #11626 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11503 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #11580, #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11550 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #11507, #11567, #11607, #11617 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11557 `Type <- (ID<=2, K<=0.9, Na<=0.2) [RHS<=0]` | #11524, #11528, #11591 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11615 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #11540 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11551 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #11634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11641 `Type <- (ID<=3, Na<=0.2, Si<=0.9) [RHS<=0]` | #11558 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11643 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #11569, #11631 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10938 | `Fe <- (Si<=0.9) [RHS<=1]` | 1617 |
| 10943 | `Fe <- (Type<=9) [RHS<=1]` | 2167 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 70.74%; il minimo è 70.74%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 7359 regole riduce il termine quadratico di circa **2.5 volte** ((11648/7359)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4637 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_3/soglia_9/rfd_potate_glass_107_3_soglia_9.csv`
