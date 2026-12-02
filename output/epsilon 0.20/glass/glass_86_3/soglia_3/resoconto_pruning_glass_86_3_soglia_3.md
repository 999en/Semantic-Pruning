# Potatura semantica delle RFD — glass_86_3, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_86_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1222 |
| RFD rimosse | 289 |
| Riduzione | 19.1% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1222 |
| Cluster con più di una RFD | 177 |
| Cluster da una sola RFD | 1045 |
| RFD con donor set vuoto (non fuse) | 694 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.53x |

## Lettura del risultato

La riduzione è 19.1% (289 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 177 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 5 regole; rappresentante scelta: #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 813 | `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.3, Si<=0.3) [RHS<=1]` | 5 | 14 | 0.4351 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 853 | `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | 4 | 19 | 0.4163 | 0.0000 | **rappresentante** |
| 854 | `Ca <- (Al<=0.2, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | 4 | 18 | 0.5241 | 0.0526 | sbilanciata (somma distanze 0.5241 contro 0.4163) |

La regola #813 ha 5 attributi LHS contro 4 di #853, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 9 regole; rappresentante scelta: #690 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 615 | `Ca <- (Al<=0.3, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | 4 | 4 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.0000) |
| 616 | `Ca <- (K<=0.3, Na<=0.3, Si<=0, Type<=1) [RHS<=2]` | 4 | 5 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |
| 690 | `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]` | 4 | 2 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #690 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #615 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #31 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #35 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #38 `Mg <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #68, #69 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #55 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #50 | condizione ridondante × 1 |
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.3 | #233 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #234, #237, #238, #240, #242, #243, #245 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #252 `K <- (Al<=0.3, ID<=1, Na<=0.1) [RHS<=0.3]` | #257, #263 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #261 `K <- (Al<=0.1, Ba<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #285 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #267 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #314 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #329 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #372, #380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #573 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #505, #541 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #506 `Ca <- (Mg<=0.3, Si<=0, Type<=2) [RHS<=3]` | #514, #534, #565, #571 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #526 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #508, #527, #580 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #539 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.2, Type<=3) [RHS<=3]` | #509, #577 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #516 `Ca <- (K<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=3]` | #562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #517 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #518 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.3) [RHS<=3]` | #519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #524 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #522 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | #537, #578 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #584 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #542, #543 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557, #579 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #566 `Ca <- (Mg<=0.3, Na<=0.2, Si<=0) [RHS<=3]` | #576 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #587 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.3, Type<=1) [RHS<=3]` | #588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #705 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #601 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #602 `Ca <- (ID<=3, K<=0.3, Si<=0) [RHS<=2]` | #653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #610 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #623, #629 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #612 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.3) [RHS<=2]` | #628, #675 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #643 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #614 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #690 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]` | #615, #616, #657, #674, #695, #704, #713, #718 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #617 `Ca <- (K<=0.3, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #620, #694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #621 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #627 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #699 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=2]` | #631 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #668 `Ca <- (Al<=0.3, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #633, #702 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #634 `Ca <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #701 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #641 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #635, #636 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #688 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #638 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #642 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #645 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #693 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #719 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=2]` | #647, #649 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #661 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #667 `Ca <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=2]` | #663 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #671 `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #707, #712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #672 `Ca <- (ID<=3, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=2]` | #706, #711 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #750 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723, #877 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #724 `Ca <- (Al<=0, Ba<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #729, #813, #848, #854 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #733 `Ca <- (ID<=3, K<=0.1, Si<=0) [RHS<=1]` | #777, #792, #845 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #818 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #736, #737, #823 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #742 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.3) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #743 `Ca <- (Al<=0.3, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #787, #811, #840, #863 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #746 `Ca <- (Al<=0.1, K<=0.1, Na<=0.2, Si<=0) [RHS<=1]` | #793, #833, #873 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #747 `Ca <- (Al<=0, K<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #780 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #748, #761 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #749 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #751 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #800 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #752 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.3) [RHS<=1]` | #831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #753 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.2) [RHS<=1]` | #768, #803, #835, #871 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #758 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #860, #881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #772 `Ca <- (Al<=0.1, K<=0.3, Na<=0, Type<=0) [RHS<=1]` | #781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #791 `Ca <- (Al<=0.3, ID<=1, Si<=0.2) [RHS<=1]` | #783 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #784 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #785 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #788 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=1]` | #859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #795 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.3, Type<=2) [RHS<=1]` | #796, #856 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #836 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #805 `Ca <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #810 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #820 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #829 `Ca <- (K<=0.3, Mg<=0.3, Si<=0, Type<=0) [RHS<=1]` | #855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #869 `Ca <- (Ba<=1, ID<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #889 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Si<=0.1) [RHS<=0]` | #904, #1029 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #930 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #890, #892, #897, #941, #984 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #988 `Ca <- (Al<=0.2, ID<=1, K<=0.3, Si<=0.2) [RHS<=0]` | #895 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #935 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.3) [RHS<=0]` | #896, #905, #971, #996 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #898 `Ca <- (Al<=0.3, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #973 `Ca <- (ID<=3, K<=0.3, Mg<=0.1, Si<=0) [RHS<=0]` | #901, #953, #975, #981 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #1014 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #907 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #933 `Ca <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #934 `Ca <- (ID<=2, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0]` | #960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #939 `Ca <- (ID<=3, K<=0, Na<=0.3, Si<=0) [RHS<=0]` | #945, #982, #997, #1000 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #949 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0, Type<=1) [RHS<=0]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #979 `Ca <- (ID<=3, K<=0, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #993, #998, #1017, #1028 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #994 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #999, #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1036, #1040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1043 `Ba <- (Ca<=0, Si<=0.3) [RHS<=2]` | #1061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1066 `Ba <- (Al<=0.1, Ca<=1, Si<=0.3) [RHS<=2]` | #1058, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1073 `Ba <- (K<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1075, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1088 `Ba <- (Al<=0.3, Ca<=2, K<=0) [RHS<=2]` | #1107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1096 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1114 `Ba <- (Al<=0.3, ID<=3, Na<=0.3) [RHS<=1]` | #1145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1119 `Ba <- (Al<=0.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #1198 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1128, #1184, #1195 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1187 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1127 `Ba <- (Al<=0.3, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1158, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1134 `Ba <- (Ca<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #1166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1136 `Ba <- (Al<=0.3, Na<=0, Type<=0) [RHS<=1]` | #1157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1140 `Ba <- (K<=0, Si<=0, Type<=3) [RHS<=1]` | #1174, #1201 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #1147, #1180 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1148 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.3) [RHS<=1]` | #1181 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1154 `Ba <- (Al<=0.1, Ca<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1155 `Ba <- (K<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1168 `Ba <- (Ca<=3, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #1173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1171 `Ba <- (Al<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1179 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1209 `Ba <- (Al<=0, ID<=3, Na<=0.3) [RHS<=0]` | #1243, #1296 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1211 `Ba <- (Al<=0.2, Na<=0, Si<=0.2) [RHS<=0]` | #1226, #1261, #1289 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1212 `Ba <- (Al<=0.3, Na<=0, Si<=0.1) [RHS<=0]` | #1290 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1229, #1249, #1272, #1282, #1288 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #1220 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1221, #1257, #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1223 `Ba <- (Al<=0, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1224 `Ba <- (Al<=0.1, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1225 `Ba <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #1271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1227 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #1228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1231 `Ba <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=0]` | #1266 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1240 `Ba <- (Al<=0.3, ID<=3, Si<=0) [RHS<=0]` | #1262 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1301 `Ba <- (Al<=0.3, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1242, #1275 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1286 `Ba <- (Al<=0.2, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #1245, #1250, #1293 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1247 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1260 `Ba <- (Al<=0.1, Ca<=1, K<=0, Mg<=0.3, Si<=0.3) [RHS<=0]` | #1302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1269 `Ba <- (Al<=0, K<=0.3, Mg<=0.3, Si<=0.3) [RHS<=0]` | #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1273 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.3, Na<=0) [RHS<=0]` | #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1279 `Ba <- (Al<=0.3, ID<=2, K<=0.3, Si<=0.1) [RHS<=0]` | #1277 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #1280 `Ba <- (Al<=0, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0]` | #1285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1284 `Ba <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0]` | #1287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1312 `Fe <- (RI<=0.3) [RHS<=1]` | #1309, #1313, #1315 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #1344 `Fe <- (Al<=0.3, Si<=0.3, Type<=2) [RHS<=0]` | #1323, #1352 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1326 `Fe <- (Mg<=0.3, Si<=0.3) [RHS<=0]` | #1345, #1362 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1347 `Fe <- (ID<=3, K<=0.3) [RHS<=0]` | #1360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1355 `Fe <- (Al<=0.3, Si<=0) [RHS<=0]` | #1367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1397 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #1419, #1421 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1439 `Type <- (Ba<=1, ID<=3, Na<=0.3) [RHS<=1]` | #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1447 `Type <- (ID<=3, Mg<=0.3) [RHS<=1]` | #1442 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1455 `Type <- (Al<=0.3, ID<=2, Na<=0.3) [RHS<=0]` | #1462, #1481, #1483, #1490, #1496, #1506 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1456, #1466, #1503 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1467 `Type <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0]` | #1457, #1459, #1501, #1502 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #1460 `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]` | #1505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1461 `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]` | #1470 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1500 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #1468 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1471 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #1493 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475, #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1495 `Type <- (ID<=2, K<=0.3, Mg<=0) [RHS<=0]` | #1480, #1492 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1040 | `Ba <- (Fe<=3) [RHS<=3]` | 2522 |
| 1042 | `Ba <- (Type<=3) [RHS<=3]` | 1795 |

Copertura: Cov(A→B) = 70.04%, Cov(B→A) = 100.00%; il minimo è 70.04%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1222 regole riduce il termine quadratico di circa **1.5 volte** ((1511/1222)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 694 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_3/soglia_3/rfd_potate_glass_86_3_soglia_3.csv`
