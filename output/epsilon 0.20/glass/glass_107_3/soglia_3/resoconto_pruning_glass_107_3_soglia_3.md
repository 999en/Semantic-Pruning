# Potatura semantica delle RFD — glass_107_3, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_107_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1285 |
| RFD rimosse | 226 |
| Riduzione | 15.0% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1285 |
| Cluster con più di una RFD | 135 |
| Cluster da una sola RFD | 1150 |
| RFD con donor set vuoto (non fuse) | 846 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.38x |

## Lettura del risultato

La riduzione è 15.0% (226 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 135 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 3 regole; rappresentante scelta: #737 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 737 | `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | 5 | 25 | 0.0000 | 0.0000 | **rappresentante** |
| 818 | `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | 5 | 11 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 823 | `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | 6 | 25 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #823 ha 6 attributi LHS contro 5 di #737, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 4 regole; rappresentante scelta: #702 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Si<=0.2) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 633 | `Ca <- (ID<=3, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | 4 | 6 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |
| 668 | `Ca <- (Al<=0.3, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | 4 | 8 | 0.3250 | 0.0000 | sbilanciata (somma distanze 0.3250 contro 0.2000) |
| 702 | `Ca <- (Al<=0.3, ID<=3, K<=0.2, Si<=0.2) [RHS<=2]` | 4 | 4 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #702 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #633 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.3 | #22 `Na <- (Al<=0, ID<=1, Si<=0.1) [RHS<=0.3]` | #12, #13, #14, #15, #16, #20 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.3 | #31 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #58 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #38 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #63 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #69 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #85 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #80, #86, #100 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #259 `K <- (Al<=0, Ba<=0, Mg<=0.3, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #260, #267, #284 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #289 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #261, #279, #280, #285 | condizione ridondante × 4 |
| RHS=K, soglia 0.2 | #318 `K <- (Al<=0.3, Ca<=0, Na<=0, Si<=0.1) [RHS<=0.2]` | #320, #326, #338 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #505 `Ca <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=3]` | #541, #573 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #525 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #508, #526 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #509 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.2, Type<=2) [RHS<=3]` | #539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #565 `Ca <- (Mg<=0.2, Na<=0.3, Si<=0) [RHS<=3]` | #514, #566, #571, #576 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #517 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #527 `Ca <- (Al<=0, Si<=0.3, Type<=0) [RHS<=3]` | #522, #561 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #531 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1) [RHS<=3]` | #550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #537 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=3]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #543 `Ca <- (K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #542, #584 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #544 `Ca <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=3]` | #545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #547 `Ca <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=3]` | #583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #554 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557, #579 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #593 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #622 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #603 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #628 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #702 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Si<=0.2) [RHS<=2]` | #608, #633, #668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #656 `Ca <- (Al<=0.3, ID<=1, Si<=0.3) [RHS<=2]` | #609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #610 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #611, #623, #625 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #613 `Ca <- (Al<=0, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=2]` | #636, #710 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #614 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0) [RHS<=2]` | #615, #657, #674 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #616 `Ca <- (K<=0.3, Na<=0.3, Si<=0, Type<=1) [RHS<=2]` | #695, #713, #718 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #618 `Ca <- (K<=0.2, Na<=0, Si<=0.3, Type<=0) [RHS<=2]` | #627, #675 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #688 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #619, #638 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #630 `Ca <- (Ba<=1, K<=0.3, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=2]` | #632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #647 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3, Type<=1) [RHS<=2]` | #719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #665 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #670, #671, #707 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #672 `Ca <- (ID<=3, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=2]` | #706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #690 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]` | #704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #692 `Ca <- (Al<=0.3, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=2]` | #701 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #726 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #729 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #737 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #818, #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #742 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.3) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #776 `Ca <- (ID<=3, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #744 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #783 `Ca <- (Al<=0.3, Ba<=0, ID<=1, Si<=0.3) [RHS<=1]` | #745 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #746 `Ca <- (Al<=0.1, K<=0.1, Na<=0.2, Si<=0) [RHS<=1]` | #793, #833 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #749 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #756, #795, #796 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #750 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #751, #794, #797 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #759 `Ca <- (Ba<=1, ID<=2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #760 `Ca <- (Ba<=1, ID<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #764 `Ca <- (K<=0.2, Na<=0, Si<=0.2, Type<=0) [RHS<=1]` | #768, #835, #871 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #782 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.3) [RHS<=1]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #791 `Ca <- (Al<=0.3, ID<=1, Si<=0.2) [RHS<=1]` | #847 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #836 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #810 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #813, #854 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #829 `Ca <- (K<=0.3, Mg<=0.3, Si<=0, Type<=0) [RHS<=1]` | #855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #866 `Ca <- (Ba<=1, ID<=2, Na<=0.1, Si<=0.3) [RHS<=1]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #985 `Ca <- (Al<=0.3, ID<=1, K<=0.3, Si<=0.1) [RHS<=0]` | #889, #895, #988 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #1001 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #905, #907 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #1020 `Ca <- (Al<=0.1, ID<=3, Mg<=0, Na<=0.3) [RHS<=0]` | #995 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #1040 `Ba <- (Fe<=3) [RHS<=3]` | #1036, #1039 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1046 `Ba <- (ID<=3, Si<=0.2) [RHS<=2]` | #1090 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #1066, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1065 `Ba <- (Na<=0.3, Si<=0) [RHS<=2]` | #1097 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1073 `Ba <- (K<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1075 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3) [RHS<=2]` | #1076, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1084 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #1088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1096 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1117 `Ba <- (Al<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #1168, #1173, #1175, #1186 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #1119 `Ba <- (Al<=0.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #1198 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1123 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #1142 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1184 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1125 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #1185, #1196 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1187 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1127 `Ba <- (Al<=0.3, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1181 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1139 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #1191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1140 `Ba <- (K<=0, Si<=0, Type<=3) [RHS<=1]` | #1174, #1201 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1147 `Ba <- (Al<=0, Ca<=1, Mg<=0.3) [RHS<=1]` | #1165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1162 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #1182 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1163 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #1205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1212 `Ba <- (Al<=0.3, Na<=0, Si<=0.1) [RHS<=0]` | #1290 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1214 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #1265, #1282 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1229, #1249, #1272, #1288 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #1219 `Ba <- (ID<=2, K<=0.3, Si<=0) [RHS<=0]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1220 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #1233, #1234, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #1221 `Ba <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #1277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1227 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #1245, #1250, #1262, #1286, #1287, #1291, #1293 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1241 `Ba <- (Al<=0.3, ID<=3, Mg<=0.3, Na<=0) [RHS<=0]` | #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1279 `Ba <- (Al<=0.3, ID<=2, K<=0.3, Si<=0.1) [RHS<=0]` | #1242, #1275, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1257, #1301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1271 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Si<=0.2) [RHS<=0]` | #1260, #1302 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1269 `Ba <- (Al<=0, K<=0.3, Mg<=0.3, Si<=0.3) [RHS<=0]` | #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1321 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1352 `Fe <- (Al<=0.3, Ca<=2, Si<=0.3) [RHS<=0]` | #1323, #1344 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1347 `Fe <- (ID<=3, K<=0.3) [RHS<=0]` | #1327 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1341 `Fe <- (Ca<=0, K<=0.1, Na<=0.3) [RHS<=0]` | #1357, #1361 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1452 `Type <- (Ca<=2, ID<=3, Na<=0.3) [RHS<=1]` | #1432, #1439 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1447 `Type <- (ID<=3, Mg<=0.3) [RHS<=1]` | #1442 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1455 `Type <- (Al<=0.3, ID<=2, Na<=0.3) [RHS<=0]` | #1457, #1458, #1462 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1461, #1481 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1459 `Type <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=0]` | #1480, #1495, #1506 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1460 `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]` | #1491, #1501 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1471 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #1463, #1482, #1493, #1494, #1498, #1499 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1466 `Type <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0]` | #1492, #1503 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1467 `Type <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0]` | #1496, #1502 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1469, #1470, #1490 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1483 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1500 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #1497 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1309 | `Fe <- (Ca<=3) [RHS<=1]` | 2051 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 1623 |

Copertura: Cov(A→B) = 74.20%, Cov(B→A) = 85.35%; il minimo è 74.20%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1285 regole riduce il termine quadratico di circa **1.4 volte** ((1511/1285)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 846 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_3/soglia_3/rfd_potate_glass_107_3_soglia_3.csv`
