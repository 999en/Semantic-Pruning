# Potatura semantica delle RFD — glass_43_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_43_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1246 |
| RFD rimosse | 265 |
| Riduzione | 17.5% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1246 |
| Cluster con più di una RFD | 123 |
| Cluster da una sola RFD | 1123 |
| RFD con donor set vuoto (non fuse) | 781 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.47x |

## Lettura del risultato

La riduzione è 17.5% (265 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 123 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 723 | `Ca <- (Al<=0.2, ID<=3, K<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | 5 | 5 | 0.1667 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 851 | `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | 4 | 5 | 0.1667 | 0.0000 | **rappresentante** |
| 879 | `Ca <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.2) [RHS<=1]` | 4 | 5 | 0.1667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #723 ha 5 attributi LHS contro 4 di #851, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1458 | `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | 3 | 5 | 0.4000 | 0.0000 | **rappresentante** |
| 1506 | `Type <- (ID<=1, Na<=0.3, Si<=0.3) [RHS<=0]` | 3 | 4 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.4000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1458 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1506 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #31 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #35 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #55, #56, #66 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #63 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #69 | condizione ridondante × 1 |
| RHS=Si, soglia 0.3 | #233 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #234, #235, #236, #237, #238, #239, #240, #241, #242, #243, #244, #245, #246, #247 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #248 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #249, #250 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #289 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #279, #280, #290 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #345 `K <- (Al<=0.2, Mg<=0, Si<=0, Type<=0) [RHS<=0.2]` | #322, #342, #357, #367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #329 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #372, #380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #505 `Ca <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=3]` | #541, #573 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #526 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #508 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #509 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.2, Type<=2) [RHS<=3]` | #539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #511 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=3]` | #586 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #565 `Ca <- (Mg<=0.2, Na<=0.3, Si<=0) [RHS<=3]` | #514, #571, #576 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #516 `Ca <- (K<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=3]` | #572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #517 `Ca <- (K<=0.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=3]` | #585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #583 `Ca <- (ID<=3, Na<=0.3, Si<=0.3) [RHS<=3]` | #518, #519 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #520 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #544, #546, #549, #589 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #522 `Ca <- (Al<=0, K<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #587 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #525 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #580 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #527 `Ca <- (Al<=0, Si<=0.3, Type<=0) [RHS<=3]` | #561 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #530 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | #537, #578 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #542 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=3]` | #543, #584 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557, #579 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #612, #618, #621, #627, #628, #640, #642, #667, #669 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #593 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #668, #672, #702, #706, #711 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #597 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1) [RHS<=2]` | #652 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #705 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #601 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #604 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.3) [RHS<=2]` | #648 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #610 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #613 `Ca <- (Al<=0, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=2]` | #710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #616 `Ca <- (K<=0.3, Na<=0.3, Si<=0, Type<=1) [RHS<=2]` | #695, #713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #622 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.3) [RHS<=2]` | #670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #626 `Ca <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=2]` | #629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #699 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=2]` | #631 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #641 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #678 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #719 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=2]` | #647, #649 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #662 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #675 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #665 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #663 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #671 `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #707, #712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #690 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]` | #704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #692 `Ca <- (Al<=0.3, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=2]` | #701 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #721 `Ca <- (Al<=0.1, ID<=3, Na<=0) [RHS<=1]` | #722, #752, #753, #759, #760, #764, #765, #768, #772, #781, #791, #803, #815, #817, #819, #825, #827, #831, #835, #867, #869, #880, #883 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723, #788, #879 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #724 `Ca <- (Al<=0, Ba<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #729 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #807, #859 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #737 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #736, #818, #823 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #740 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #742 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.3) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #747 `Ca <- (Al<=0, K<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #832, #834, #874 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #749 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #795, #796, #800, #812 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #750 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #794 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #751 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #797 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #756 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=1]` | #872, #876 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #786 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #757 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #758 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #782 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.3) [RHS<=1]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #783 `Ca <- (Al<=0.3, Ba<=0, ID<=1, Si<=0.3) [RHS<=1]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #784 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #824, #852, #877 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #785 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #836 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #884 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #802 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #804 `Ca <- (K<=0, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #830 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #813 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #882 `Ca <- (Al<=0.2, ID<=3, Na<=0.2, Si<=0.3) [RHS<=1]` | #860 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #866 `Ca <- (Ba<=1, ID<=2, Na<=0.1, Si<=0.3) [RHS<=1]` | #870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #889 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Si<=0.1) [RHS<=0]` | #898, #944, #951, #980, #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #1001 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #895, #900, #904, #914, #922, #931, #932, #933, #937, #940, #952, #962, #963, #967, #968, #983, #985, #988, #1008, #1009, #1011, #1013, #1016, #1031, #1032 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #1014 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #907 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1012 `Ca <- (Al<=0.1, ID<=3, Na<=0.2, Si<=0.1) [RHS<=0]` | #999, #1018, #1021, #1022, #1023, #1029 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #1019 `Ca <- (Al<=0.3, ID<=3, Mg<=0, Na<=0.1) [RHS<=0]` | #1005 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1015 `Ca <- (Al<=0, ID<=3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1036, #1040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1066 `Ba <- (Al<=0.1, Ca<=1, Si<=0.3) [RHS<=2]` | #1058, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1075 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3) [RHS<=2]` | #1089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1084 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #1088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1114 `Ba <- (Al<=0.3, ID<=3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1139 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #1191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1188 `Ba <- (Ca<=0, Si<=0.3, Type<=3) [RHS<=1]` | #1154, #1164 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1249, #1282, #1288 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1221, #1242, #1257, #1275, #1277, #1279, #1301, #1304 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #1283 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #1243 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1270 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3, Si<=0.1) [RHS<=0]` | #1247 | condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1317 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #1361 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1344 `Fe <- (Al<=0.3, Si<=0.3, Type<=2) [RHS<=0]` | #1323, #1352 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1360 `Fe <- (ID<=3, Mg<=0.3) [RHS<=0]` | #1327 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1364 `Fe <- (ID<=3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1439, #1452 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1441 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #1442, #1447 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1457 `Type <- (ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1461, #1468, #1469, #1470, #1501 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1462, #1466, #1503, #1506 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1505 `Type <- (ID<=3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1460, #1500 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1467 `Type <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0]` | #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1036 | `Ba <- (Ca<=3) [RHS<=3]` | 1094 |
| 1042 | `Ba <- (Type<=3) [RHS<=3]` | 994 |

Copertura: Cov(A→B) = 67.32%, Cov(B→A) = 89.01%; il minimo è 67.32%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1246 regole riduce il termine quadratico di circa **1.5 volte** ((1511/1246)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 781 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_2/soglia_3/rfd_potate_glass_43_2_soglia_3.csv`
