# Potatura semantica delle RFD — glass_107_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_107_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1288 |
| RFD rimosse | 223 |
| Riduzione | 14.8% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1288 |
| Cluster con più di una RFD | 141 |
| Cluster da una sola RFD | 1147 |
| RFD con donor set vuoto (non fuse) | 786 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.38x |

## Lettura del risultato

La riduzione è 14.8% (223 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 141 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 2 regole; rappresentante scelta: #705 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 601 | `Ca <- (Ba<=0, K<=0.3, Mg<=0, Si<=0.3, Type<=3) [RHS<=2]` | 5 | 9 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 705 | `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | 4 | 10 | 0.0000 | 0.0000 | **rappresentante** |

La regola #601 ha 5 attributi LHS contro 4 di #705, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 4 regole; rappresentante scelta: #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 499 | `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Na<=0.3) [RHS<=3]` | 4 | 171 | 0.5563 | 0.1795 | sbilanciata (somma distanze 0.5563 contro 0.3408) |
| 537 | `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=3]` | 4 | 193 | 0.4169 | 0.0725 | sbilanciata (somma distanze 0.4169 contro 0.3408) |
| 538 | `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | 4 | 179 | 0.3408 | 0.0000 | **rappresentante** |
| 578 | `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.3) [RHS<=3]` | 4 | 171 | 0.4289 | 0.0888 | sbilanciata (somma distanze 0.4289 contro 0.3408) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #538 ha la somma di distanze minima (0.3408). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #499 (0.5563). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #38 `Mg <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #54 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #63 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #69 | condizione ridondante × 1 |
| RHS=Al, soglia 0.3 | #139 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #143, #145, #148, #154, #160, #161, #165, #172 | a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Al, soglia 0.3 | #146 `Al <- (ID<=2, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.2 | #181 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #192, #201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #252 `K <- (Al<=0.3, ID<=1, Na<=0.1) [RHS<=0.3]` | #257, #263 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #267 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #268 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #367 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #323 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | #499, #537, #578 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #505 `Ca <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=3]` | #532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #508 `Ca <- (Al<=0, Ba<=2, Si<=0.2, Type<=2) [RHS<=3]` | #580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #567 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Si<=0.3) [RHS<=3]` | #510, #555, #557 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #512 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #534 `Ca <- (Al<=0.3, Mg<=0.3, Si<=0) [RHS<=3]` | #514 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #562 `Ca <- (Al<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=3]` | #516, #572 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #518 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.3) [RHS<=3]` | #519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #524 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #522 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #530 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #541, #573 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #539 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.2, Type<=3) [RHS<=3]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #584 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #542, #543 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #554 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #566 `Ca <- (Mg<=0.3, Na<=0.2, Si<=0) [RHS<=3]` | #576 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #631, #708 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #597 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1) [RHS<=2]` | #697 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #705 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #601 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #662 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #603 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #604 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.3) [RHS<=2]` | #648 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #612 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.3) [RHS<=2]` | #618, #628, #675 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #643 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #616, #674, #693, #718 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #625 `Ca <- (Ba<=1, K<=0, Na<=0.2, Si<=0.3, Type<=2) [RHS<=2]` | #626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #702 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Si<=0.2) [RHS<=2]` | #633, #634 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #641 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #635, #636 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #649 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=2]` | #647, #719 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #661 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #668 `Ca <- (Al<=0.3, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #672 `Ca <- (ID<=3, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=2]` | #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #684, #703 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #690 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]` | #695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #707 `Ca <- (Ba<=1, ID<=3, Na<=0.2, Si<=0.3) [RHS<=2]` | #712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #729 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #730 `Ca <- (Al<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #771, #774, #834 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #818 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #736, #737, #823 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #742 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.3) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #752 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.3) [RHS<=1]` | #753, #764, #768, #831, #835 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #756 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=1]` | #794, #797 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #760 `Ca <- (Ba<=1, ID<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #869, #880 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #765 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=0) [RHS<=1]` | #886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #769 `Ca <- (ID<=2, K<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #770 `Ca <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #782 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.3) [RHS<=1]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #791 `Ca <- (Al<=0.3, ID<=1, Si<=0.2) [RHS<=1]` | #783, #847 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #828 `Ca <- (K<=0.2, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #785, #887 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #811 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #787, #840 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #795 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.3, Type<=2) [RHS<=1]` | #796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #836 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #805 `Ca <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #810 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #813, #814 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #820 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #824 `Ca <- (ID<=2, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=1]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #829 `Ca <- (K<=0.3, Mg<=0.3, Si<=0, Type<=0) [RHS<=1]` | #833, #863 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #879 `Ca <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.2) [RHS<=1]` | #859 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #882 `Ca <- (Al<=0.2, ID<=3, Na<=0.2, Si<=0.3) [RHS<=1]` | #860 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #889 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Si<=0.1) [RHS<=0]` | #978, #1029 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1001 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #895, #905, #988 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #908 `Ca <- (Al<=0.1, K<=0.1, Mg<=0, Na<=0, Si<=0.3) [RHS<=0]` | #914, #922, #926, #936, #943, #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #909 `Ca <- (Al<=0, K<=0.1, Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=0]` | #918, #927 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #930 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #934, #960, #993, #996, #997, #1019 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #931 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #994 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #980 `Ca <- (ID<=3, K<=0.3, Mg<=0.2, Na<=0.2, Si<=0.2) [RHS<=0]` | #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #1014 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #999 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #1039 `Ba <- (RI<=0.3) [RHS<=3]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1057 `Ba <- (Al<=0.2, Si<=0.1, Type<=3) [RHS<=2]` | #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1066 `Ba <- (Al<=0.1, Ca<=1, Si<=0.3) [RHS<=2]` | #1058, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1065 `Ba <- (Na<=0.3, Si<=0) [RHS<=2]` | #1070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1073 `Ba <- (K<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1075, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1077 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.3) [RHS<=2]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1096 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1152 `Ba <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1114, #1207 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #1115 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=1]` | #1150 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1178, #1184, #1195 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1145, #1187 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1127 `Ba <- (Al<=0.3, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1134, #1158, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1138 `Ba <- (K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1172 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1165 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #1147, #1180 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1162 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #1155, #1182 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1171 `Ba <- (Al<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1179 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1221, #1257, #1277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1225 `Ba <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #1260, #1302 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1297 `Ba <- (Al<=0.1, ID<=3, K<=0) [RHS<=0]` | #1238, #1246, #1278, #1284 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #1279 `Ba <- (Al<=0.3, ID<=2, K<=0.3, Si<=0.1) [RHS<=0]` | #1242, #1275, #1301, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1247 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1283 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #1296 | condizione ridondante × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1321 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1344 `Fe <- (Al<=0.3, Si<=0.3, Type<=2) [RHS<=0]` | #1323, #1352 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1360 `Fe <- (ID<=3, Mg<=0.3) [RHS<=0]` | #1327 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1355 `Fe <- (Al<=0.3, Si<=0) [RHS<=0]` | #1367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1357 `Fe <- (Ca<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #1361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1439, #1452 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1441 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #1442 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1503 `Type <- (Ca<=2, ID<=1, Na<=0.3) [RHS<=0]` | #1458, #1466 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1467 `Type <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0]` | #1459, #1502 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1461 `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]` | #1501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1491 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1480 `Type <- (ID<=3, K<=0.3, Mg<=0, Si<=0.3) [RHS<=0]` | #1492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1483 `Type <- (Al<=0.3, Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1498 `Type <- (Al<=0.3, ID<=3, K<=0, Mg<=0.2) [RHS<=0]` | #1499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1313 | `Fe <- (Ba<=3) [RHS<=1]` | 3011 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 2338 |

Copertura: Cov(A→B) = 73.05%, Cov(B→A) = 99.33%; il minimo è 73.05%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1288 regole riduce il termine quadratico di circa **1.4 volte** ((1511/1288)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 786 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_5/soglia_3/rfd_potate_glass_107_5_soglia_3.csv`
