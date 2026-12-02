# Potatura semantica delle RFD — glass_43_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_43_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1212 |
| RFD rimosse | 299 |
| Riduzione | 19.8% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1212 |
| Cluster con più di una RFD | 122 |
| Cluster da una sola RFD | 1090 |
| RFD con donor set vuoto (non fuse) | 855 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.55x |

## Lettura del risultato

La riduzione è 19.8% (299 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 122 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 2 regole; rappresentante scelta: #655 `Ca <- (Al<=0.1, ID<=3, Si<=0.3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 655 | `Ca <- (Al<=0.1, ID<=3, Si<=0.3) [RHS<=2]` | 3 | 6 | 0.0000 | 0.0000 | **rappresentante** |
| 692 | `Ca <- (Al<=0.3, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=2]` | 4 | 6 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #692 ha 4 attributi LHS contro 3 di #655, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=1. Cluster di 3 regole; rappresentante scelta: #1441 `Type <- (ID<=3, K<=0.1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1440 | `Type <- (ID<=2, K<=0.3) [RHS<=1]` | 2 | 4 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |
| 1441 | `Type <- (ID<=3, K<=0.1) [RHS<=1]` | 2 | 5 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1441 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1440 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #38 `Mg <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #69 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #55 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #66 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #139 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #253 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.3]` | #262, #264, #265, #269, #287, #294 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #267 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #268 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #309 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0) [RHS<=0.2]` | #318, #320, #324, #325, #326, #338, #339, #340, #341, #343, #344, #347, #349, #350, #352, #353, #356, #358, #360, #361, #362, #366, #368, #369 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=K, soglia 0.2 | #367 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #323 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #329 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #372, #380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #500 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #541, #573 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #505 `Ca <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=3]` | #518, #519, #530 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #506 `Ca <- (Mg<=0.3, Si<=0, Type<=2) [RHS<=3]` | #514, #534, #566, #571, #576 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #591 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #516, #572 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #517 `Ca <- (K<=0.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=3]` | #585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | #537, #578 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #539 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.2, Type<=3) [RHS<=3]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #542 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=3]` | #543, #584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #554 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557, #579 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #596, #611, #619, #625, #626, #638, #639, #669, #700 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #593 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #622, #634, #670, #701 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #705 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #601 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #662 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #603, #618, #628 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #633 `Ca <- (ID<=3, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #608 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #643 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #616, #674, #690, #693, #695, #704, #718 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #699 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=2]` | #631 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #719 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=2]` | #647, #649 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #655 `Ca <- (Al<=0.1, ID<=3, Si<=0.3) [RHS<=2]` | #692 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #709 `Ca <- (Al<=0.1, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #658 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #667 `Ca <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=2]` | #663 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #666 `Ca <- (ID<=3, K<=0.1, Na<=0.1) [RHS<=2]` | #671, #707, #712 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #672 `Ca <- (ID<=3, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=2]` | #702, #706, #711 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #676 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #836 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #723, #798, #851, #877, #879 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #725 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #808 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #816 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #727, #756, #776, #794, #795, #796, #797, #801, #802, #804, #825, #830, #856 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #729, #782, #788, #807, #813, #814, #848, #849, #853, #854, #859, #878 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #735, #841 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #818 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #736, #737, #823 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #740 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #742 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.3) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #744 `Ca <- (Ba<=1, Fe<=0, ID<=1, Si<=0.2, Type<=0) [RHS<=1]` | #847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #770 `Ca <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #745 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #786 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #757 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #758 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #860, #881, #882 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #759 `Ca <- (Ba<=1, ID<=2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #760 `Ca <- (Ba<=1, ID<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #783, #850, #869, #880 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #769 `Ca <- (ID<=2, K<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #784 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #785 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #811 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #787, #829, #833, #840, #863 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #805 `Ca <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #810 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #872 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #1012 `Ca <- (Al<=0.1, ID<=3, Na<=0.2, Si<=0.1) [RHS<=0]` | #888, #889, #898, #899, #904, #913, #921, #944, #951, #958, #980, #999, #1007, #1029 | condizione ridondante × 14 |
| RHS=Ca, soglia 0 | #930 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #890, #892, #897, #906, #933, #934, #935, #941, #960, #961, #963, #965, #969, #974, #982, #984, #993, #996, #997, #1000, #1005, #1017, #1019, #1020, #1028 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ca, soglia 0 | #1023 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #905 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1014 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #907 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #978 `Ca <- (ID<=3, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #994 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1043 `Ba <- (Ca<=0, Si<=0.3) [RHS<=2]` | #1061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1045 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.3) [RHS<=2]` | #1096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1056 `Ba <- (Al<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1057 `Ba <- (Al<=0.2, Si<=0.1, Type<=3) [RHS<=2]` | #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1066 `Ba <- (Al<=0.1, Ca<=1, Si<=0.3) [RHS<=2]` | #1058, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1075 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3) [RHS<=2]` | #1076, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1087 `Ba <- (Al<=0.2, Ca<=2, K<=0.1) [RHS<=2]` | #1093 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1115 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=1]` | #1150 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1125 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #1153 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1145, #1187 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1158, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1138 `Ba <- (K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1172, #1183, #1206 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #1199 `Ba <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1162 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #1182 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #1180 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1184 `Ba <- (Al<=0, Mg<=0.3, Si<=0.3, Type<=1) [RHS<=1]` | #1195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1208 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #1242, #1275, #1301 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1221, #1257, #1277, #1279, #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1227 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #1228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1286 `Ba <- (Al<=0.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #1245, #1250, #1287, #1293 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1247 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1312 `Fe <- (RI<=0.3) [RHS<=1]` | #1313, #1315 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1317 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #1357 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1323 `Fe <- (Al<=0.3, K<=0.2, Si<=0.3) [RHS<=0]` | #1352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1360 `Fe <- (ID<=3, Mg<=0.3) [RHS<=0]` | #1327, #1347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1341 `Fe <- (Ca<=0, K<=0.1, Na<=0.3) [RHS<=0]` | #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1418 `Type <- (Al<=0.3, Mg<=0.2, Na<=0, Si<=0.2) [RHS<=2]` | #1381, #1382 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1439 `Type <- (Ba<=1, ID<=3, Na<=0.3) [RHS<=1]` | #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1441 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #1440, #1442 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #1445 `Type <- (Al<=0.3, ID<=3) [RHS<=1]` | #1447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1455 `Type <- (Al<=0.3, ID<=2, Na<=0.3) [RHS<=0]` | #1457, #1458, #1466, #1469, #1503, #1506 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1459, #1474, #1504, #1505 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #1467 `Type <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0]` | #1500, #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1471 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #1493, #1494, #1498, #1499 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1483, #1491, #1496 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1309 | `Fe <- (Ca<=3) [RHS<=1]` | 1058 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 1158 |

Copertura: Cov(A→B) = 80.12%, Cov(B→A) = 73.22%; il minimo è 73.22%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1212 regole riduce il termine quadratico di circa **1.6 volte** ((1511/1212)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 855 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_5/soglia_3/rfd_potate_glass_43_5_soglia_3.csv`
