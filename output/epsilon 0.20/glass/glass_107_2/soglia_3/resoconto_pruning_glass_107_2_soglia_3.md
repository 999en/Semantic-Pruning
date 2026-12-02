# Potatura semantica delle RFD — glass_107_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_107_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1177 |
| RFD rimosse | 334 |
| Riduzione | 22.1% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1177 |
| Cluster con più di una RFD | 159 |
| Cluster da una sola RFD | 1018 |
| RFD con donor set vuoto (non fuse) | 651 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.65x |

## Lettura del risultato

La riduzione è 22.1% (334 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 159 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Type, soglia RHS=0. Cluster di 2 regole; rappresentante scelta: #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1472 | `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | 3 | 12 | 0.0000 | 0.0000 | **rappresentante** |
| 1491 | `Type <- (Ca<=2, ID<=1, K<=0.3, Mg<=0.3) [RHS<=0]` | 4 | 12 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1491 ha 4 attributi LHS contro 3 di #1472, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #1122 `Ba <- (Al<=0.3, Mg<=0.3, Na<=0) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1122 | `Ba <- (Al<=0.3, Mg<=0.3, Na<=0) [RHS<=1]` | 3 | 3 | 0.0000 | 0.0000 | **rappresentante** |
| 1132 | `Ba <- (Ca<=2, Mg<=0.3, Na<=0) [RHS<=1]` | 3 | 5 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |
| 1157 | `Ba <- (Ca<=2, Na<=0, Type<=0) [RHS<=1]` | 3 | 5 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1122 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1132 (0.2000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #31 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #54, #67 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #63 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #38, #69 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #55 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #96 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #88 | condizione ridondante × 1 |
| RHS=Al, soglia 0.3 | #139 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #143, #145, #146, #148, #154, #158, #160, #161, #164, #165, #172 | a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Al, soglia 0.2 | #181 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #192, #201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #257 `K <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.1) [RHS<=0.3]` | #263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #271 `K <- (Al<=0, Ba<=0, ID<=3, Si<=0.3) [RHS<=0.3]` | #304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #314 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #316 `K <- (Ba<=1, ID<=1, Na<=0) [RHS<=0.2]` | #315, #333, #335, #347, #382, #385 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #392 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #393 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0) [RHS<=0.1]` | #394, #413, #414 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #450 `K <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.1]` | #452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #494 `K <- (Al<=0.2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0]` | #454, #460, #476, #480 | condizione ridondante × 4 |
| RHS=K, soglia 0 | #469 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #506 `Ca <- (Mg<=0.3, Si<=0, Type<=2) [RHS<=3]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #508 `Ca <- (Al<=0, Ba<=2, Si<=0.2, Type<=2) [RHS<=3]` | #580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #512 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #514 `Ca <- (K<=0.3, Na<=0.3, Si<=0, Type<=2) [RHS<=3]` | #571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #518 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.3) [RHS<=3]` | #519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #520 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #546 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #524 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #522 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #526 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #529 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=1) [RHS<=3]` | #587 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #535 `Ca <- (Al<=0, Mg<=0.3, Si<=0.3) [RHS<=3]` | #561 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | #537, #578 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #539 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.2, Type<=3) [RHS<=3]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #541 `Ca <- (ID<=3, Mg<=0.3, Si<=0.3) [RHS<=3]` | #573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #542 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=3]` | #543, #584 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #544 `Ca <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=3]` | #545, #547 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #565 `Ca <- (Mg<=0.2, Na<=0.3, Si<=0) [RHS<=3]` | #566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #663 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #598 `Ca <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #613, #648 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #602 `Ca <- (ID<=3, K<=0.3, Si<=0) [RHS<=2]` | #616, #646, #653, #693 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #612 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.3) [RHS<=2]` | #618, #628, #675 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #689 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #615 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #623 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #625 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #633 `Ca <- (ID<=3, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #635 `Ca <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #642 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #641 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #665 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #668 `Ca <- (Al<=0.3, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #670 `Ca <- (ID<=3, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=2]` | #671, #707, #712 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #711 `Ca <- (Al<=0.3, ID<=3, Na<=0.3, Si<=0.2) [RHS<=2]` | #672, #706 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #690 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]` | #704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #713 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0) [RHS<=2]` | #718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #751 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #720, #800 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723, #877 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #724 `Ca <- (Al<=0, Ba<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #733 `Ca <- (ID<=3, K<=0.1, Si<=0) [RHS<=1]` | #728, #748, #761, #777, #780, #845 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #783 `Ca <- (Al<=0.3, Ba<=0, ID<=1, Si<=0.3) [RHS<=1]` | #729 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #731 `Ca <- (Al<=0, K<=0, Si<=0.3) [RHS<=1]` | #747, #773, #832, #834, #838 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #737 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #818, #823 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #743 `Ca <- (Al<=0.3, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #749 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #795 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #750 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #856 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #752 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.3) [RHS<=1]` | #831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #758 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #866, #881 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #759 `Ca <- (Ba<=1, ID<=2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #859, #860 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #770 `Ca <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #772 `Ca <- (Al<=0.1, K<=0.3, Na<=0, Type<=0) [RHS<=1]` | #781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #784 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #807 `Ca <- (Al<=0.3, ID<=3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #788, #813, #814 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #792 `Ca <- (Al<=0.2, ID<=3, Si<=0) [RHS<=1]` | #885 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #836 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #811 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #825 `Ca <- (ID<=1, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=1]` | #880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #829 `Ca <- (K<=0.3, Mg<=0.3, Si<=0, Type<=0) [RHS<=1]` | #840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #869 `Ca <- (Ba<=1, ID<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #879 `Ca <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.2) [RHS<=1]` | #882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #980 `Ca <- (ID<=3, K<=0.3, Mg<=0.2, Na<=0.2, Si<=0.2) [RHS<=0]` | #888, #978 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #902 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #889, #901, #939, #945, #953, #973, #975, #981, #1006 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #969 `Ca <- (Al<=0.3, ID<=1, K<=0, Na<=0.2) [RHS<=0]` | #890, #892, #897, #974, #996 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #1001 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #893, #895, #899, #905, #907, #988, #995, #999, #1014, #1023 | condizione ridondante × 10 |
| RHS=Ca, soglia 0 | #963 `Ca <- (Ba<=1, ID<=1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #898, #921, #994, #1007, #1011, #1018 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #991 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #909 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #919 `Ca <- (Al<=0, Mg<=0, Na<=0.3, Si<=0.2, Type<=1) [RHS<=0]` | #920, #946, #956, #958, #1025, #1026 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #931 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #979 `Ca <- (ID<=3, K<=0, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #993, #997, #998, #1000 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 3 | #1040 `Ba <- (Fe<=3) [RHS<=3]` | #1036, #1039 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1045 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.3) [RHS<=2]` | #1096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1049 `Ba <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1051 `Ba <- (K<=0, Mg<=0.3) [RHS<=2]` | #1084 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1056 `Ba <- (Al<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1057 `Ba <- (Al<=0.2, Si<=0.1, Type<=3) [RHS<=2]` | #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #1066, #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1070 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #1085, #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1075, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1077 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.3) [RHS<=2]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1088 `Ba <- (Al<=0.3, Ca<=2, K<=0) [RHS<=2]` | #1107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1117 `Ba <- (Al<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #1139, #1175, #1186, #1191 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1122 `Ba <- (Al<=0.3, Mg<=0.3, Na<=0) [RHS<=1]` | #1132, #1136, #1157 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1123 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #1150 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1165, #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1145 `Ba <- (Al<=0.3, ID<=3, Si<=0.3) [RHS<=1]` | #1126, #1187 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1128 `Ba <- (Al<=0, Ca<=1, Na<=0.3) [RHS<=1]` | #1137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1194 `Ba <- (Al<=0, ID<=3) [RHS<=1]` | #1134, #1144, #1154, #1164, #1166, #1170, #1197, #1203 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1148 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.3) [RHS<=1]` | #1161, #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1155 `Ba <- (K<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1199 `Ba <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1184 `Ba <- (Al<=0, Mg<=0.3, Si<=0.3, Type<=1) [RHS<=1]` | #1195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1208 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #1245, #1250 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1283 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #1209, #1210, #1212, #1218, #1221, #1227, #1228, #1231, #1233, #1238, #1241, #1243, #1251, #1255, #1258, #1266, #1277, #1278, #1280, #1281, #1296, #1297, #1302 | condizione ridondante × 23 |
| RHS=Ba, soglia 0 | #1211 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #1213, #1216, #1226, #1232, #1236, #1261, #1264, #1289, #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1249, #1262, #1265, #1272, #1282, #1288 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #1220 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #1234, #1273, #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #1223 `Ba <- (Al<=0, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1225 `Ba <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #1260, #1271 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1239 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #1246, #1252, #1253, #1256, #1257, #1267, #1268, #1274, #1284, #1285, #1290, #1292, #1294, #1299, #1300 | condizione ridondante × 15 |
| RHS=Ba, soglia 0 | #1242 `Ba <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.3, Si<=0.1) [RHS<=0]` | #1275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1279 `Ba <- (Al<=0.3, ID<=2, K<=0.3, Si<=0.1) [RHS<=0]` | #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1286 `Ba <- (Al<=0.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #1287, #1293 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1318 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1323 `Fe <- (Al<=0.3, K<=0.2, Si<=0.3) [RHS<=0]` | #1352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1380 `Type <- (Al<=0.3, Mg<=0, Na<=0) [RHS<=2]` | #1387, #1399, #1405, #1408, #1409, #1410, #1423, #1428 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #1397 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #1419 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #1398 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #1422 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #1417 `Type <- (Al<=0.2, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=2]` | #1431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1439 `Type <- (Ba<=1, ID<=3, Na<=0.3) [RHS<=1]` | #1432, #1452 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1461 `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]` | #1457, #1501 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1466, #1503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1502 `Type <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=0]` | #1459, #1467 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1460 `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]` | #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1471 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #1493 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1483 `Type <- (Al<=0.3, Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1494 `Type <- (Al<=0.3, ID<=2, K<=0) [RHS<=0]` | #1498, #1499 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #1495 `Type <- (ID<=2, K<=0.3, Mg<=0) [RHS<=0]` | #1497 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1309 | `Fe <- (Ca<=3) [RHS<=1]` | 1626 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 1237 |

Copertura: Cov(A→B) = 55.45%, Cov(B→A) = 81.72%; il minimo è 55.45%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1177 regole riduce il termine quadratico di circa **1.6 volte** ((1511/1177)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 651 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_2/soglia_3/rfd_potate_glass_107_2_soglia_3.csv`
