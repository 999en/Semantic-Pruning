# Potatura semantica delle RFD — glass_86_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_86_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1152 |
| RFD rimosse | 359 |
| Riduzione | 23.8% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1152 |
| Cluster con più di una RFD | 161 |
| Cluster da una sola RFD | 991 |
| RFD con donor set vuoto (non fuse) | 648 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.72x |

## Lettura del risultato

La riduzione è 23.8% (359 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 161 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 2 regole; rappresentante scelta: #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1165 | `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | 3 | 6 | 0.0000 | 0.0000 | **rappresentante** |
| 1180 | `Ba <- (Al<=0, Ca<=1, K<=0.3, Type<=3) [RHS<=1]` | 4 | 6 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1180 ha 4 attributi LHS contro 3 di #1165, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #1500 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1456 | `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | 3 | 13 | 0.5967 | 0.1000 | sbilanciata (somma distanze 0.5967 contro 0.3652) |
| 1460 | `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]` | 3 | 16 | 0.4429 | 0.0833 | sbilanciata (somma distanze 0.4429 contro 0.3652) |
| 1500 | `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | 3 | 11 | 0.3652 | 0.0000 | **rappresentante** |
| 1502 | `Type <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=0]` | 3 | 11 | 0.3742 | 0.0909 | sbilanciata (somma distanze 0.3742 contro 0.3652) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1500 ha la somma di distanze minima (0.3652). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1456 (0.5967). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #31 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #38 `Mg <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #69 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #261 `K <- (Al<=0.1, Ba<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #285 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #296 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #289 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #279, #299 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #317 `K <- (Al<=0, Ca<=3, Na<=0, Si<=0.2) [RHS<=0.2]` | #319, #337, #363 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #329 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #372, #380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #505 `Ca <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=3]` | #530, #541, #573 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #526 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #508, #580 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #539 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.2, Type<=3) [RHS<=3]` | #509, #577 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #565 `Ca <- (Mg<=0.2, Na<=0.3, Si<=0) [RHS<=3]` | #514, #571, #576 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #542 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=3]` | #515, #543, #584 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #516 `Ca <- (K<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=3]` | #572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #517 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #525 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #561, #563 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #531, #552 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | #537, #578 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #544 `Ca <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=3]` | #545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #554 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557, #579 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #663 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #598 `Ca <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #611, #613 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #705 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #601 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #603 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #618, #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #604 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.3) [RHS<=2]` | #648 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #656 `Ca <- (Al<=0.3, ID<=1, Si<=0.3) [RHS<=2]` | #609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #681 `Ca <- (Al<=0.3, K<=0, Na<=0) [RHS<=2]` | #612, #624, #682, #683, #688 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #643 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #614, #617, #620, #693, #694 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #615 `Ca <- (Al<=0.3, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #616, #657, #674, #695, #713 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #623 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #625, #626, #629 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #699 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=2]` | #631 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #668 `Ca <- (Al<=0.3, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #633, #702 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #634 `Ca <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #701 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #638 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #642 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #719 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=2]` | #647, #649 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #665 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #671 `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #707, #712 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #672 `Ca <- (ID<=3, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=2]` | #706, #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #690 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]` | #704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #800 `Ca <- (Ba<=1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.1) [RHS<=1]` | #720, #801 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #721 `Ca <- (Al<=0.1, ID<=3, Na<=0) [RHS<=1]` | #722, #730, #749, #752, #753, #754, #771, #799, #812, #815, #816, #817, #819, #827, #839, #844, #856, #867, #883 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723, #877 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #731 `Ca <- (Al<=0, K<=0, Si<=0.3) [RHS<=1]` | #724, #747, #750, #756, #834, #862 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #791 `Ca <- (Al<=0.3, ID<=1, Si<=0.2) [RHS<=1]` | #726, #727, #776 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #729 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #859 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #736 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #737, #818, #823 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #740 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #742 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.3) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #743 `Ca <- (Al<=0.3, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #787, #840 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #783 `Ca <- (Al<=0.3, Ba<=0, ID<=1, Si<=0.3) [RHS<=1]` | #745, #850 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #746 `Ca <- (Al<=0.1, K<=0.1, Na<=0.2, Si<=0) [RHS<=1]` | #793, #798, #833, #836, #873 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #748 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0) [RHS<=1]` | #761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #751 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #794, #797 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #786 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #757 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #758 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #759, #860 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #772 `Ca <- (Al<=0.1, K<=0.3, Na<=0, Type<=0) [RHS<=1]` | #870, #871 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #782 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.3) [RHS<=1]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #784 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #785 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #809 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #814 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #824 `Ca <- (ID<=2, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=1]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #829 `Ca <- (K<=0.3, Mg<=0.3, Si<=0, Type<=0) [RHS<=1]` | #855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #881 `Ca <- (Al<=0.3, ID<=3, Na<=0.1, Si<=0.3) [RHS<=1]` | #882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #889 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Si<=0.1) [RHS<=0]` | #888, #898, #980, #994, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #984 `Ca <- (Al<=0.2, ID<=1, K<=0, Si<=0.3) [RHS<=0]` | #890, #892, #897, #905, #1028 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #1001 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #891, #894, #900, #903, #906, #908, #909, #912, #914, #930, #932, #934, #935, #937, #938, #940, #941, #960, #961, #962, #964, #965, #966, #967, #968, #969, #972, #974, #977, #979, #982, #983, #985, #986, #987, #990, #991, #992, #993, #996, #997, #998, #999, #1000, #1004, #1005, #1008, #1009, #1011, #1013, #1015, #1016, #1017, #1019, #1020, #1021, #1022, #1024, #1030, #1031, #1032 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #988 `Ca <- (Al<=0.2, ID<=1, K<=0.3, Si<=0.2) [RHS<=0]` | #895 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1014 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #899 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1012 `Ca <- (Al<=0.1, ID<=3, Na<=0.2, Si<=0.1) [RHS<=0]` | #904 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #910 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #915, #924, #925, #948, #949, #950, #953, #957 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #920 `Ca <- (Al<=0, Mg<=0.2, Na<=0.3, Si<=0.1, Type<=1) [RHS<=0]` | #946, #956 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #931 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #1018 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #933 `Ca <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #944 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #1040 `Ba <- (Fe<=3) [RHS<=3]` | #1036, #1039 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #1066, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1065 `Ba <- (Na<=0.3, Si<=0) [RHS<=2]` | #1070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1073 `Ba <- (K<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1075, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1088 `Ba <- (Al<=0.3, Ca<=2, K<=0) [RHS<=2]` | #1107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1117 `Ba <- (Al<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #1140, #1174, #1186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1187 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1128 `Ba <- (Al<=0, Ca<=1, Na<=0.3) [RHS<=1]` | #1137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1134 `Ba <- (Ca<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #1158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1139 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #1168, #1173, #1175 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1154 `Ba <- (Al<=0.1, Ca<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #1180 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1166 `Ba <- (Al<=0.3, Ca<=0, K<=0) [RHS<=1]` | #1203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1240, #1262, #1272, #1282, #1288, #1291 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1218 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #1239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1220 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1221 `Ba <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #1277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1229 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1249, #1265 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1235 `Ba <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=0]` | #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1301 `Ba <- (Al<=0.3, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1242, #1275 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1286 `Ba <- (Al<=0.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #1245, #1250, #1293 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1254 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=0]` | #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1297 `Ba <- (Al<=0.1, ID<=3, K<=0) [RHS<=0]` | #1260, #1271, #1278, #1302 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #1273 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.3, Na<=0) [RHS<=0]` | #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1312 `Fe <- (RI<=0.3) [RHS<=1]` | #1313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1317 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #1361 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1347 `Fe <- (ID<=3, K<=0.3) [RHS<=0]` | #1327 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1341 `Fe <- (Ca<=0, K<=0.1, Na<=0.3) [RHS<=0]` | #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1344 `Fe <- (Al<=0.3, Si<=0.3, Type<=2) [RHS<=0]` | #1352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 3 | #1375 `Type <- (Al<=0, Na<=0.3, Si<=0) [RHS<=3]` | #1377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1425 `Type <- (Al<=0, Mg<=0.3, Si<=0) [RHS<=2]` | #1379, #1385, #1392, #1400 | condizione ridondante × 4 |
| RHS=Type, soglia 2 | #1380 `Type <- (Al<=0.3, Mg<=0, Na<=0) [RHS<=2]` | #1381, #1383, #1410, #1412, #1417, #1428, #1431 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1389 `Type <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=2]` | #1393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1426 `Type <- (Al<=0, Mg<=0.2, Si<=0.1) [RHS<=2]` | #1391, #1404, #1427 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1397 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #1419 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #1416 `Type <- (Al<=0, Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=2]` | #1420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1439, #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #1454 `Type <- (K<=0, Mg<=0, Na<=0, Si<=0.3) [RHS<=1]` | #1434 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1441 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #1442, #1447 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1501 `Type <- (Ca<=1, ID<=2, Na<=0.3) [RHS<=0]` | #1455, #1457, #1461 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #1500 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #1456, #1460, #1467, #1502 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1466, #1503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1506 `Type <- (ID<=1, Na<=0.3, Si<=0.3) [RHS<=0]` | #1462 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1463 `Type <- (Ca<=2, ID<=3, K<=0, Si<=0.2) [RHS<=0]` | #1482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1470 `Type <- (ID<=3, K<=0.3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1468, #1490 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1471 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #1493, #1494, #1498, #1499 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475, #1504 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1476 `Type <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0]` | #1488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1483 `Type <- (Al<=0.3, Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1507 `Type <- (ID<=3, Mg<=0, Si<=0.1) [RHS<=0]` | #1487 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1495 `Type <- (ID<=2, K<=0.3, Mg<=0) [RHS<=0]` | #1492, #1497 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1040 | `Ba <- (Fe<=3) [RHS<=3]` | 2328 |
| 1042 | `Ba <- (Type<=3) [RHS<=3]` | 1549 |

Copertura: Cov(A→B) = 61.90%, Cov(B→A) = 100.00%; il minimo è 61.90%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1152 regole riduce il termine quadratico di circa **1.7 volte** ((1511/1152)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 648 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_4/soglia_3/rfd_potate_glass_86_4_soglia_3.csv`
