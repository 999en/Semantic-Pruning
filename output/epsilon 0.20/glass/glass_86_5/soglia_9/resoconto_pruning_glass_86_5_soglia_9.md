# Potatura semantica delle RFD — glass_86_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_86_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 5733 |
| RFD rimosse | 5915 |
| Riduzione | 50.8% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 5733 |
| Cluster con più di una RFD | 1591 |
| Cluster da una sola RFD | 4142 |
| RFD con donor set vuoto (non fuse) | 3239 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.13x |

## Lettura del risultato

La riduzione è 50.8% (5915 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1591 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=3. Cluster di 8 regole; rappresentante scelta: #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7047 | `Ca <- (Ba<=2, K<=0.9, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | 5 | 456 | 0.5994 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 7410 | `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | 4 | 544 | 0.6632 | 0.0000 | **rappresentante** |

La regola #7047 ha 5 attributi LHS contro 4 di #7410, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Al, soglia RHS=0.7. Cluster di 12 regole; rappresentante scelta: #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1962 | `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | 5 | 5 | 0.4000 | 0.0000 | **rappresentante** |
| 1965 | `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | 5 | 5 | 0.4000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 2188 | `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | 5 | 4 | 2.0000 | 0.2000 | sbilanciata (somma distanze 2.0000 contro 0.4000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1962 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #2188 (2.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #40 `Na <- (Al<=0.1, Ca<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #11, #12, #13, #14, #53, #55, #57 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #25 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #42, #44, #45 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.9 | #51 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #33 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #43 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #65 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=0.9, Si<=0.1) [RHS<=0.8]` | #66 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #95 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #67 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #69 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #79, #91 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.7 | #125 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #110 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #160 `Na <- (Al<=0.1, ID<=4, K<=0, Si<=0.1) [RHS<=0.6]` | #144, #145 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #155 `Na <- (Al<=0.1, Ca<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #175 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #245 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #239, #288, #321, #331, #333, #436 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #268 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #249 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #254 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.9]` | #256, #257 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #287 `Mg <- (Al<=0.5, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2, Type<=0) [RHS<=0.9]` | #258 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #410 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #259, #342, #343, #344 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #415 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #260, #337, #346, #428 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #266 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #270, #292, #318, #327, #328 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #368 `Mg <- (Al<=0.8, Ca<=0, ID<=9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #272, #320, #370, #394, #486 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #274, #314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #289 `Mg <- (Al<=0.2, Ca<=0, ID<=9, K<=0.3, Na<=0.6) [RHS<=0.9]` | #395, #412, #430, #462 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #293 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #454 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #302 `Mg <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #480 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #307, #380 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #309 `Mg <- (Al<=0.2, ID<=9, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #310 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #400 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #312, #313, #385, #386, #390 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #323 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #324 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #383 `Mg <- (Al<=0.6, Ca<=1, ID<=6, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #469 `Mg <- (Ca<=1, K<=0.2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #609 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #493, #549, #588, #615, #671, #672, #674 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #614, #650, #652 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #511 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #515, #531 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #541 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #516, #642 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #532 `Mg <- (Al<=0.9, Ca<=0, ID<=4, K<=0.3, Na<=0.6) [RHS<=0.8]` | #517, #518, #519, #533, #553, #555, #584, #586, #597, #598, #599, #601, #604, #643 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.8 | #529 `Mg <- (Al<=0.3, Ca<=1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #542 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #610 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #545, #546 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #618 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #548, #558, #644, #670 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #552 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #566, #653 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #595 `Mg <- (Ca<=0, ID<=7, Na<=0.6, Si<=0.2) [RHS<=0.8]` | #580, #600, #603, #605, #607 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.8 | #585 `Mg <- (Al<=0.2, Ca<=0, ID<=9, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #602 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #590 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #645, #657, #660, #662 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #592 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #616 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #620, #647 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #698 `Mg <- (Al<=0.5, Ca<=0, ID<=2, K<=0.1, Si<=0.8) [RHS<=0.7]` | #680 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #758 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #682, #780 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #684 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #713 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #754 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #794 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #691, #692, #694, #700, #728, #730, #740, #741, #744, #755, #756, #757 | condizione ridondante × 12 |
| RHS=Mg, soglia 0.7 | #699 `Mg <- (Al<=0.1, Ca<=0, ID<=9, K<=0.1, Si<=0.8) [RHS<=0.7]` | #695, #703, #704, #707, #742, #767 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #720 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #772, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #723 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #776 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #727 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #788 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #746 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #774 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #782 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #785 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #786, #789 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #806 `Mg <- (Al<=0.8, Ca<=0, ID<=9, K<=0.3, Na<=0.6, Si<=0.5) [RHS<=0.6]` | #829, #832, #833 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.6 | #870 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #807, #812, #813, #817, #821, #822, #823, #825, #834, #858, #859, #860 | condizione ridondante × 12 |
| RHS=Mg, soglia 0.6 | #875 `Mg <- (Ca<=0, ID<=7, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #808, #830 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #882 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1002 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #883, #917, #984, #992, #995 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #884, #971, #986 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #888 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #891, #893 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #945 `Mg <- (ID<=5, K<=0.1, Na<=0) [RHS<=0.5]` | #892 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1007 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.6) [RHS<=0.5]` | #894, #895, #896, #903, #908, #910, #911, #914, #918, #920, #921, #942, #950, #951, #952, #958, #988, #1008, #1013 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #960 `Mg <- (Al<=0.8, Ca<=0, ID<=5, Na<=0.6, Si<=0.5) [RHS<=0.5]` | #899, #933, #934, #937, #938, #939, #962, #979, #980 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1027 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #904, #935, #948, #970, #973, #975, #976, #977, #981, #982, #997, #1001, #1006, #1033 | condizione ridondante × 14 |
| RHS=Mg, soglia 0.5 | #916 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #915, #927 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #925 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #929 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.7, Si<=0.5) [RHS<=0.5]` | #932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1016 `Mg <- (ID<=5, Na<=0, Si<=0.1) [RHS<=0.5]` | #1009, #1011, #1018, #1020 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.4 | #1048 `Mg <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.3) [RHS<=0.4]` | #1036, #1038, #1049, #1082 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1051 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1068 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #1080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1123 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #1090, #1108, #1120, #1124, #1167 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.3 | #1107 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #1091, #1098, #1109, #1132, #1133, #1173, #1185 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #1161 `Mg <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0.3]` | #1092, #1113, #1148 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.3 | #1110 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1159, #1160, #1177, #1178 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1117 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #1154 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1119 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1127 `Mg <- (Al<=0.1, Ca<=1, ID<=5, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1188 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1128 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1155, #1166 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #1157 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #1158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1164 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1257 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #1190, #1191 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #1221 `Mg <- (Al<=0.2, ID<=2, K<=0.3, Na<=0) [RHS<=0.2]` | #1192, #1197, #1204, #1213, #1222, #1239, #1240, #1251, #1255, #1261 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.2 | #1208 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #1203 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1218 `Mg <- (ID<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #1249 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1243 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #1229, #1230, #1242, #1246, #1267 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #1254 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #1252, #1259 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.1 | #1268 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #1269, #1309, #1320, #1321, #1322, #1328, #1329, #1331, #1332, #1334 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #1325 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #1327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1482, #1483 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1479, #1527, #1637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1481, #1529, #1638 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1478, #1524, #1587 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1356, #1477 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360, #1596 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1405, #1559 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1364 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #1656 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1376 `Al <- (ID<=9, K<=0.9, Mg<=0.3, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #1365, #1367, #1569, #1571 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #1541 `Al <- (Ca<=2, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1470, #1528, #1536, #1542 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1393, #1400, #1424, #1493, #1547 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1461 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #1369, #1399, #1590, #1607 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1381, #1401, #1422, #1425, #1546 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1518 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #1378, #1465 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1379 `Al <- (ID<=3, K<=0.4, Mg<=0.9, Si<=0.4) [RHS<=0.9]` | #1467, #1468 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382, #1432, #1475, #1543 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1640 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1383, #1464, #1471, #1526, #1544, #1620 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1384 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1540, #1566 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1517 `Al <- (ID<=8, K<=0.3, Si<=0) [RHS<=0.9]` | #1385, #1555, #1579, #1618, #1642, #1647 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1395 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1398, #1404, #1423, #1503 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1430, #1455, #1491, #1589, #1609, #1635 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1406 `Al <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1501, #1578 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1414, #1441, #1442, #1509, #1623, #1624 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1417 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1421 `Al <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0, Si<=0.5) [RHS<=0.9]` | #1502 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1427 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1436 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1610, #1612, #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1439 `Al <- (Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1489 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1443 `Al <- (K<=0.9, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1444, #1552, #1572, #1628 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1451, #1545 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1459 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #1605 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1466, #1474 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1469, #1473, #1520, #1585 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1476, #1553, #1554, #1557 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1484 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #1584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1485 `Al <- (Ba<=0, ID<=8, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1614, #1616 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1603 `Al <- (Ca<=1, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1505 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1506 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #1521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1511, #1659 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1581 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1512, #1580, #1646, #1677, #1678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1608 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1531 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1538, #1539, #1562, #1564, #1565 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1568 `Al <- (K<=0.4, Si<=0, Type<=0) [RHS<=0.9]` | #1648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1665, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1594 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1611, #1613, #1671 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1621 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1737 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #1680, #1681, #1682, #1738, #1760, #1773, #1777, #1787, #1788, #1789, #1796, #1902, #1903 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.8 | #1880 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #1683, #1719, #1720, #1765, #1831 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #1685 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #1745, #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1686 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #1747, #1748, #1875, #1878 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #1844 `Al <- (ID<=9, K<=0.3, Na<=0.1, Si<=0.9) [RHS<=0.8]` | #1687, #1695 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1688 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #1899 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1689 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #1784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1696 `Al <- (ID<=9, K<=0, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #1690, #1699, #1846 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1692 `Al <- (Ca<=2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #1698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1702, #1811, #1870 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1703 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1704, #1886, #1888, #1898, #1905, #1906 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1722, #1735, #1736, #1762, #1790 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1714, #1723, #1724, #1733, #1734, #1791, #1792 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1713 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #1882 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1715 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1891, #1896, #1897 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1726 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #1725, #1728, #1766, #1769, #1834, #1925 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1793 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #1727, #1768, #1818 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1729 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1732 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #1887, #1907 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1742 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1842, #1843, #1900 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1763, #1814, #1820, #1847, #1852, #1915, #1927 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1845 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #1764 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1770, #1810, #1926 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1804, #1827, #1830, #1840, #1841, #1868 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1854, #1857, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1853 `Al <- (ID<=1, K<=0.9, Na<=0.9, Si<=0.1) [RHS<=0.8]` | #1916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1908 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1858, #1912 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1909 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #1895, #1911 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #1934, #1935, #1937, #2006, #2028, #2034, #2040, #2043, #2184, #2217 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #1936, #1938, #1939, #1940, #1949, #1991, #2032, #2175 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1941 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #1942, #1988, #1997, #2000, #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1943 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #1998, #2123, #2140, #2141, #2183, #2205 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2012 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.7]` | #1945, #2016, #2023 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1946 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1952, #2096 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1950 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #1953, #2089 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1954 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #2014, #2122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1957, #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1958 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #2151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1965, #1971, #1981, #2037, #2144, #2165, #2167, #2187, #2188, #2193, #2202 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1963 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1982, #2038 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2135 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #1964, #2147, #2155, #2168, #2191, #2192 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #1972 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1969, #2159, #2160, #2163, #2189 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1973 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2164, #2196, #2203 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1978 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #1979, #2007, #2082 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1989 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #2053, #2149, #2223 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1992, #1994, #2022, #2108, #2110, #2153, #2214 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2161 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2052, #2079, #2097, #2100, #2101, #2114, #2210, #2227 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2099 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2015 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2017, #2103, #2107, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2098 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #2019, #2084, #2225 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2027 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #2090, #2127 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2058 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #2156 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2109, #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2083, #2102, #2157, #2224 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2105 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2085, #2104, #2158, #2229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2086 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2095 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #2154, #2170 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2133 `Al <- (Ba<=0, ID<=9, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #2134, #2145, #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #2138 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #2150, #2166, #2201 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2230, #2231, #2232, #2233, #2236, #2237, #2239, #2240, #2292, #2306, #2355, #2433, #2458, #2469, #2528 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #2242 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #2295, #2378, #2418, #2419, #2471, #2473, #2540 | condizione ridondante × 7 |
| RHS=Al, soglia 0.6 | #2245 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #2483, #2495, #2505, #2506, #2508, #2514 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2403 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #2246, #2305, #2308, #2309, #2311, #2313, #2317, #2318, #2329, #2330, #2392, #2393, #2394, #2411, #2434, #2459, #2526 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2254 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #2259, #2286, #2312, #2475, #2538 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2256 `Al <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.2) [RHS<=0.6]` | #2258, #2262, #2288, #2399 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2267, #2268, #2315, #2316, #2328, #2402, #2404, #2456, #2481, #2482 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2280 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2467, #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2287 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #2510 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2293 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=2) [RHS<=0.6]` | #2537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2472, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2297, #2502, #2519, #2520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2388 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2310 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #2314, #2420, #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2332 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #2345, #2349, #2351, #2359, #2397, #2398, #2432, #2439, #2444, #2445, #2498 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2497 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #2346, #2347, #2348, #2389, #2390, #2440, #2442, #2486, #2491, #2496, #2511, #2529 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446, #2513 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2501 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #2354, #2356, #2391, #2443, #2503, #2504 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2408 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2409, #2542 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2407, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2447 `Al <- (Ba<=0, Ca<=1, ID<=9, Mg<=0, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #2531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2493 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2607 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #2553, #2556, #2623, #2629, #2637, #2654, #2676, #2679, #2680, #2684, #2687, #2689, #2695, #2696, #2707, #2727, #2729, #2770, #2775 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2575, #2576, #2609, #2705, #2740 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2587, #2732, #2744 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2670 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2580, #2624, #2674, #2690, #2702, #2767, #2768 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2586 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #2722, #2739 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2590 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2600 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #2718, #2757 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2632 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #2646, #2650, #2653, #2655, #2662, #2701, #2751, #2769 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2742 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2649, #2698, #2709, #2749 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2651 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #2717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2748, #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2737 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #2781 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2763 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.9, Si<=0.1) [RHS<=0.5]` | #2784 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2882, #2906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2794 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2883, #2907 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2834 `Al <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.1) [RHS<=0.4]` | #2884, #2893, #2895 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2922 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #2923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3099 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #3098, #3162, #3169, #3258, #3265, #3266, #3268, #3295, #3302, #3306 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3100 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #3112, #3123, #3124, #3170, #3267, #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3101 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #3115, #3120 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3341 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #3102, #3181, #3235, #3236, #3281, #3316, #3319, #3320 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3116, #3190, #3241 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3106, #3107, #3125, #3293 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3108 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3119, #3261 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3109 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #3111, #3113, #3117, #3259 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3110 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #3118, #3260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3114 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3296 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #3122, #3136, #3137, #3178, #3180, #3183, #3184, #3192, #3210, #3217, #3226 | condizione ridondante × 11 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3213 `Si <- (Al<=0.2, ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.9]` | #3148 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208, #3211, #3212 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3161 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #3221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3165 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3193, #3194, #3303, #3304, #3310, #3311 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3168 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3307 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3204 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3339 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #3209 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3222, #3264, #3340 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3237 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3229 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3274 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3238, #3239, #3330 | sbilanciata × 3 |
| RHS=Si, soglia 0.9 | #3244 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3248, #3278, #3291 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3366 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3355 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3493 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3362, #3417, #3538 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3371, #3375, #3607 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3388, #3429, #3430, #3462, #3465, #3468, #3469, #3508, #3618, #3627 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3405 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #3390, #3397, #3398, #3401, #3413, #3416, #3494, #3497, #3498, #3500, #3502, #3503, #3504, #3505, #3507, #3509, #3510 | condizione ridondante × 17 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3391, #3396, #3453, #3485, #3491, #3591 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3392, #3456, #3483 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3399 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #3394, #3400, #3530, #3559, #3596 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3395 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #3555 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3606 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #3415 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3506 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.9) [RHS<=0.8]` | #3422, #3428, #3457, #3463, #3470 | condizione ridondante × 5 |
| RHS=Si, soglia 0.8 | #3431 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.8]` | #3610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3432 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #3466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3440 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #3511, #3611 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3489, #3563, #3592 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3490 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #3549 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3492 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3501 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3621, #3625 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3550 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3556 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #3597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3635 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #3640, #3661, #3705, #3707, #3709, #3710, #3711 | condizione ridondante × 7 |
| RHS=Si, soglia 0.7 | #3636 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3638, #3642 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3672 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #3684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3674 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #3686, #3690, #3691, #3692 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.7 | #3708 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #3682 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #3706 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3683, #3694 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3715 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #3716, #3718, #3722, #3726, #3739, #3752, #3754 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #3717 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #3723, #3729 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3755 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #3756, #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #3768 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #3775, #3776, #3777, #3828, #3830, #3831, #3832 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3792, #3804, #3829 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3788 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #3797, #3808, #3809, #3812, #3815, #3817 | condizione ridondante × 6 |
| RHS=Si, soglia 0.5 | #3793 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.2, Na<=0.3) [RHS<=0.5]` | #3816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #3862 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #3851, #3871, #3872, #3873, #3874, #3875, #3876, #3877, #3878, #3879, #3880 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=Si, soglia 0.3 | #3894 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #3895, #3905, #3906, #3907, #3908, #3917, #3918, #3919, #3920, #3921, #3922, #3923, #3924 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #3926 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #3928 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3939 `K <- (Al<=0.8, Ba<=2, Ca<=1, Na<=0.7, Type<=3) [RHS<=0.9]` | #3930, #3937, #3952 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3985 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3932, #4001 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #4020 `K <- (Al<=0.5, Ca<=1, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3936, #3938 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3940, #3979, #3998, #3999, #4018, #4019 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #4010 `K <- (Al<=0.9, Ba<=1, Ca<=1, Si<=0.5) [RHS<=0.9]` | #3941, #3960, #4000, #4003, #4017 | sbilanciata × 5 |
| RHS=K, soglia 0.9 | #4029 `K <- (Al<=0.9, Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=0.9]` | #3942, #3946, #3950, #3958 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #3981 `K <- (Ca<=0, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3944, #3945, #3968, #3984, #3988, #4015, #4016 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3949 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #4007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3951, #3955, #3965, #3967, #3975, #3976, #3990, #3991 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3956 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #3953, #3989, #3993 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #4009 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.9) [RHS<=0.9]` | #3954, #3959, #3964, #3974, #4002, #4014 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #4004 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #3963, #3997, #4011 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3969 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=0.9]` | #3978, #3986, #3987, #3994 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3971, #3983, #4023, #4024, #4026 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #3977 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.6) [RHS<=0.9]` | #3992 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3982 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #4025, #4028 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #4005 `K <- (Al<=0.9, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4006 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #4022, #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #4008 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #4013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4033 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #4049, #4158 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4161 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4148 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #4037, #4047, #4057, #4063, #4114, #4120, #4162, #4189 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4038, #4232 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4112 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.5, Type<=3) [RHS<=0.8]` | #4039, #4056, #4121, #4190 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4111 `K <- (Ca<=1, ID<=7, Si<=0.9) [RHS<=0.8]` | #4041, #4086, #4088, #4218, #4220, #4245, #4246 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #4076 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #4042, #4146 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4087, #4092, #4093, #4103, #4129, #4136, #4153, #4211, #4259, #4284 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4169 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #4048, #4053, #4247 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4124 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #4050, #4125 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4059, #4233, #4235, #4254, #4255, #4273 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4052 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #4227 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4054, #4098, #4170 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4243 `K <- (Al<=0.8, Ba<=1, Ca<=1, Na<=0.1) [RHS<=0.8]` | #4055, #4107, #4116, #4186 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4082, #4173, #4175, #4176 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4147 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.9) [RHS<=0.8]` | #4062, #4113, #4145, #4155, #4224 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4065 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4130 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4174 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4067 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #4109, #4149, #4195, #4209, #4214, #4215, #4222, #4230, #4252, #4253, #4258, #4264 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4068, #4095, #4157, #4192, #4193, #4225, #4228, #4251, #4274 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #4069 `K <- (Al<=0.8, Ca<=1, Mg<=0.5, Si<=0.9, Type<=1) [RHS<=0.8]` | #4115, #4206 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4070 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4266 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4204 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4164, #4168, #4231, #4238, #4249 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4229 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #4079, #4080, #4083, #4172 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4272 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #4081, #4271 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4084, #4135, #4207 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4210 `K <- (Al<=0.4, Ca<=1, ID<=9, Type<=0) [RHS<=0.8]` | #4090, #4144, #4151, #4212, #4268 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4102 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4244 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4101 `K <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.5, Type<=4) [RHS<=0.8]` | #4202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4117 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #4181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4187 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #4118, #4159 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4119 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.8]` | #4154, #4188 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4234 `K <- (Ca<=2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4126, #4131 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4127 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #4133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4138 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #4163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4139 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4140, #4219, #4267 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4141 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4142, #4281 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4262 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #4150, #4261 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4165 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4240, #4250 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4260 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4167, #4178, #4179 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4270 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4171, #4198 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4182 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #4226 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4199 `K <- (Al<=0.9, Ba<=0, Na<=0.1, Si<=0.9, Type<=3) [RHS<=0.8]` | #4200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4208 `K <- (Ba<=0, Na<=0.9, Si<=0) [RHS<=0.8]` | #4236, #4237, #4239 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4265 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4216 `K <- (Al<=0.7, Ca<=1, ID<=3) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4275 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4285 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #4333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4286, #4334, #4572 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4435 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4413, #4500, #4513, #4520, #4653 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4291 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4412, #4521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4292, #4298, #4414, #4519, #4598 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4293 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4504, #4697 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4430, #4506, #4507, #4578, #4616, #4652, #4659, #4682, #4698, #4712 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4297 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4658, #4711 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4495 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4299, #4404, #4433, #4439, #4474, #4561, #4564, #4569 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4300, #4395, #4434, #4630, #4673 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4562 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4301, #4660, #4663 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4470 `K <- (Al<=0.9, Ca<=1, ID<=9, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #4302, #4577 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4545 `K <- (Al<=0.3, Ca<=1, ID<=9, Si<=0.4) [RHS<=0.7]` | #4303, #4622 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4304, #4336, #4429, #4469, #4514, #4655, #4657 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4374, #4376, #4602 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4637 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4306, #4328, #4589, #4633 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4308, #4432, #4455, #4479, #4494, #4563, #4568, #4581, #4603, #4699 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #4360 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #4310, #4311, #4312, #4313, #4315, #4322, #4323, #4335, #4348, #4353, #4373, #4375, #4392, #4396, #4402, #4422, #4423, #4447, #4467, #4468, #4486, #4490, #4492, #4498, #4530, #4542, #4547, #4551, #4552, #4555, #4580, #4583, #4584, #4585, #4588, #4609, #4614, #4620, #4628, #4683, #4696, #4700, #4701, #4705, #4708, #4709, #4710, #4720, #4723, #4730, #4731, #4732 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4314, #4473, #4586, #4612 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4316 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4317 `K <- (Al<=0.9, Ba<=0, ID<=8, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4381 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #4318 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4320 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4676 `K <- (Al<=0.6, Ba<=2, Ca<=1, Si<=0.1) [RHS<=0.7]` | #4321, #4631 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4337 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.7]` | #4326, #4502 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4339 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #4340, #4625, #4685, #4686, #4690 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4626, #4691 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4342 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #4401, #4461, #4481, #4527, #4668, #4718, #4734 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4343 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #4362, #4400, #4403, #4428, #4531, #4554, #4599, #4644 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4692 `K <- (Ba<=2, Ca<=1, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4344, #4349, #4646 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4351, #4573 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4499 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4346, #4570 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4365, #4574, #4576, #4664 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4350, #4647, #4693 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4716 `K <- (Al<=0.9, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4352, #4390, #4565 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4354 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4385, #4488 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4355 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.5) [RHS<=0.7]` | #4487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4449, #4450, #4706 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4398, #4399, #4436, #4471, #4611, #4635, #4672, #4677 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4678 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4546 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #4359, #4361, #4535, #4536, #4556, #4618 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4446, #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4366 `K <- (Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.4, Type<=2) [RHS<=0.7]` | #4575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4643 `K <- (Al<=0.9, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4378, #4601, #4641 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4368 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4369 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.7]` | #4604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4370, #4421, #4526, #4528, #4559, #4606, #4656, #4714 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4371, #4665, #4666 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4617 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #4372, #4627, #4687 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4383 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #4384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4550, #4707 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4729 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #4387, #4491, #4505 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4389, #4444, #4493, #4517 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4391 `K <- (Al<=0.9, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #4443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4397 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4571 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4406, #4437, #4460, #4594 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451, #4537 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4727 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #4411 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4415, #4615 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4459 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4478 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4424 `K <- (Ca<=1, ID<=6, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4508, #4650 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4445 `K <- (Ca<=1, ID<=9, Si<=0.1) [RHS<=0.7]` | #4427, #4501, #4516, #4553, #4654 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4540 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=0.9) [RHS<=0.7]` | #4431, #4623 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4674 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #4438, #4496, #4566, #4600, #4638 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4453 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #4454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4463 `K <- (Al<=0.9, Ba<=0, ID<=1) [RHS<=0.7]` | #4624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4475 `K <- (Al<=0.8, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4465 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4640 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4466, #4480, #4662 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4477 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4661 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4558 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4497, #4592, #4595, #4639, #4670, #4675 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4509 `K <- (Ba<=0, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4590 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4651 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4510, #4511, #4512 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4518 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #4613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4529, #4567 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4726 `K <- (Ba<=0, ID<=9, Na<=0.9, Si<=0.2) [RHS<=0.7]` | #4532 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4539 `K <- (Ba<=0, ID<=2, Si<=0.9, Type<=0) [RHS<=0.7]` | #4533, #4724 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4538 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #4534 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4541 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=0.9) [RHS<=0.7]` | #4621 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4544 `K <- (Al<=0.4, Ca<=1, ID<=9, Si<=0.2) [RHS<=0.7]` | #4597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4704 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4548, #4702 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4591 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #4593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4608 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #4632, #4634, #4642, #4649, #4667, #4680, #4681, #4694, #4695, #4703, #4722 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4728 `K <- (Al<=0, Si<=0) [RHS<=0.7]` | #4735 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5235 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #4736, #4795, #4797, #4798, #4802, #4805, #4813, #4814, #4848, #4849, #4867, #4872, #4873, #4874, #4896, #4923, #4937, #4938, #4986, #4992, #5017, #5047, #5112, #5161, #5162, #5166, #5167, #5240, #5242, #5248, #5252, #5280, #5288, #5299, #5308, #5373, #5374, #5382, #5383, #5389, #5392, #5394, #5406, #5409, #5493, #5494, #5496, #5498 | condizione ridondante × 48 |
| RHS=K, soglia 0.6 | #4738 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #5123 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4739 `K <- (Al<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #4843, #5202, #5333 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4941 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #4740, #4929 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #4942, #5490 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4951 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4742, #4772, #4820, #4824, #5393 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5159 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5190, #5191, #5349 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5495 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #4744, #4775, #4869, #5285, #5369 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5086 `K <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #4745, #4748, #5048, #5051, #5217, #5229, #5238 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5103 `K <- (Ba<=0, ID<=9, Mg<=0.4, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #4746, #5091 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4747 `K <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4749 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #4750, #4752, #5053, #5054, #5089, #5225, #5228, #5428, #5429 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4751, #4965, #5052, #5087, #5219, #5226, #5291, #5293, #5335, #5341, #5386, #5426 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5384 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #4753, #5090 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #4754, #4756, #4974, #5118 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5132 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4755, #4758, #4759, #4968, #5127, #5214, #5489 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5297 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9, Na<=0.3) [RHS<=0.6]` | #4757, #5234 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4760 `K <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4841, #4969, #5296 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4761 `K <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4842, #4930, #4975 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5129 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4762, #5215 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4763, #4781, #4818, #4868, #4943, #4945, #5000, #5016, #5106, #5110, #5114, #5117, #5165, #5208, #5276, #5302, #5390, #5488 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #4778 `K <- (Ba<=0, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #4764 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4765 `K <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4766 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5055, #5100 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4767 `K <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4770 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.9) [RHS<=0.6]` | #4791, #4816, #4817, #4948, #5003, #5200, #5247, #5315, #5316, #5391, #5461 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5239 `K <- (Ca<=1, Mg<=0.9, Na<=0) [RHS<=0.6]` | #4773, #4829, #5145, #5329 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #5148, #5397 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4777 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #4776, #4985, #5339, #5340, #5356, #5385, #5417 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4988 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4779, #4993, #5211, #5337 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4780, #4846, #4884, #4891, #4894, #4899, #4900, #4902, #4904, #4910, #4915, #4949, #4960, #4962, #5024, #5033, #5065, #5070, #5072, #5076, #5079, #5143, #5151, #5155, #5156, #5158, #5160, #5163, #5196, #5244, #5245, #5256, #5257, #5258, #5277, #5310, #5311, #5312, #5313, #5314, #5319, #5320, #5321, #5323, #5324, #5368, #5378, #5381, #5402, #5413, #5421, #5424, #5449, #5450, #5468, #5474 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=K, soglia 0.6 | #4860 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #4783, #4786, #4808, #4821, #4826, #4834, #4844, #4845, #4852, #4875, #4876, #4877, #4878, #4881, #4907, #4926, #4940, #4944, #4946, #4990, #4996, #5002, #5013, #5073, #5075, #5109, #5113, #5115, #5133, #5135, #5199, #5210, #5246, #5274, #5275, #5298, #5325, #5350, #5456, #5469, #5475, #5480, #5483, #5485 | condizione ridondante × 44 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #5170, #5207 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4785 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #4952, #4961, #5025, #5077, #5453 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #5473 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4953, #5008, #5009, #5262, #5331, #5458 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4790 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5455 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #5250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5396 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4794, #5022, #5173, #5237, #5251, #5272 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4825, #5499 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4799 `K <- (Ca<=1, ID<=4, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4800, #4925, #5097, #5282, #5283, #5478 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4924 `K <- (Ba<=0, Ca<=2, ID<=3, Na<=0.8) [RHS<=0.6]` | #4801, #4989, #5416 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4803 `K <- (Ca<=1, ID<=6, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #4927, #4994, #5231, #5233, #5286 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5134 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4804, #5125, #5492 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4806 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4995, #5222 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4919 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.9) [RHS<=0.6]` | #4807, #4917, #5168, #5403 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4847 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #4809, #4810 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5268 `K <- (Al<=0.9, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4865, #4886, #5360 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4815 `K <- (Ba<=1, ID<=2, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4823, #4950, #5005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5451 `K <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=0.6]` | #4827, #5332, #5351 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4828 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4832 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #4831, #4833 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #5482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4936, #5116, #5126 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4928 `K <- (Ba<=0, Ca<=4, ID<=1, Na<=0.8) [RHS<=0.6]` | #4840, #5284 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4854, #4887, #5144, #5174, #5203, #5204, #5206, #5358, #5443 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4853 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #5146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4855 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5149, #5178 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5359 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #4954, #5062, #5326 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5367 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4859 `K <- (Ca<=2, Mg<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #5188, #5470 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5431 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #4861, #5171, #5273 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5018 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #4862, #4897, #5271, #5307 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4863 `K <- (Al<=0.9, Ca<=1, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #4864, #5267 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4933 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #4866, #5432 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4870 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #5375 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4871 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #4913, #5408 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #4898, #5015, #5243, #5249, #5407, #5414 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5189 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5019 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #4885, #5304, #5305, #5306, #5342 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4890, #4903, #4981, #5366 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4892 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #5044, #5347 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5061 `K <- (Al<=0.8, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #4893, #5039, #5040, #5365 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #4895, #5060, #5068, #5141, #5362, #5363 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5029 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5071 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4908 `K <- (Al<=0.5, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #5107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4909 `K <- (Al<=0.1, ID<=4, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4970 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4912 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #5093, #5094, #5095, #5096 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4914 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #4921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4920 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.6]` | #4918, #5415 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5430 `K <- (Al<=0.9, Ca<=1, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #4922, #5220, #5221, #5370 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5085 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #4931, #4932 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4935 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4956 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #5357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5088, #5212, #5227, #5294, #5336, #5427 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5223 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4967, #5001, #5092, #5213, #5224, #5295 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4971, #5119 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5477 `K <- (Ba<=0, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4972, #5120 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4973 `K <- (Al<=0.8, Ca<=3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4978 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5459 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4983, #5444 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5099 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5476 `K <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4997, #4998, #5098, #5216, #5487 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5014 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #4999, #5101, #5105, #5338 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5007 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5006, #5184 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5010, #5037, #5185, #5348 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5084, #5236 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5030 `K <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=4) [RHS<=0.6]` | #5353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5465 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5031, #5192, #5446 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5066, #5343, #5361, #5364 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5038 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.5, Si<=0.1, Type<=5) [RHS<=0.6]` | #5344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5269 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Si<=0.1, Type<=3) [RHS<=0.6]` | #5041 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5042, #5043, #5182, #5345, #5346, #5442 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5067 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #5045, #5186 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5064 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #5046, #5183, #5187 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #5164, #5259, #5279, #5376, #5379, #5400, #5418, #5422 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5303 `K <- (Al<=0.5, Ca<=0, ID<=3) [RHS<=0.6]` | #5078, #5266, #5287, #5290, #5355 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #5197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5082 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #5205 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5388 `K <- (Ca<=1, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #5102, #5218 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5108 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=0.9) [RHS<=0.6]` | #5230, #5292 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #5111 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5398 `K <- (Ba<=0, Ca<=0, Si<=0) [RHS<=0.6]` | #5122, #5138, #5201, #5260, #5289, #5318 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5209 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #5128, #5130, #5198, #5399, #5447 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5131 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #5486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5140 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5401 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #5147, #5169, #5194, #5232, #5317, #5377, #5380, #5405, #5420, #5423, #5425, #5467, #5471 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5177 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5179 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5181, #5439, #5440, #5441 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5253 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5261 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #5263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5264 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5404, #5410 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5411 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #5371, #5372 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5464 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5500 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #5501, #5557, #5706, #5732 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5504 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #5502, #5559, #5608, #5724 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5520 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #5505, #5506, #5507, #5508, #5512, #5518, #5519, #5521, #5524, #5531, #5538, #5541, #5549, #5556, #5560, #5565, #5573, #5574, #5576, #5584, #5593, #5601, #5605, #5612, #5620, #5625, #5636, #5644, #5649, #5651, #5662, #5675, #5683, #5688, #5701, #5708, #5709, #5712, #5713, #5714, #5717, #5735, #5736, #5739, #5743, #5744, #5745, #5746 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #5742 `K <- (Al<=0.1, ID<=8, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #5509, #5592, #5603, #5624, #5689 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5741 `K <- (Al<=0.1, ID<=4, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #5510 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5640 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5511, #5544, #5621, #5682, #5692, #5723, #5738 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5711 `K <- (Ba<=0, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #5513, #5536, #5543, #5629, #5642, #5680, #5685 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5630, #5704, #5705, #5707, #5715, #5716, #5733, #5737 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5582 `K <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0.5]` | #5516, #5591, #5599, #5604, #5611, #5614, #5623, #5635, #5643, #5653, #5666, #5686, #5725, #5726, #5727, #5728, #5729, #5730, #5731, #5751, #5752, #5753 | condizione ridondante × 22 |
| RHS=K, soglia 0.5 | #5551 `K <- (Ca<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #5517, #5526, #5527, #5530, #5532, #5539, #5542, #5553, #5554, #5564, #5569, #5570, #5572, #5586, #5587, #5588, #5598, #5607, #5609, #5610, #5617, #5618, #5619, #5627, #5637, #5638, #5641, #5645, #5654, #5655, #5658, #5659, #5663, #5664, #5665, #5671, #5672, #5673, #5681, #5690, #5691, #5694, #5748, #5749 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #5522 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #5528, #5534, #5540, #5548, #5555, #5571, #5579, #5580, #5583, #5585, #5594, #5615, #5616, #5646, #5650, #5656, #5667, #5668, #5676, #5678, #5684, #5695, #5703, #5722 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5523 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #5568, #5581, #5652, #5669, #5677, #5698, #5699, #5702, #5719, #5720 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5525 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #5547, #5590, #5597, #5600, #5633 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5535, #5596, #5679 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5550 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #5533, #5563, #5575, #5577, #5595, #5602, #5606, #5613, #5622, #5632, #5639, #5648, #5657, #5674, #5687 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5537 `K <- (Al<=0.1, Ba<=0, ID<=8, Mg<=0.9, Na<=0.2) [RHS<=0.5]` | #5628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5552 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #5545, #5566, #5578, #5661 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5747 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #5546 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5558 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #5561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5660 `K <- (Al<=0.1, Ba<=0, ID<=1) [RHS<=0.5]` | #5562 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5589 `K <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0) [RHS<=0.5]` | #5670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5740 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5626, #5693 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5750 `K <- (Ca<=0, ID<=4, Na<=0.3) [RHS<=0.5]` | #5700, #5718 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5755 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #5756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5757 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #5758, #5760, #5761, #5766, #5769, #5770, #5775, #5776, #5777, #5778, #5779, #5781, #5783, #5784, #5785, #5786, #5791, #5792, #5793, #5794, #5796, #5800, #5805, #5806, #5818, #5819, #5822, #5832, #5833, #5839, #5840, #5843, #5844, #5845, #5859, #5865, #5866, #5867, #5870, #5871, #5879, #5880, #5883, #5892, #5895, #5896, #5898, #5899, #5902, #5904, #5905, #5906, #5907, #5908, #5916, #5919, #5920, #5922, #5923 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #5925 `K <- (Ca<=2, ID<=2, Na<=0) [RHS<=0.4]` | #5759, #5763, #5764, #5767, #5789, #5804, #5809, #5811, #5814, #5816, #5821, #5827, #5830, #5831, #5835, #5837, #5841, #5850, #5852, #5854, #5857, #5869, #5872, #5873, #5874, #5875, #5876, #5877, #5878, #5881, #5882, #5884, #5885, #5886, #5887, #5888, #5889, #5891, #5909, #5910, #5911, #5912, #5913, #5915, #5917, #5918 | condizione ridondante × 46 |
| RHS=K, soglia 0.4 | #5815 `K <- (Al<=0, Ca<=0, Si<=0) [RHS<=0.4]` | #5762, #5788, #5807, #5810, #5812, #5817, #5825, #5829, #5834, #5836, #5838, #5848, #5851, #5853, #5856, #5858, #5860, #5861, #5862, #5863, #5864 | condizione ridondante × 21 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5765 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5773 `K <- (Ca<=0, ID<=9, Mg<=0, Na<=0.4) [RHS<=0.4]` | #5768, #5787, #5797, #5801, #5813, #5820, #5826, #5828, #5868, #5890, #5926, #5927 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #5924 `K <- (Ca<=0, ID<=3, Na<=0.2) [RHS<=0.4]` | #5771, #5772, #5774, #5780, #5782, #5790, #5795, #5798, #5799, #5802, #5803, #5823, #5824, #5849, #5855, #5903, #5928 | condizione ridondante × 17 |
| RHS=K, soglia 0.4 | #5808 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #5893, #5897, #5900 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #5894 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.4]` | #5846, #5847 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5901 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5914 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #6034 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #5929, #5964 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #5942 `K <- (Al<=0, Na<=0, Si<=0.2) [RHS<=0.3]` | #5931, #5932, #5934, #5935, #5940, #5941, #5948, #5950, #5951, #5957, #5959, #5965, #5967, #5969, #5971, #5974, #5975, #5976, #5978, #5979, #5980, #5981, #5982, #5984, #5987, #5991, #5993, #5996, #6000, #6003, #6005, #6007, #6013, #6016, #6018, #6020, #6022, #6024, #6027, #6028, #6029, #6032, #6038, #6040, #6041, #6049, #6051, #6056, #6057, #6060 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.3 | #5995 `K <- (Al<=0, Ca<=0, Na<=0.4, Si<=0) [RHS<=0.3]` | #5933, #5943, #5949, #5955, #5956, #5963, #5966, #5968, #5972, #5977, #5986, #5990, #5992, #5999, #6002, #6004, #6006, #6012, #6017, #6019, #6021, #6025, #6030, #6039, #6042, #6050, #6052, #6059 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.3 | #5946 `K <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.1) [RHS<=0.3]` | #5936, #5960, #5998, #6045 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5944 `K <- (Ca<=0, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.3]` | #5937, #5945, #5983, #6009, #6010, #6011, #6036, #6046 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #5970 `K <- (Ca<=0, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5938, #5939, #5952, #5958, #5961, #5973, #5985, #5988, #5994, #5997, #6001, #6008, #6014, #6023, #6026, #6031, #6033, #6044 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.3 | #6058 `K <- (Ca<=0, ID<=1, Na<=0.1) [RHS<=0.3]` | #5947, #5953, #5954, #5962 | condizione ridondante × 4 |
| RHS=K, soglia 0.3 | #5989 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #6047, #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #6043 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #6035, #6037, #6055 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6062 `K <- (Al<=0.1, ID<=4, Na<=0) [RHS<=0.2]` | #6063, #6064, #6065, #6066, #6067, #6068, #6070, #6072, #6074, #6075, #6077, #6079, #6080, #6081, #6082, #6083, #6084, #6085, #6086, #6087, #6088, #6091, #6094, #6097, #6099, #6101, #6102, #6103, #6104, #6105, #6106, #6107, #6108, #6109, #6111, #6113, #6114, #6116, #6117, #6118, #6120, #6122, #6124, #6126, #6130, #6131, #6134, #6137, #6139, #6141, #6143, #6145, #6146, #6151, #6152, #6153, #6154, #6155, #6156, #6157, #6158, #6161, #6163, #6165, #6168, #6170, #6172, #6174, #6176, #6178, #6180, #6182, #6184, #6186, #6188, #6190, #6192, #6194, #6196, #6198, #6200, #6203, #6205, #6207, #6210, #6212, #6214, #6216, #6218, #6220, #6222, #6224, #6225, #6226, #6227, #6228, #6229, #6231, #6232, #6233, #6234, #6235, #6237, #6239, #6240, #6241, #6243, #6244, #6246, #6247, #6250, #6254, #6255, #6257, #6258, #6259, #6260, #6261, #6263, #6264, #6265, #6266, #6267, #6269, #6270, #6271, #6272, #6273, #6274, #6275, #6277, #6279, #6281, #6284, #6287 | condizione ridondante × 127; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.2 | #6092 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6069, #6071, #6076, #6078, #6121, #6132, #6135, #6159, #6236 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6093 `K <- (Ca<=1, ID<=5, Mg<=0.3, Na<=0) [RHS<=0.2]` | #6073, #6119, #6123, #6128, #6133, #6136, #6138, #6140, #6142, #6144, #6149, #6160, #6162, #6164, #6166, #6169, #6171, #6173, #6175, #6177, #6179, #6181, #6183, #6185, #6187, #6189, #6191, #6193, #6195, #6197, #6199, #6201, #6204, #6206, #6209, #6211, #6213, #6215, #6217, #6219, #6221, #6223, #6238, #6245, #6249, #6253, #6256, #6262, #6268, #6276, #6278, #6280, #6282, #6285, #6288 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=K, soglia 0.2 | #6089 `K <- (Ca<=0, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6090, #6095, #6096, #6098, #6100, #6110, #6112, #6115, #6125, #6127, #6129, #6147, #6148, #6150, #6167, #6202, #6208, #6242, #6252 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6286 `K <- (Ca<=0, ID<=8, Na<=0) [RHS<=0.2]` | #6230, #6248, #6251, #6283 | condizione ridondante × 4 |
| RHS=K, soglia 0.1 | #6289 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #6291, #6292, #6293, #6294, #6295, #6296, #6297, #6298, #6299, #6300, #6301, #6302, #6303, #6304, #6305, #6306, #6308, #6311, #6312, #6313, #6314, #6315, #6316, #6317, #6318, #6319, #6320, #6321, #6322, #6323, #6324, #6325, #6326, #6327, #6328, #6329, #6330, #6331, #6332, #6333, #6334, #6335, #6336, #6337, #6338, #6339, #6340, #6341, #6343, #6344, #6345, #6346, #6347, #6348, #6349, #6350, #6351, #6352, #6353, #6354, #6355, #6356, #6357, #6358, #6359, #6360, #6361, #6362, #6363, #6364, #6365, #6366, #6367, #6368, #6369, #6370, #6371, #6372, #6373, #6374, #6375, #6376, #6377, #6378, #6379, #6380, #6381, #6382, #6383, #6384, #6385, #6386, #6387, #6388, #6389, #6390, #6391, #6392, #6393, #6394, #6395, #6396, #6397, #6399, #6401 | condizione ridondante × 101; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.1 | #6310 `K <- (Ca<=1, ID<=4, Mg<=0, Na<=0) [RHS<=0.1]` | #6307, #6400, #6402, #6403, #6404 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #6309 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #6342, #6398 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #6405 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #6407, #6408, #6409, #6410, #6411, #6412, #6413, #6414, #6416, #6417, #6418, #6419, #6420, #6422, #6424, #6425, #6426, #6427, #6429, #6431, #6432, #6433, #6434, #6436, #6437, #6438, #6441, #6444, #6445, #6446, #6447, #6448, #6449, #6450, #6451, #6452, #6454 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #6406 `K <- (Al<=0.8, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #6435, #6439 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #6428 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #6415, #6421, #6423, #6430, #6440, #6442, #6443, #6453, #6456, #6457, #6458 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6468, #6469 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #6461 `Ca <- (Ba<=0, Si<=0.9) [RHS<=9]` | #6464, #6466 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #6472 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6479 `Ca <- (Al<=0.9, Na<=0.9) [RHS<=8]` | #6474, #6477 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #6480 `Ca <- (K<=0.9, Si<=0.9) [RHS<=8]` | #6476, #6478 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #6482 `Ca <- (Al<=0.6, Mg<=0.9) [RHS<=8]` | #6483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6485, #6486, #6487 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #6530 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9) [RHS<=7]` | #6488, #6490, #6515, #6516, #6540 | sbilanciata × 5 |
| RHS=Ca, soglia 7 | #6489 `Ca <- (ID<=9, Si<=0.9) [RHS<=7]` | #6519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6542 `Ca <- (Al<=0.2, Mg<=0.9) [RHS<=7]` | #6491 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6492 `Ca <- (Mg<=0.9, Na<=0.6) [RHS<=7]` | #6528, #6541 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6522 `Ca <- (K<=0.9, Na<=0) [RHS<=7]` | #6494, #6533 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6518 `Ca <- (K<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6496, #6497, #6498, #6517 | sbilanciata × 4 |
| RHS=Ca, soglia 7 | #6500 `Ca <- (ID<=5) [RHS<=7]` | #6506 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6524 `Ca <- (K<=0.2, Na<=0.7) [RHS<=7]` | #6503, #6504 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6529, #6531, #6538 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #6512 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6527 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #6510 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571, #6603 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601, #6631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6563, #6575 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6548 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #6564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6565, #6572, #6593, #6609, #6623 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6550, #6604 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6552 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #6551, #6556 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6559 `Ca <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=6]` | #6630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6613 `Ca <- (K<=0.9, Na<=0.9, Si<=0.8) [RHS<=6]` | #6560, #6600, #6608, #6614, #6617, #6632 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6581 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #6561, #6569, #6605 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #6574 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #6566, #6621 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6567, #6634 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6598 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6607 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=6]` | #6585, #6615, #6633 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6628 `Ca <- (Al<=0.4, K<=0.4, Si<=0.9, Type<=4) [RHS<=6]` | #6594, #6599, #6610, #6611, #6624 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #6596 `Ca <- (Al<=0.9, Ba<=0, Na<=0.9, Si<=0.8) [RHS<=6]` | #6595, #6618 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6612 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.9) [RHS<=6]` | #6627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6636 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #6695, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6637 `Ca <- (Al<=0.9, ID<=4, Na<=0.4) [RHS<=5]` | #6737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6638, #6739, #6806, #6807 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #6796 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #6639, #6740 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640, #6808 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6738 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #6641, #6823 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6644, #6650, #6673, #6717, #6720, #6753, #6763, #6789, #6830 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6712 `Ca <- (K<=0.4, Na<=0) [RHS<=5]` | #6647, #6686, #6694, #6769, #6818 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6659 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #6648, #6661, #6662, #6672, #6701, #6722 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6649, #6734, #6770 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667, #6744, #6745 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6826, #6827, #6828 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6658 `Ca <- (Al<=0.2, K<=0.9, Si<=0) [RHS<=5]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6664, #6671, #6750, #6760, #6783, #6785, #6801, #6802 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6778, #6781, #6792 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6777 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6666, #6674, #6754 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6723 `Ca <- (Al<=0.9, ID<=9, Si<=0.2) [RHS<=5]` | #6668, #6821 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6669 `Ca <- (ID<=9, K<=0.4, Si<=0.3) [RHS<=5]` | #6724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6670 `Ca <- (ID<=9, K<=0.3, Si<=0.9) [RHS<=5]` | #6715, #6747 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6676, #6752, #6762 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6677, #6681, #6683, #6756, #6766 | sbilanciata × 5 |
| RHS=Ca, soglia 5 | #6751 `Ca <- (Al<=0.4, Ba<=0, Na<=0.5, Si<=0.9) [RHS<=5]` | #6678, #6761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6755, #6765 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6790 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #6682, #6757, #6767 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6786 `Ca <- (K<=0.9, Na<=0.6, Si<=0.2) [RHS<=5]` | #6684, #6718, #6758, #6764, #6768, #6831 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6685, #6706, #6759, #6784, #6825 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688, #6693 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6692 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6703 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6714 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #6719, #6779, #6787, #6832 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6721, #6833 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6725 `Ca <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=5]` | #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6742 `Ca <- (K<=0.2, Mg<=0.9, Type<=3) [RHS<=5]` | #6794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6774, #6795 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6811, #6814 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6813 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #6816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6845 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0) [RHS<=4]` | #6835, #6856, #6872, #6936, #6966 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6837, #6902, #6960, #6971, #7014 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #6838 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #6904, #6957, #6967, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6968 `Ca <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=4]` | #6840, #6905, #7017 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6842 `Ca <- (Al<=0, Na<=0.9, Si<=0.4) [RHS<=4]` | #6876 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | #6846, #6848, #6857, #6859, #6860, #6885, #6886, #6899, #6919, #6933, #6939, #6961, #6963, #6985, #6987, #7009 | condizione ridondante × 8; sbilanciata × 8 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6976 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6970 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #6852, #6861, #6878, #6903, #6906, #6941, #6965 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6858 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | #6962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6949 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.4, Type<=1) [RHS<=4]` | #6862, #6907 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6943 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #6865 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7013 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #6866 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867, #6877 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911, #6914, #6946 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913, #6975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6972 `Ca <- (K<=0, Na<=0.4, Si<=0.9) [RHS<=4]` | #6871 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6879 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6880 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #6884, #6994 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6883 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6981 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.9) [RHS<=4]` | #6889, #6930 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6890 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=4]` | #6897, #7005, #7008 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6895, #6898, #7003 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6980 `Ca <- (Ba<=1, K<=0.2, Mg<=0.9, Na<=0.6) [RHS<=4]` | #6896, #6953 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6901 `Ca <- (Al<=0.9, ID<=9, Si<=0) [RHS<=4]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923, #7012 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6964 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #6922 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6942 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #7010 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6979, #6990 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6977 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000, #7001 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7021 `Ca <- (Al<=0, ID<=9, Na<=0.9) [RHS<=3]` | #7192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7027 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #7022, #7024, #7075, #7316 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7025, #7026, #7029, #7069, #7071, #7072, #7231, #7315, #7322, #7388, #7439, #7441, #7468 | sbilanciata × 7; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7161 `Ca <- (K<=0.9, Mg<=0.9, Na<=0) [RHS<=3]` | #7028, #7331, #7335, #7378, #7422 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7031 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7034 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #7190, #7459 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7077, #7081, #7127, #7169, #7360, #7365, #7476 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7103, #7213, #7347 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7041, #7070, #7160, #7274, #7324, #7336, #7376, #7380, #7417, #7423, #7424, #7425, #7471 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7271, #7275 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7045, #7298 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7046 `Ca <- (Ba<=1, K<=0.4, Mg<=0.9, Si<=0.7, Type<=2) [RHS<=3]` | #7166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047, #7170, #7187, #7280, #7281, #7283, #7473 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7252 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7078, #7163, #7176, #7368, #7412 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7049, #7126, #7172, #7226, #7229, #7256, #7302, #7318, #7321, #7413, #7415, #7433, #7435, #7477 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7261, #7396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7052 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #7051, #7118 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7128, #7382 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7054 `Ca <- (ID<=1, K<=0.4, Si<=0.9) [RHS<=3]` | #7461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7055 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #7193, #7295 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7156, #7267, #7294, #7385, #7401, #7404, #7406 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7154, #7265, #7395 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7059 `Ca <- (ID<=3, K<=0.9, Si<=0.3) [RHS<=3]` | #7125, #7129, #7292, #7383, #7429 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7122, #7158, #7269, #7287, #7428 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7140 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #7061, #7445 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7375 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7196 `Ca <- (Al<=0.4, Mg<=0.9, Si<=0) [RHS<=3]` | #7063, #7197, #7199, #7354, #7357, #7358, #7381, #7419, #7426 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7142, #7235, #7273 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7066 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=3]` | #7311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7472 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.9, Si<=0.7, Type<=3) [RHS<=3]` | #7067, #7164, #7165 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7253 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=3]` | #7068, #7171, #7173, #7174, #7175, #7177, #7254, #7278 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7443 `Ca <- (Al<=0.9, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7073, #7387 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7470 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #7074 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7367 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7076, #7079, #7082 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7080, #7183, #7300 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7083 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=3]` | #7371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7087 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #7343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7089 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7150 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #7091 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7291 `Ca <- (ID<=9, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #7092, #7290, #7452 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7420 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=0.9) [RHS<=3]` | #7093, #7168, #7325, #7329, #7330, #7359, #7479 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7094, #7095, #7167, #7194, #7264, #7297, #7408, #7409 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7483 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #7096, #7337, #7390 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7135, #7137, #7212 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7099 `Ca <- (K<=0.9, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #7341, #7377, #7391 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7100, #7184, #7392 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7216, #7217 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7104 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #7379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7209, #7327 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7107, #7208, #7211, #7218 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7110 `Ca <- (K<=0.1, Na<=0.5, Si<=0, Type<=3) [RHS<=3]` | #7427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223, #7338, #7350 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7259 `Ca <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7116 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7121 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #7260 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7293 `Ca <- (ID<=9, K<=0.9, Na<=0.5, Si<=0.3) [RHS<=3]` | #7124, #7430 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7144 `Ca <- (Al<=0.3, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7147 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7346 `Ca <- (Al<=0, Na<=0.9, Si<=0.4, Type<=2) [RHS<=3]` | #7149 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7151 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7402 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.7) [RHS<=3]` | #7155, #7266 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7403 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Si<=0.5) [RHS<=3]` | #7157, #7268, #7400 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7270 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #7159, #7407 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7178 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.9, Type<=5) [RHS<=3]` | #7279, #7285 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7179, #7245, #7282 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7233 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=3]` | #7180, #7186, #7320, #7416, #7438, #7440, #7442, #7464 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7364 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=3]` | #7182, #7185, #7303, #7384 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7363 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7361, #7370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7203, #7204 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7206 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7351 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7207 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7362 `Ca <- (Al<=0.4, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7210 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7214, #7478 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7436 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7227, #7241, #7242, #7243, #7247, #7296, #7299, #7305, #7309, #7310, #7414, #7434, #7474, #7475 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7234 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7237 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7249 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=3]` | #7246, #7248, #7250, #7251, #7304, #7306, #7307, #7317, #7319, #7323 | sbilanciata × 10 |
| RHS=Ca, soglia 3 | #7288 `Ca <- (ID<=9, K<=0.2, Na<=0.8, Si<=0.9) [RHS<=3]` | #7289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7432 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7312, #7313, #7314 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7333 `Ca <- (Al<=0.8, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7389 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7398 `Ca <- (Al<=0.1, ID<=9, K<=0.3, Si<=0.7) [RHS<=3]` | #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7448 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7458 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #7454 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7480 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7696, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7490 `Ca <- (Al<=0, ID<=4, Na<=0.9) [RHS<=2]` | #7515, #7598, #7642, #8030, #8033, #8034, #8035, #8098, #8238, #8244, #8293, #8294 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7491 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #7493, #7537, #7549, #7653, #8000 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7492 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #7887 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7496 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #7495, #7906 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7499, #7785, #8056, #8124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7914 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7500, #7851, #8193 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7501 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0) [RHS<=2]` | #7505, #7579, #7678, #7903, #7971, #8059 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7502, #7557, #7564, #8073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7503, #7783, #7825, #7830, #7857, #7860, #7861, #7946, #8195, #8273 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7504, #7576, #7789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7865 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7506, #7707, #7725, #7733, #7784, #7899, #8058, #8135, #8201 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7508, #7523, #7659, #7661, #7838, #8257, #8306 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7509, #7645, #7651, #7832, #7839, #7989, #7997, #8089, #8092, #8093, #8095, #8147 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7668 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7753, #8060, #8176, #8241 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8036 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=0.9) [RHS<=2]` | #7513 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8061 `Ca <- (ID<=9, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #7514, #7516, #8171, #8248 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7517 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0) [RHS<=2]` | #7521, #7522, #7552 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7519 `Ca <- (Ba<=1, ID<=9, Mg<=0, Si<=0.3) [RHS<=2]` | #7554, #7555, #8186 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8229 `Ca <- (Al<=0.5, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #7524, #7660, #8321 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7525, #7662, #8231, #8250, #8307 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7526 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #7905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7792 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #7527, #7528, #7795, #7821, #8144, #8292 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7818 `Ca <- (Fe<=0, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529, #7743 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7565 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #7530, #7697, #7745, #7747, #7757, #7758, #7803, #7819, #7834, #7847, #7875, #7883, #7885, #7907, #7935, #7936, #8048, #8049, #8097, #8102, #8178, #8179, #8299, #8303 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7531, #7532 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8014 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #7533, #7634, #7658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8175 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #7534, #7593, #7873 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8177 `Ca <- (ID<=9, K<=0.9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7535, #7592, #7846, #7872, #8298 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7538 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7539, #7746, #7748, #7985 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #8001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8213 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #7541, #8002 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7543 `Ca <- (Al<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7545 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #8020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7547, #7622, #7916 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7550 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #7548 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7558, #7671, #7974 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7811 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.9, Si<=0) [RHS<=2]` | #7559, #7812, #7978, #8236, #8272 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7814 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7560, #7563, #7703, #7982, #8076, #8216, #8285 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7979 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0) [RHS<=2]` | #7561, #7709, #7712, #7713, #7714, #7715, #7920, #7925, #8077, #8079, #8080, #8081, #8085, #8259 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #7570, #7603, #7976, #8078, #8314 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8114 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7566, #7700, #7716, #7773, #8190 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8188 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #7567, #7699 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #7568, #7701, #7705, #7749, #7750, #7751, #7760, #7761, #7762, #8119, #8133, #8149, #8162 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #7770 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #8215, #8258 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7583 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #7572, #7724 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7953 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8202 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #7575, #7791 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577, #7602, #7605, #7694, #8154, #8166 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7798 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #7578, #7584, #7732, #7896, #8138, #8286, #8289 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7580, #7767 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7737, #7958 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8200 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #7582, #8113 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7586, #7587, #7606, #7672, #7736, #7764, #7948 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7685 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7588, #7604, #7739, #7742, #7766 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7968 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7589, #7610, #7612, #7614, #7615, #7684, #7686, #7734, #7740, #7765, #7942, #7967, #7970, #8165, #8170 | sbilanciata × 9; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #8032 `Ca <- (Al<=0.4, ID<=9, K<=0, Na<=0.9) [RHS<=2]` | #7590, #7664, #7756, #8067, #8251 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7594, #8068 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #7596, #7597, #7754, #7820, #7908, #8039, #8069, #8070 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8180 `Ca <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7601 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #7755, #8071 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7609 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7608, #7679, #7680, #7681, #7682, #7690, #7763, #7959, #7960, #7961, #8167 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7611, #7675 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7613, #7687, #7692, #7693, #7695, #7741, #7768, #7769, #7966, #7969 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #7808 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7618, #7670, #7674, #8311 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7793 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #7619, #7794, #8019, #8045 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8065 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #7620, #7871, #8016 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8006 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #7623, #8046 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8287 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.8, Si<=0) [RHS<=2]` | #7624 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8009 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #7626, #8010, #8047 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7635 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #7633, #8043 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7919 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #7636, #7731, #7831, #7853, #7915, #8198, #8283, #8288, #8290 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8012 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #7637 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7641 `Ca <- (Al<=0.7, ID<=9, Mg<=0, Na<=0.9) [RHS<=2]` | #7640, #7837, #7988 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7643, #7927, #7986, #8088, #8116 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7654, #7840, #7987, #8148 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7646 `Ca <- (Al<=0.1, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #8233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #7993, #8096, #8146 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7650 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7996, #7998, #8094 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7652 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7999 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8172 `Ca <- (ID<=6, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7655 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7669 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #7656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7657, #8004 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8230 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #7663, #7841, #8224, #8255, #8305 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8240 `Ca <- (Al<=0.1, ID<=4, K<=0.9, Si<=0.5) [RHS<=2]` | #7666, #7886, #8066 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7676, #7738, #7829, #7850, #8026, #8210, #8268, #8269 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7689 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7677, #7688, #7735, #7759, #8027, #8074, #8083, #8084, #8158, #8308, #8313 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7683 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7706, #7719, #8150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7691, #7826, #8267 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8022 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #7698 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #7975, #8282 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #7720, #8151 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7723 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7722 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8291 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #8284 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8139 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729, #7895, #8274 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7833 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #7744, #7817 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8222 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7771, #7923, #7924, #8220, #8260, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #7940, #8161 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #7774, #8117, #8127, #8128, #8137 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7775 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #7776, #8052, #8053 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8264 `Ca <- (Al<=0.4, Ba<=1, K<=0.9, Mg<=0.3, Na<=0.9) [RHS<=2]` | #7777, #7779, #8153, #8208, #8209 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7778, #7790, #8125, #8204, #8205, #8207, #8263, #8265 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #8115 `Ca <- (K<=0.9, Mg<=0.9, Na<=0, Type<=0) [RHS<=2]` | #7780, #8199 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #7781, #8129, #8136 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #7782, #8130 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786, #8121 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7787 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #7963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #7788, #7965, #8278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7799 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #7823, #8015 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7805 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #7981, #8156 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7809, #8160 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7813 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #7921, #7939, #8320 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7856, #8123, #8206, #8266 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7828, #8050, #8054, #8120, #8270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8106 `Ca <- (Al<=0.5, ID<=1, Si<=0.9) [RHS<=2]` | #7836, #7891, #8235, #8254 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8141 `Ca <- (ID<=9, K<=0.1, Na<=0.1) [RHS<=2]` | #7844 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7878 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7845, #8297 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7852, #7864, #8055, #8057, #8118, #8122, #8126, #8131 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7880, #8174, #8239 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #8301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7888 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #8185, #8300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7890 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #8302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944, #7954 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7897 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #8011, #8280, #8281 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7929 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7926, #7990, #7991, #8090 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7930 `Ca <- (ID<=3, K<=0.6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7994 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7931 `Ca <- (ID<=9, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #7932, #7995 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7933 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8091 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7992, #8145 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7937 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=2]` | #7956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7943 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #7950, #7972 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7951 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #7945, #7973 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7955 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #8159 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7957 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #8086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7983 `Ca <- (Al<=0.9, Ba<=0, Mg<=0, Si<=0.2) [RHS<=2]` | #8261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7984 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8023 `Ca <- (K<=0, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #8316, #8317 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8024 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.9, Si<=0.7, Type<=3) [RHS<=2]` | #8025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8309 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8028, #8082 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029, #8075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #8037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8040 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8203, #8271 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8219 `Ca <- (Al<=0.8, Mg<=0.7, Si<=0, Type<=1) [RHS<=2]` | #8072, #8223, #8312 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8134 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8152 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8157 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.1, Type<=4) [RHS<=2]` | #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8232 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Si<=0.4) [RHS<=2]` | #8234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8322 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #8323, #8324, #8436, #8450, #8451, #8610, #8613, #8620, #8783, #9086, #9173, #9174, #9226, #9227, #9342 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9151 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8327 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0) [RHS<=1]` | #8461, #8493, #8588, #8591, #8943, #9048, #9235, #9425 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9129 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8329 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #8942 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8452 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8331 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #8453 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8351 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #8332, #8362, #8454 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #8619, #9295 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8607 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8334, #9065 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8336 `Ca <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8595, #8687, #9018 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8337 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8338, #8347, #8456, #8459, #8596, #9019 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8339 `Ca <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #8651, #8978, #8985, #9027 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8608 `Ca <- (Al<=0, ID<=9, Mg<=0.6, Na<=0.5) [RHS<=1]` | #8340, #9066, #9255, #9379 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8341 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #8376, #8460, #8703, #8706, #8992 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8614 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #8342, #8345, #8353, #8592, #8616, #9011, #9013, #9015, #9296 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8344 `Ca <- (Al<=0.6, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #8346, #8604 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8983 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #8348, #9028, #9043 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8350 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #8349, #8416, #9020, #9024 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8358 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #8352, #8360, #8361, #9041, #9042 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8354 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8356, #8458, #8598, #9025 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8355 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #8507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8363 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #8499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9384 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #8364, #8429, #8494, #8513, #9045 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8366 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #8546, #8798, #9434, #9445 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8367 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #8370, #8465, #8469, #9343, #9344 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9092 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #8368, #8373, #8466, #8467, #8679, #8684, #8937, #9229, #9270, #9318, #9319, #9366, #9367, #9376, #9459 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8372 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=0.9) [RHS<=1]` | #8470, #8707 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8374 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8375 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8415, #8623, #8667, #8685 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8380 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8381, #8385, #8698 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8382 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8680, #9007, #9029, #9373 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8692 `Ca <- (Al<=0.7, ID<=4, K<=0.9, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8383, #8414, #8664, #9001, #9039 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8384 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8693, #8700 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8704 `Ca <- (Al<=0.3, ID<=7, K<=0.9, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8386, #9008, #9026 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8387, #9261 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390, #8594, #9106 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9378 `Ca <- (Al<=0.3, ID<=9, K<=0, Si<=0.3) [RHS<=1]` | #8392, #8677, #8710, #9298, #9299 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8869 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8393, #8892, #8972, #8975, #9085, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8394 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8395, #8443, #8593, #8647, #8977 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8409, #8641, #8655, #9014 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8984 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8398, #8643 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8986 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8400, #8645, #8653 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9032 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8401, #8406, #8410, #8649, #8652, #8658, #8988, #8994, #9036 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9033 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.1, Si<=0.7) [RHS<=1]` | #8402, #9012 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9096 `Ca <- (ID<=2, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=1]` | #8403, #9175, #9178 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8404 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #8405, #8660 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9034 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8408, #9337, #9362, #9363 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8980 `Ca <- (ID<=3, K<=0.9, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=1]` | #8412, #9031, #9177, #9228, #9266 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8661 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8413, #8665 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8999 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #8417, #8671 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8418, #8420, #8670, #8672, #9254 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8422 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8419, #8662, #8666, #8673 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8996 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #8421, #8656 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8424, #8573 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8557 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=1]` | #8425 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9400 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #8426, #8428 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9242 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #8431, #8511, #9061, #9393 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9240 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #8433, #8522, #8523, #8525, #8621, #9095, #9107, #9172, #9231, #9265, #9278, #9321, #9382, #9394, #9397 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8611, #9098, #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8615 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #8438, #9101, #9176 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8439 `Ca <- (ID<=5, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8440 `Ca <- (ID<=6, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8441 `Ca <- (ID<=6, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8442, #8601, #9088, #9368 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8602 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8444, #8635, #8663 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8449 `Ca <- (ID<=9, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8445, #8633, #8636, #9091, #9359 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8668 `Ca <- (Al<=0.9, ID<=9, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.5) [RHS<=1]` | #8446, #9090, #9357, #9358, #9364 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8447 `Ca <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8448, #8638, #8654, #9005, #9006, #9089 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9021 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #8455, #8597, #8629 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8473, #8714, #9111, #9466, #9468 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #8484, #9203, #9404 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8475 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #8478, #8757, #9148 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8958 `Ca <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #8476, #8480, #8744, #8752, #8964, #8966, #9478 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8479 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #8719, #8723, #8727, #8807, #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8481 `Ca <- (Al<=0, Ba<=1, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8867, #9130 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #8482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8485, #8754, #8760 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8749 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8486, #8544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8488, #8735, #8736, #8894, #8896 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9119 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #8489, #8791, #8792, #9121, #9250, #9251, #9356, #9444 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #9219, #9247, #9316, #9467 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #9116 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.9) [RHS<=1]` | #8491, #8492, #9220 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8495, #8628, #8694, #8702 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9328 `Ca <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.9) [RHS<=1]` | #8497 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8498 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #8508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8520 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=0.9, Si<=0.9) [RHS<=1]` | #8500, #9010 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8503 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.4, Si<=0.9) [RHS<=1]` | #9276, #9277 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9396 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #8510 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9237 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #8512, #9374 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8617 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8524, #9180, #9398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8526, #8527, #8804, #8814, #8815 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8821, #8839, #8864, #9123, #9302 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8535, #8826, #8854 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8782 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #8530, #8820, #8830, #8853 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8750 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #8531, #8831, #9213 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8532 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=0.9, Type<=1) [RHS<=1]` | #8533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8865 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #8534 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9346 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=1]` | #8536, #8808, #8835, #9205, #9348 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8537, #8539, #8852, #8858 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8841 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8538, #8840 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8540 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8541, #8545 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8724 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #8542, #8863 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9345 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #8543, #9347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8548 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8549, #8908, #8909, #9244, #9309, #9310, #9460 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8935 `Ca <- (K<=0.9, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #8552, #8793, #8794, #8795, #8873, #8874, #8875, #8936, #9353, #9354, #9399, #9472 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8887 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8553, #8797 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8554 `Ca <- (Ba<=1, Mg<=0.9, Na<=0, Si<=0.4, Type<=0) [RHS<=1]` | #8801, #8880 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8606 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #8555, #8564, #8570, #8728, #8954, #8968, #9049, #9051, #9182, #9190, #9193, #9224, #9352, #9422 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9183 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #8556 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9050 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #8559, #8712, #8726, #8775, #8842, #9160, #9350, #9411, #9412 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #8946 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #8568, #8571, #8951, #9191, #9199, #9225, #9439 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8574 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #8575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8577 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #8585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8580, #8721, #8729, #9186, #9463 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8584 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.5, Type<=3) [RHS<=1]` | #8717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9055 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #8589 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8612 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #9169, #9171, #9239, #9258 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9030, #9103, #9297 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9002 `Ca <- (ID<=7, K<=0.9, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=1]` | #8625, #9040 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8626 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8627 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8688, #8690, #8711, #9233, #9234, #9370 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8631 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8634 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #9360 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8640 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.8) [RHS<=1]` | #8637, #9336 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8639 `Ca <- (Al<=0.3, ID<=9, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #9361 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9332 `Ca <- (Ba<=0, ID<=9, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #8648, #9339 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8650 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8657 `Ca <- (Al<=0.9, ID<=8, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=1]` | #8669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8676 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=0.9, Si<=0.6) [RHS<=1]` | #8683, #9009, #9257, #9275 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9381 `Ca <- (Al<=0.2, ID<=9, K<=0, Si<=0.7) [RHS<=1]` | #8682 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9371 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8701, #9484 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #9207, #9209 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8720, #8740, #8893, #8960, #9462 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9273 `Ca <- (K<=0.1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #8718, #8800, #8881, #8885, #8907, #8912, #8913, #8917, #8919, #9162, #9446 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8731 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8805, #9204, #9214 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9120 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #8732, #8733, #8766, #8895 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8734 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #8813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #8817, #9470 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8741, #8746, #8753, #8822, #8897, #9125, #9133, #9134, #9143, #9306, #9317, #9471, #9473 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #9287 `Ca <- (K<=0.3, Mg<=0.9, Na<=0.3, Si<=0) [RHS<=1]` | #8742, #8743, #8780, #9443 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9416 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8745, #8850, #8851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8771 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #8748, #9152 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8751, #8845, #9146 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #8811, #8812, #8846, #9216 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8756, #9147 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9142, #9304 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8764 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8768, #9150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8770 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #8861 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9159, #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9447 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #8785 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9340 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #8786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9450 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.4, Si<=0) [RHS<=1]` | #8790 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8796 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9405 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8810, #8834, #9210, #9211, #9212 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8818 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8819 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=1]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8823, #8832 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8825 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8836 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8) [RHS<=1]` | #8833, #8843, #8857 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9139 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #8837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #8844, #8848, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9132 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.8) [RHS<=1]` | #8862, #9131, #9155, #9208, #9218, #9307, #9351 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8974 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #8868, #9166, #9452 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8870 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8970, #8971, #9084, #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8890, #8923, #8927, #8929 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8910, #8931, #9475, #9476 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8878 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8901, #8928 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8899, #8916, #8925, #8930 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8924 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8902, #8921, #8922, #8926 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9322 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8891 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8903 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #8898, #9303 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9284 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8900, #8904, #9300 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8905 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8906 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8914, #8915, #9301, #9312 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8934 `Ca <- (K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8933, #9272, #9480, #9482 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8939 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.9, Type<=0) [RHS<=1]` | #9279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9281 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8940, #9248, #9285, #9469 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8941 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #9286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8952 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #9200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8965 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #9164, #9315 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8979 `Ca <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9335 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9105 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8990, #9097 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8993, #9334, #9338 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8997 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #9333 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9003 `Ca <- (ID<=6, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #9023, #9365, #9369 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9044 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #9179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9068 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9070 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #9072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9073 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #9327, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9124 `Ca <- (Al<=0, Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=1]` | #9153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9426 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #9137 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9246 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #9215 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9232 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #9323, #9391 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9249 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.9, Type<=2) [RHS<=1]` | #9421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9253 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9271 `Ca <- (K<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #9280 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9408 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #9349, #9409 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9407 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #9415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9413 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9436 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.7, Si<=0) [RHS<=1]` | #9437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9485 `Ca <- (Al<=0.1, ID<=2, Na<=0) [RHS<=0]` | #9486, #9487, #9570, #9571, #9574, #9575, #9577, #9578, #9685, #9687, #9688, #9689, #9691, #9692, #9888, #9892 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9576 `Ca <- (Ba<=1, ID<=2, Mg<=0, Na<=0.1) [RHS<=0]` | #9489, #9490, #9492, #9533, #9681, #9682, #9683 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9985 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #9495, #9541, #9552, #9647, #9736 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #9536 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #9496, #9499, #9500, #9518, #9519, #9520, #9594, #9842, #9907, #9912, #9919, #9921, #9927, #9941, #9962, #9966, #9969 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9497 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9509, #9548, #9556, #9826, #9840, #9918, #9967 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9521 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9886, #9971 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9982 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #9525 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9531 `Ca <- (Al<=0.1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9591, #9592, #9732, #9761 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9532 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9949, #9973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9686 `Ca <- (Al<=0, ID<=3, Mg<=0.6, Na<=0.5) [RHS<=0]` | #9538, #9572, #9573, #9616, #9758 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #9539 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0, Si<=0.7) [RHS<=0]` | #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9542 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=0]` | #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9543 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.1, Si<=0.2) [RHS<=0]` | #9655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9964 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9551 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9565 `Ca <- (ID<=1, K<=0.9, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9696 `Ca <- (Al<=0.4, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9567, #9735, #9855 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9609 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9622, #9678 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9684 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #9612 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9913 `Ca <- (Al<=0.1, ID<=1, Mg<=0.6, Si<=0.2) [RHS<=0]` | #9649 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9991 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #9650 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9690, #9773 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9703 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #9856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9751 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9704, #9705, #9753, #9765, #9805, #9999 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9923 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #9708, #9858 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9709 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #9742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9712 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #9711, #9872 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9920 `Ca <- (ID<=9, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #9715, #9859, #9861, #9873, #9885, #9947 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9720 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9733 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9878, #9905 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9760 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #9857, #9869 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9870 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9956 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #9988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10009 `Ba <- (Type<=9) [RHS<=3]` | #10001, #10003, #10005, #10006, #10007 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10013 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10014, #10031, #10041, #10063, #10103, #10120, #10182, #10222, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10069 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10119 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0.9) [RHS<=2]` | #10022, #10095, #10124, #10129, #10203, #10213 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10023, #10049, #10094, #10211, #10214 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10028 `Ba <- (Al<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #10208 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10030 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #10040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10032 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #10181 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10167 `Ba <- (K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10045, #10046, #10081, #10136, #10137, #10139, #10189 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10056, #10071, #10087, #10107, #10140 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #10190 `Ba <- (Ca<=2, Na<=0.6, Si<=0.9, Type<=4) [RHS<=2]` | #10036, #10084 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10037 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #10112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10038 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #10104 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10131 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #10042, #10058, #10082, #10125, #10130, #10227 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10043 `Ba <- (Al<=0.3, K<=0.9, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10244 `Ba <- (K<=0.1, Si<=0.9) [RHS<=2]` | #10048, #10158, #10206 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10050, #10072, #10073, #10090, #10097, #10101, #10185, #10192, #10193, #10217, #10221, #10249 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051, #10105, #10106, #10180, #10184, #10219, #10239 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10052, #10067, #10068, #10113, #10149, #10151, #10220 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #10143 `Ba <- (Ca<=4, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10116 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086, #10126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10057, #10085, #10133, #10142 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10059, #10173, #10199, #10200, #10201 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10060, #10179 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10223 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #10061, #10062, #10146, #10147, #10165, #10168, #10175, #10177, #10195, #10196, #10197, #10226, #10248 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #10064 `Ba <- (Ca<=2, ID<=9, Si<=0.7) [RHS<=2]` | #10066, #10160, #10247 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10074 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #10207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10078 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #10083, #10138 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10079 `Ba <- (K<=0.2, Na<=0.9, Si<=0.9) [RHS<=2]` | #10236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10186 `Ba <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10088, #10100, #10171, #10172, #10209 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089, #10091 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10099, #10121, #10216 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10102 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10204 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #10117, #10123, #10170 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10132 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #10127, #10141 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10144 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.2) [RHS<=2]` | #10157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10237 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #10238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10252 `Ba <- (Al<=0.8, ID<=4, Na<=0.1) [RHS<=1]` | #10261, #10415, #10675 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10623 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=1]` | #10256, #10607 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10292 `Ba <- (Al<=0.1, Ca<=1, K<=0.3, Mg<=0.7, Na<=0.9) [RHS<=1]` | #10257, #10273 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10268 `Ba <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10315, #10316, #10367, #10465, #10487, #10500, #10522, #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280, #10518, #10562, #10567 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10271, #10286, #10299, #10320, #10346, #10347, #10348, #10350, #10351, #10352, #10353, #10395, #10396, #10397, #10398, #10399, #10402, #10403, #10416, #10417, #10418, #10419, #10420, #10421, #10422, #10423, #10424, #10429, #10430, #10431, #10433, #10434, #10435, #10436, #10497, #10498, #10499, #10514, #10515, #10517, #10526, #10535, #10536, #10537, #10538, #10539, #10540, #10541, #10542, #10570, #10572, #10583, #10584, #10586, #10587, #10588, #10599, #10600, #10601, #10608, #10610, #10613, #10615, #10643, #10666, #10667, #10668, #10669 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10272, #10371 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10277 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Type<=0) [RHS<=1]` | #10625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10597 `Ba <- (K<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10279, #10309, #10336, #10629, #10630, #10632 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10509 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10282, #10297, #10304, #10306, #10333, #10472, #10611, #10659 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10285 `Ba <- (Ca<=2, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #10330, #10507 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10289, #10290, #10382, #10450, #10685, #10687 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10291, #10321, #10409, #10447, #10449, #10688 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10293, #10332, #10342, #10354, #10503, #10663 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10294, #10344, #10400, #10401, #10404, #10427, #10473, #10543, #10612 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10334, #10506, #10618, #10660 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10322, #10323, #10361, #10412, #10428, #10474, #10475, #10546, #10556, #10559, #10652, #10653, #10655 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10303, #10686, #10689 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10504 `Ba <- (Al<=0.4, K<=0.9, Na<=0.6, Si<=0.2) [RHS<=1]` | #10305, #10329, #10511, #10661 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10311, #10362, #10462 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10463 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10312, #10363, #10466, #10502 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10313, #10523, #10550 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10314 `Ba <- (Al<=0.8, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10366, #10457, #10464 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10529 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #10317, #10530, #10552 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10453 `Ba <- (Al<=0.4, ID<=9, K<=0.1) [RHS<=1]` | #10324, #10456, #10563, #10579, #10602, #10603, #10656 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10325 `Ba <- (Al<=0.1, ID<=4, Na<=0.9, Type<=0) [RHS<=1]` | #10460, #10520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10326, #10461, #10683 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10508 `Ba <- (Al<=0.9, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #10328 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10445, #10631 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10343 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #10426, #10605 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10345 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #10505, #10581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10357 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10355, #10356, #10373 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10360 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10364 `Ba <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #10469, #10471, #10501 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10365 `Ba <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=1]` | #10468, #10621 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10519 `Ba <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10372, #10375 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493, #10554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10622 `Ba <- (Al<=0.7, Mg<=0.9, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10389, #10528 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10391 `Ba <- (Ca<=1, K<=0.4, Mg<=0.9, Si<=0.4) [RHS<=1]` | #10440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10393, #10444 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10408 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10410, #10441, #10442, #10532, #10637, #10644, #10672 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10451, #10521 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10589 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #10432 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10446 `Ba <- (Al<=0.3, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10492 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #10448, #10510, #10596, #10626 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10604, #10657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10544 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #10458, #10459 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10476, #10650, #10654 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10480 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #10642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496, #10682 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10489 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #10616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10640, #10649 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10557, #10641, #10651 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10692 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #10694, #10695, #10696, #10708, #10721, #10755, #10765, #10767, #10770, #10785, #10801, #10802, #10806, #10812, #10848, #10859, #10863, #10903, #10907, #10911, #10913, #10914, #10915, #10918, #10928 | condizione ridondante × 25 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10707, #10773, #10807, #10809, #10817, #10821, #10838 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10712 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #10840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10720 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #10782, #10819, #10836 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10897 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #10727, #10730, #10761, #10762, #10775, #10862, #10890, #10929, #10933 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #10899 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #10731, #10732, #10748, #10749, #10750, #10849, #10854, #10855, #10856, #10864, #10892, #10893, #10894, #10923, #10925, #10926 | condizione ridondante × 16 |
| RHS=Ba, soglia 0 | #10733 `Ba <- (Al<=0.1, ID<=9, K<=0.7, Na<=0.1) [RHS<=0]` | #10751, #10853 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10739 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Type<=0) [RHS<=0]` | #10924, #10931 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10752 `Ba <- (Al<=0.2, ID<=8, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10753, #10754, #10757, #10764, #10766, #10768, #10769, #10798, #10799, #10800, #10846, #10847 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10781 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #10818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10943 `Fe <- (Type<=9) [RHS<=1]` | #10935, #10937, #10939, #10940, #10941 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #11157 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #10946, #11048 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #11109, #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10952 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #11055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10953 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #10956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10958 `Fe <- (Mg<=0.1, Na<=0.9) [RHS<=0]` | #11118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11000, #11013, #11029, #11054 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977, #11135 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11136 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #10961, #10970 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10981 `Fe <- (Al<=0.2, Mg<=0.9, Si<=0.9) [RHS<=0]` | #10962, #11030, #11042, #11043, #11111 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10963, #10987, #11063, #11071, #11102 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11068 `Fe <- (Al<=0.2, Ca<=1, Na<=0.9) [RHS<=0]` | #10966, #11059 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10975 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #10968, #10982, #10983 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10969 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #10976, #10984 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11056 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #10972, #10992, #10997, #11010, #11112, #11121 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #10973 `Fe <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0]` | #11143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #10979, #11015, #11049 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10986 `Fe <- (K<=0.1, Na<=0.9, Type<=2) [RHS<=0]` | #11073, #11079, #11138 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #10988, #11020, #11037, #11117 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10989, #11039 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11033 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #10990, #11040 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #10991, #10999, #11009, #11011, #11016, #11044, #11114, #11120, #11134, #11137, #11144 | condizione ridondante × 11 |
| RHS=Fe, soglia 0 | #11093 `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | #10993, #10994, #10995, #11002, #11003, #11005 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #11130 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #10996, #11045, #11046, #11110, #11127, #11128, #11132, #11141, #11165 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #11004, #11062 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11007 `Fe <- (Al<=0.2, Mg<=0.9, Type<=1) [RHS<=0]` | #11041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086, #11092 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #11012, #11122 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11025, #11067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #11038 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11035 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #11069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11036 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #11108 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11155 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #11047 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11084 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #11051 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11057 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #11070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11058 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #11098, #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060, #11149 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #11064, #11129, #11142 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #11139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11076 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #11077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11123, #11125 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11096 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #11106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11099 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11104 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Na<=0.9) [RHS<=0]` | #11115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11116 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11124 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #11126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11131 `Fe <- (Ca<=1, ID<=9, Si<=0.9, Type<=0) [RHS<=0]` | #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11174 `Type <- (RI<=0.9) [RHS<=6]` | #11171, #11173, #11175, #11176 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11178 `Type <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=5]` | #11180, #11187, #11189, #11192 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 4 | #11203 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #11195, #11196, #11199, #11205, #11208, #11213 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #11286 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #11227, #11230, #11236, #11242, #11252, #11253, #11254, #11269, #11275, #11276, #11277, #11279, #11280, #11287 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11296 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #11327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11297 `Type <- (Al<=0.9, ID<=3, Na<=0.9) [RHS<=1]` | #11369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11306, #11349, #11375, #11395 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11299 `Type <- (Al<=0.9, ID<=9, Na<=0) [RHS<=1]` | #11316, #11328, #11391, #11406 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11350, #11376, #11396 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11386, #11408 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11302 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #11388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11304 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #11305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11365 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #11307 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11389 `Type <- (Ca<=2, ID<=3, Na<=0.8) [RHS<=1]` | #11310, #11315, #11331, #11335, #11407 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #11320 `Type <- (ID<=2, Si<=0.9) [RHS<=1]` | #11311, #11385 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11387, #11401 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11321, #11339, #11348, #11398, #11399 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11317 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #11334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11362, #11370, #11383, #11394 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11372 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #11330, #11354, #11377, #11397 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11345, #11393 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11338 `Type <- (Ca<=1, ID<=9, Na<=0.6, Si<=0.4) [RHS<=1]` | #11344, #11392 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11382, #11410 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11358 `Type <- (ID<=1, K<=0.9) [RHS<=1]` | #11342, #11366, #11378 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11404 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #11346, #11405 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11360 `Type <- (Al<=0.1, Ca<=2, ID<=9, K<=0) [RHS<=1]` | #11361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11384, #11400 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11639 `Type <- (ID<=1, Na<=0.7, Si<=0.9) [RHS<=0]` | #11413, #11507, #11550, #11553, #11558, #11567, #11591, #11607, #11617, #11633 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11426, #11429, #11434, #11437, #11450, #11454, #11527, #11554, #11635, #11641 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Type, soglia 0 | #11467 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #11417, #11555, #11636, #11642, #11644 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11538 `Type <- (ID<=2, Mg<=0.9, Na<=0.2) [RHS<=0]` | #11419, #11557, #11563, #11638 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #11471 `Type <- (ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #11420, #11532 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11421 `Type <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #11500, #11599 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11455 `Type <- (ID<=8, K<=0, Si<=0) [RHS<=0]` | #11422, #11542, #11570, #11584, #11596, #11600, #11646 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11423, #11435, #11451, #11522 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11556 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #11425, #11430, #11440, #11466, #11519, #11529, #11579 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #11436 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #11428, #11442, #11523 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11456 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #11431, #11432, #11439, #11469, #11475, #11477, #11478, #11483, #11499, #11504, #11506, #11515, #11516, #11517, #11543, #11575, #11585, #11586, #11587, #11588, #11598, #11601, #11647 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #11443 `Type <- (ID<=3, Mg<=0, Na<=0.7, Si<=0.9) [RHS<=0]` | #11476, #11479, #11530 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11615 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #11445, #11485 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11447 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.9) [RHS<=0]` | #11508, #11621, #11623 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11448 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11490 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11622 `Type <- (Al<=0.8, ID<=5, K<=0, Mg<=0.1) [RHS<=0]` | #11449, #11509 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11452 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=0.9) [RHS<=0]` | #11457, #11510, #11549, #11605, #11624, #11628 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Type, soglia 0 | #11512 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #11453, #11627 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11511 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #11458, #11484, #11495, #11534, #11540, #11589 | condizione ridondante × 6 |
| RHS=Type, soglia 0 | #11462 `Type <- (Al<=0.2, ID<=8, K<=0, Na<=0.1) [RHS<=0]` | #11513, #11514, #11573, #11590 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #11463 `Type <- (Al<=0, ID<=9, K<=0, Na<=0.3) [RHS<=0]` | #11464, #11465, #11487, #11488, #11493, #11494, #11496, #11498, #11501, #11533, #11541, #11544, #11547, #11593, #11595, #11606, #11619, #11620, #11632 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Type, soglia 0 | #11472 `Type <- (ID<=7, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #11481, #11539 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11473 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #11548, #11602, #11603 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11474 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #11604 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11559 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #11480, #11545, #11546, #11574, #11577, #11597, #11631 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11618 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #11486, #11489, #11491, #11616 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11497 `Type <- (Al<=0.2, ID<=7, K<=0, Na<=0.7, Si<=0.2) [RHS<=0]` | #11502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11525 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11524, #11526, #11528 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11535 `Type <- (ID<=1, Mg<=0.9, Na<=0.7) [RHS<=0]` | #11562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11634 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #11536, #11551 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11566, #11613, #11626 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11643 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #11569, #11576 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=9) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6459 | `Ca <- (Type<=2) [RHS<=9]` | 1517 |
| 6460 | `Ca <- (Al<=0.6) [RHS<=9]` | 1465 |

Copertura: Cov(A→B) = 78.57%, Cov(B→A) = 80.79%; il minimo è 78.57%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 5733 regole riduce il termine quadratico di circa **4.1 volte** ((11648/5733)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3239 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_5/soglia_9/rfd_potate_glass_86_5_soglia_9.csv`
