# Potatura semantica delle RFD — glass_64_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_64_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1074 |
| RFD rimosse | 437 |
| Riduzione | 28.9% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1074 |
| Cluster con più di una RFD | 139 |
| Cluster da una sola RFD | 935 |
| RFD con donor set vuoto (non fuse) | 632 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.98x |

## Lettura del risultato

La riduzione è 28.9% (437 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 139 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Type, soglia RHS=0. Cluster di 2 regole; rappresentante scelta: #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1472 | `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | 3 | 10 | 0.0000 | 0.0000 | **rappresentante** |
| 1491 | `Type <- (Ca<=2, ID<=1, K<=0.3, Mg<=0.3) [RHS<=0]` | 4 | 10 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1491 ha 4 attributi LHS contro 3 di #1472, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #1490 `Type <- (Al<=0.3, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1469 | `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0]` | 4 | 5 | 0.3667 | 0.0000 | sbilanciata (somma distanze 0.3667 contro 0.0000) |
| 1470 | `Type <- (ID<=3, K<=0.3, Mg<=0.2, Na<=0.3) [RHS<=0]` | 4 | 5 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |
| 1490 | `Type <- (Al<=0.3, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | 4 | 4 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1490 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1469 (0.3667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #33 `Mg <- (ID<=2, K<=0, Si<=0.1) [RHS<=0.3]` | #58 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #146 `Al <- (ID<=2, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #158, #164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #160 `Al <- (Ba<=1, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.2 | #181 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #192, #201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.3 | #233 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #234, #237, #238, #239, #242, #243, #244, #245, #246, #247 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #248 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #250 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #252 `K <- (Al<=0.3, ID<=1, Na<=0.1) [RHS<=0.3]` | #257, #263 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #296 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #253, #256, #264, #275, #287, #294, #295, #302, #303 | condizione ridondante × 9 |
| RHS=K, soglia 0.3 | #289 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #279, #280, #290 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #306 `K <- (Al<=0, ID<=3, Na<=0.3) [RHS<=0.2]` | #305, #307, #308, #309, #310, #313, #314, #315, #316, #333, #334, #335, #347, #348, #349, #374, #375, #381, #382, #383, #384, #385 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.2 | #345 `K <- (Al<=0.2, Mg<=0, Si<=0, Type<=0) [RHS<=0.2]` | #322, #342, #357, #367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #329 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #372, #380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #386 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #387, #392, #393, #394, #412, #413, #414, #447, #448, #449, #450, #451, #452 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #453 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #469, #492, #493, #494, #495 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #541 `Ca <- (ID<=3, Mg<=0.3, Si<=0.3) [RHS<=3]` | #505, #573 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #525 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #508, #526, #529, #535, #549, #563, #587, #588 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #583 `Ca <- (ID<=3, Na<=0.3, Si<=0.3) [RHS<=3]` | #518, #519 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #524 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #522, #527, #561 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #560 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #528, #536 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #537 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=3]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #542 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=3]` | #543, #584 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #554 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #580, #589 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #598 `Ca <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #601, #604, #613, #619, #624, #627, #629, #636, #640, #675, #682, #683, #705 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #662 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #603, #612, #618, #621, #626, #628, #638, #648, #681, #691 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #611 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.3) [RHS<=2]` | #625 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #616 `Ca <- (K<=0.3, Na<=0.3, Si<=0, Type<=1) [RHS<=2]` | #617, #620 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #622 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.3) [RHS<=2]` | #670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #634 `Ca <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #641 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #635, #678 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #642 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #688, #710 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #647 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3, Type<=1) [RHS<=2]` | #719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #667 `Ca <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=2]` | #663 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #668 `Ca <- (Al<=0.3, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #671 `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #707, #712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #672 `Ca <- (ID<=3, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=2]` | #706, #711 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #680 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #751 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #721 `Ca <- (Al<=0.1, ID<=3, Na<=0) [RHS<=1]` | #722, #724, #727, #730, #731, #741, #744, #745, #747, #752, #753, #754, #764, #767, #771, #773, #781, #796, #799, #801, #802, #803, #812, #815, #817, #819, #832, #838, #839, #844, #867, #870, #883, #886 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #726 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #847 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #729 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #807 `Ca <- (Al<=0.3, ID<=3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #734, #859 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #737 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #736, #818, #823 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #774 `Ca <- (Al<=0, Na<=0, Type<=2) [RHS<=1]` | #749, #763, #765, #768, #772, #795, #831, #835, #874 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #750 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #758 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #759 `Ca <- (Ba<=1, ID<=2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #869 `Ca <- (Ba<=1, ID<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #760, #880 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #770 `Ca <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #842 `Ca <- (Al<=0.2, K<=0.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #794 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1]` | #797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #866 `Ca <- (Ba<=1, ID<=2, Na<=0.1, Si<=0.3) [RHS<=1]` | #798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #804 `Ca <- (K<=0, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #830, #856 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #806 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #827, #834, #862, #871, #884 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #816 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #825 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #980 `Ca <- (ID<=3, K<=0.3, Mg<=0.2, Na<=0.2, Si<=0.2) [RHS<=0]` | #888 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #930 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #890, #941, #982, #993, #996, #997, #1000 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #1004 `Ca <- (Al<=0, ID<=1, Si<=0.3) [RHS<=0]` | #891, #894, #900, #903, #905, #906, #908, #909, #912, #914, #916, #918, #919, #920, #922, #926, #927, #932, #933, #934, #936, #937, #938, #940, #942, #946, #952, #960, #961, #962, #963, #964, #965, #966, #967, #968, #971, #977, #983, #985, #986, #987, #990, #991, #992, #1008, #1009, #1011, #1013, #1015, #1016, #1017, #1021, #1022, #1023, #1024, #1030, #1031, #1032 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #935 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.3) [RHS<=0]` | #892, #897, #969, #974, #984 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #988 `Ca <- (Al<=0.2, ID<=1, K<=0.3, Si<=0.2) [RHS<=0]` | #895 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #972 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #896, #943, #955, #956, #979, #998, #1026 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #898 `Ca <- (Al<=0.3, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #944, #994, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1012 `Ca <- (Al<=0.1, ID<=3, Na<=0.2, Si<=0.1) [RHS<=0]` | #899, #958, #999, #1014 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #931 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #904, #907, #913, #1018, #1029 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #1001 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #1010, #1025, #1028 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #1019 `Ca <- (Al<=0.3, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #1005 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #1040 `Ba <- (Fe<=3) [RHS<=3]` | #1036, #1039 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1043 `Ba <- (Ca<=0, Si<=0.3) [RHS<=2]` | #1061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1045, #1096 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #1046 `Ba <- (ID<=3, Si<=0.2) [RHS<=2]` | #1090 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1051 `Ba <- (K<=0, Mg<=0.3) [RHS<=2]` | #1084 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1067 `Ba <- (K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1053, #1073, #1098 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1054, #1074 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #1066 `Ba <- (Al<=0.1, Ca<=1, Si<=0.3) [RHS<=2]` | #1058, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1070 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #1097 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1075 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3) [RHS<=2]` | #1076, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1077 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.3) [RHS<=2]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1078, #1083 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1092 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3) [RHS<=2]` | #1095 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1115 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=1]` | #1150 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1119 `Ba <- (Al<=0.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #1198 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1120 `Ba <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #1159 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1128, #1137, #1178, #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1187 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1127 `Ba <- (Al<=0.3, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1134 `Ba <- (Ca<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #1158, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1136 `Ba <- (Al<=0.3, Na<=0, Type<=0) [RHS<=1]` | #1157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1147 `Ba <- (Al<=0, Ca<=1, Mg<=0.3) [RHS<=1]` | #1184, #1195 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1155 `Ba <- (K<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1168 `Ba <- (Ca<=3, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #1173, #1175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1211 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #1226, #1273, #1289, #1298 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1219, #1229, #1240, #1249, #1259, #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1239 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #1221, #1253, #1257, #1277 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #1223 `Ba <- (Al<=0, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1235, #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1225 `Ba <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #1228, #1260, #1271, #1302 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1242 `Ba <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.3, Si<=0.1) [RHS<=0]` | #1275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1254 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=0]` | #1269, #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1279 `Ba <- (Al<=0.3, ID<=2, K<=0.3, Si<=0.1) [RHS<=0]` | #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1318 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1340 `Fe <- (Ca<=2, Si<=0.3, Type<=0) [RHS<=0]` | #1346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1364 `Fe <- (ID<=3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1380 `Type <- (Al<=0.3, Mg<=0, Na<=0) [RHS<=2]` | #1387, #1399, #1405, #1408, #1409, #1410, #1417, #1418, #1423, #1428, #1431 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #1398 `Type <- (Mg<=0.2, Na<=0.1, Si<=0) [RHS<=2]` | #1382, #1383, #1394, #1415, #1422, #1430 | condizione ridondante × 6 |
| RHS=Type, soglia 2 | #1397 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #1419 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #1439 `Type <- (Ba<=1, ID<=3, Na<=0.3) [RHS<=1]` | #1432, #1451, #1452 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1441 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #1442 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1459, #1460, #1467, #1500, #1502, #1505 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1466, #1503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1461 `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]` | #1501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1490 `Type <- (Al<=0.3, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1468, #1469, #1470 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #1471 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #1493 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1483 `Type <- (Al<=0.3, Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1494 `Type <- (Al<=0.3, ID<=2, K<=0) [RHS<=0]` | #1498, #1499 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1039 | `Ba <- (RI<=0.3) [RHS<=3]` | 1248 |
| 1042 | `Ba <- (Type<=3) [RHS<=3]` | 857 |

Copertura: Cov(A→B) = 71.06%, Cov(B→A) = 100.00%; il minimo è 71.06%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1074 regole riduce il termine quadratico di circa **2.0 volte** ((1511/1074)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 632 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_4/soglia_3/rfd_potate_glass_64_4_soglia_3.csv`
